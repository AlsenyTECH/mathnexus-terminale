"""Compile les figures TikZ d'un parcours en images SVG légères.

    python outils/figures.py plateforme/etude-de-fonction            compile les figures modifiées
    python outils/figures.py plateforme/etude-de-fonction --tout     les recompile toutes
    python outils/figures.py plateforme/etude-de-fonction --verifier dit si une image est en retard sur sa source

Rangement, dans le dossier du parcours :

    figures/_preambule.tex   le style commun (couleurs, axes, tableaux de variation) : une seule fois
    figures/<nom>.tex        une figure = un environnement tikzpicture, rien d'autre
    figures/<nom>.svg        l'image produite, à committer (la plateforme et le site la lisent telle quelle)

Une étape montre la figure avec figure("<nom>", …) de contenu/_figures.py.

Il faut pdflatex (TeX Live ou MiKTeX) et, pour passer du PDF au SVG, pdftocairo (poppler) ou, à défaut, dvisvgm
(fourni avec MiKTeX et TeX Live). Les lettres sont changées en tracés : l'image s'affiche partout pareil, sans
police à charger. Chaque SVG garde l'empreinte de sa source : --verifier sait s'il faut recompiler.
"""
import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile

GABARIT = r"""\documentclass[border=3pt]{standalone}
\input{_preambule}
\begin{document}
%s
\end{document}
"""
MARQUE = "<!-- source : %s -->"
_NOMBRE = re.compile(r"-?\d+\.\d+")


def empreinte(dossier, nom):
    """La source compte avec le préambule : changer le style rend toutes les images en retard."""
    h = hashlib.sha256()
    for chemin in (os.path.join(dossier, "_preambule.tex"), os.path.join(dossier, nom + ".tex")):
        with open(chemin, "rb") as f:
            h.update(f.read().replace(b"\r\n", b"\n"))
    return h.hexdigest()[:16]


def a_jour(dossier, nom):
    svg = os.path.join(dossier, nom + ".svg")
    if not os.path.exists(svg):
        return False
    with open(svg, encoding="utf-8") as f:
        return MARQUE % empreinte(dossier, nom) in f.read(400)


def alleger(svg):
    """Arrondit les coordonnées au centième et retire les blancs : l'image pèse trois à quatre fois moins."""
    def court(m):
        s = ("%.2f" % float(m.group())).rstrip("0").rstrip(".")
        return "0" if s in ("", "-0") else s
    svg = _NOMBRE.sub(court, svg)
    svg = re.sub(r">\s+<", "><", svg)
    svg = re.sub(r"<\?xml[^>]*\?>", "", svg)
    return svg.strip()


def compiler(dossier, nom):
    with open(os.path.join(dossier, nom + ".tex"), encoding="utf-8") as f:
        corps = f.read()
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(os.path.join(dossier, "_preambule.tex"), tmp)
        with open(os.path.join(tmp, "fig.tex"), "w", encoding="utf-8") as f:
            f.write(GABARIT % corps)
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "fig.tex"],
                           cwd=tmp, capture_output=True, text=True, errors="replace")
        if r.returncode != 0:
            erreurs = [l for l in r.stdout.splitlines() if l.startswith("!") or l.startswith("l.")]
            raise RuntimeError("%s.tex ne compile pas :\n    %s" % (nom, "\n    ".join(erreurs[:6]) or r.stdout[-800:]))
        if shutil.which("pdftocairo"):
            subprocess.run(["pdftocairo", "-svg", "fig.pdf", "fig.svg"], cwd=tmp, check=True)
        elif shutil.which("dvisvgm"):
            subprocess.run(["dvisvgm", "--pdf", "--no-fonts", "--exact-bbox", "-o", "fig.svg", "fig.pdf"],
                           cwd=tmp, check=True, capture_output=True)
        else:
            raise RuntimeError("ni pdftocairo ni dvisvgm : installe poppler, ou dvisvgm avec ta distribution TeX")
        with open(os.path.join(tmp, "fig.svg"), encoding="utf-8") as f:
            svg = alleger(f.read())
    svg = svg.replace(">", ">" + MARQUE % empreinte(dossier, nom), 1)   # juste après <svg …>
    with open(os.path.join(dossier, nom + ".svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg + "\n")
    return len(svg.encode())


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("parcours", help="dossier du parcours (celui qui contient figures/)")
    p.add_argument("--tout", action="store_true", help="tout recompiler")
    p.add_argument("--verifier", action="store_true", help="ne rien compiler : lister les images en retard")
    a = p.parse_args(argv)
    dossier = os.path.join(a.parcours, "figures")
    noms = sorted(n[:-4] for n in os.listdir(dossier) if n.endswith(".tex") and not n.startswith("_"))
    en_retard = [n for n in noms if a.tout or not a_jour(dossier, n)]
    if a.verifier:
        for n in en_retard:
            print("en retard : figures/%s.svg" % n)
        print("%d figure(s), %d en retard" % (len(noms), len(en_retard)))
        return 1 if en_retard else 0
    for n in en_retard:
        try:
            print("figures/%s.svg : %s octets" % (n, format(compiler(dossier, n), " ").replace(",", " ")))
        except RuntimeError as err:
            print("ERREUR", err, file=sys.stderr)
            return 1
    print("%d figure(s), %d compilée(s)" % (len(noms), len(en_retard)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
