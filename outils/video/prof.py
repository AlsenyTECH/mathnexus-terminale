# -*- coding: utf-8 -*-
"""Vidéos expliquées : un seul problème suivi du début à la fin, un schéma vivant qui reste à l'écran, et une voix lue par
paragraphes entiers (pas phrase par phrase). Un geste se place DANS la phrase, juste avant le mot où il doit tomber :

    T.dit("La rampe fait ", [T.regle("s", ang=1)], "trente degrés avec le sol.")

    python3 prof.py tutos/<nom>.py --images /tmp/x      # une image à la fin de chaque paragraphe, avec la vraie voix
    python3 prof.py tutos/<nom>.py                      # la vidéo et ses sous-titres
"""
import asyncio
import hashlib
import json
import os
import re
import subprocess
import sys

import numpy as np

from tuto import _g, charger, ecrire, formule, table, cellule, bouge, efface, colore, entoure, trait, fleche, lire_audio, ICI, RACINE, IPS  # noqa: F401

VOIX, DEBIT, HZ = "fr-FR-HenriNeural", "-12%", 24000


class Cours:
    def __init__(self, nom, titre, voix=VOIX, debit=DEBIT):
        self.nom, self.titre, self.voix, self.debit = nom, titre, voix, debit
        self.par, self._s, self._n, self._q = [], "", "", ""

    def section(self, s, note=""):
        self._s, self._n, self._q = s, note, ""

    def question(self, texte=""):
        """La question traitée, écrite en haut à la place du titre jusqu'à la suivante (règle d'Alseny, 31/12/2026)."""
        self._q = texte

    def dit(self, *morceaux, apres=0.75):
        texte, gestes = "", []
        for m in morceaux:
            if isinstance(m, str):
                texte += m
            else:
                gestes += [(len(texte), g) for g in m]
        self.par.append(dict(type="voix", texte=texte, gestes=gestes, apres=apres, section=self._s, note=self._n, question=self._q))

    def montre(self, duree, *gestes):
        self.par.append(dict(type="silence", duree=duree, gestes=[(0, g) for g in gestes], apres=0, section=self._s, note=self._n, question=self._q))

    def pause(self, texte, s=8):
        self.par.append(dict(type="pause", texte=texte, duree=s, gestes=[], apres=0.3, section=self._s, note=self._n, question=self._q))


def pente(id, d=0.6, **st): return _g("pente", 0, d, id=id, st=st)
def zoom(id, d=0.6, **st): return _g("zoom", 0, d, id=id, st=st)
def cercle(id, d=0.6, **st): return _g("cercle", 0, d, id=id, st=st)
def ligne(id, pts, couleur="noir", w=4, d=1.0, tirets=False, fond=None, net=False): return _g("ligne", 0, d, id=id, pts=[list(map(float, q)) for q in pts], couleur=couleur, w=w, tirets=tirets, fond=fond, net=net)
def vec(id, x, y, dx, dy, nom="", couleur="rouge", d=0.6, **k): return _g("vecteur", 0, d, id=id, x=x, y=y, dx=dx, dy=dy, nom=nom, couleur=couleur, **k)
def lettre(id, x, y, nom, couleur="noir", d=0.4, **k): return _g("lettre", 0, d, id=id, x=x, y=y, nom=nom, couleur=couleur, **k)
def disque(id, x, y, r, couleur="bleu", d=0.5, **k): return _g("disque", 0, d, id=id, x=x, y=y, r=r, couleur=couleur, **k)
def mobile(id, x, y, forme="balle", d=0.4, **k): return _g("mobile", 0, d, id=id, x=x, y=y, forme=forme, **k)
def suit(id, pts, d=1.5, **k): return _g("suit", 0, d, id=id, pts=pts, **k)
def regle(id, d=0.7, lineaire=False, **vers): return _g("regle", 0, d, id=id, vers=vers, lineaire=lineaire)
def echant(f, a, b, n=70): return [list(map(float, f(a + (b - a) * i / n))) for i in range(n + 1)]
def surligne(id, cible, off=False): return _g("surligne", 0, 0.4, id=id, cible=cible, off=off)
def barre(id, sur, cible, valeur="0"): return _g("barre", 0, 0.6, id=sur, cible=cible, valeur=valeur, id2=id)


# ── Chimie : des molécules dont on déplace les morceaux (31/12/2026). Une couleur par groupe : OH rouge, C=C vert, H mobile orange, NH2 bleu ──
DX, DY = 98, 84   # une liaison horizontale, une liaison verticale


def atome(id, x, y, texte, couleur="noir", d=0.4, **k): return _g("atome", 0, d, id=id, x=x, y=y, texte=texte, couleur=couleur, **k)


def liaison(id, x1, y1, x2, y2, couleur="noir", w=4, d=0.4, double=False, **k):
    """Une liaison (ou deux, avec double=True : la seconde s'appelle id + "b", on peut donc l'effacer seule)."""
    if not double: return [ligne(id, [[x1, y1], [x2, y2]], couleur, w, d, **k)]
    n = max(1, ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5); u, v = -(y2 - y1) / n * 5, (x2 - x1) / n * 5
    return [ligne(id, [[x1 - u, y1 - v], [x2 - u, y2 - v]], couleur, w, d), ligne(id + "b", [[x1 + u, y1 + v], [x2 + u, y2 + v]], couleur, w, d)]


def molecule(p, x, y, atomes, liens, d=0.5, dx=DX, dy=DY, **k):
    """atomes : {nom: (colonne, ligne, texte, couleur)} ; ligne positive vers le haut. liens : ["ab", "bc=", …] (« = » : double, en vert).
    Les atomes s'appellent p + nom, les liaisons p + "ab"."""
    pos = {n: (x + a[0] * dx, y - a[1] * dy) for n, a in atomes.items()}; g = []
    for l in liens:
        a, b = l[0], l[1]; g += liaison(p + a + b, *pos[a], *pos[b], couleur="vert" if "=" in l else "noir", double="=" in l, d=d)
    return g + [atome(p + n, *pos[n], a[2], a[3] if len(a) > 3 else "noir", d=d, **k) for n, a in atomes.items()]


def casse(id, x1, y1, x2, y2, d=0.5):
    """La croix orange sur une liaison qui casse."""
    x, y = (x1 + x2) / 2, (y1 + y2) / 2
    return [ligne(id + "1", [[x - 11, y - 11], [x + 11, y + 11]], "orange", 6, d), ligne(id + "2", [[x - 11, y + 11], [x + 11, y - 11]], "orange", 6, d)]


def dire(texte, voix, debit):
    """Le son d'un paragraphe et l'instant de chaque mot (position dans le texte, début, fin)."""
    import edge_tts
    if os.path.exists("/root/.ccr/ca-bundle.crt"):
        os.environ.setdefault("SSL_CERT_FILE", "/root/.ccr/ca-bundle.crt")
    cache = os.path.join(ICI, ".cache-voix"); os.makedirs(cache, exist_ok=True)
    base = os.path.join(cache, "p" + hashlib.sha1((voix + debit + texte).encode()).hexdigest()[:16])
    if not os.path.exists(base + ".json"):
        async def f():
            mots, son = [], b""
            async for c in edge_tts.Communicate(texte, voix, rate=debit, boundary="WordBoundary", proxy=os.environ.get("HTTPS_PROXY")).stream():
                if c["type"] == "audio": son += c["data"]
                elif c["type"] == "WordBoundary": mots.append([c["text"], c["offset"] / 1e7, c["duration"] / 1e7])
            return mots, son
        for essai in range(4):
            try:
                mots, son = asyncio.run(f()); break
            except Exception as e:
                print("  nouvel essai :", e, flush=True)
        open(base + ".mp3", "wb").write(son); json.dump(mots, open(base + ".json", "w"))
    mots, i, rep = json.load(open(base + ".json")), 0, []
    for m, t, d in mots:
        j = texte.find(m, i)
        if j < 0: j = i
        rep.append((j, t, t + d)); i = j + len(m)
    x = np.asarray(lire_audio(base + ".mp3", HZ), dtype=np.float32)
    fin = min(len(x), int((rep[-1][2] + 0.18) * HZ))
    return x[:fin], rep


def assembler(T):
    sons, actions, beats, cues, t = [np.zeros(int(.5 * HZ), np.float32)], [], [], [], 0.5
    fins = []
    for r in T.par:
        if r["type"] == "voix":
            x, rep = dire(r["texte"], T.voix, T.debit); d = len(x) / HZ; sons.append(x)
            quand = lambda pos: next((a for j, a, b in rep if j >= pos), d)
            for ph in re.finditer(r"[^.?!:;]+[.?!:;]*\s*", r["texte"]):
                k = [z for z in rep if ph.start() <= z[0] < ph.end()]
                if k: cues.append((t + k[0][1], t + k[-1][2], ph.group().strip()))
        else:
            d = r["duree"]; sons.append(np.zeros(int(d * HZ), np.float32)); quand = lambda pos: 0
        beats.append(dict(debut=t, fin=t + d, section=r["section"], note=r["note"], question=r["question"]))
        for pos, g in r["gestes"]:
            g = dict(g); g.pop("a", None); g["duree"] = g.pop("d"); g["debut"] = round(t + max(0, quand(pos) - .12), 3); actions.append(g)
        if r["type"] == "pause":
            actions.append(dict(type="pause", debut=t, duree=d, texte=r["texte"], titre="À toi de réfléchir", id=None))
        sons.append(np.zeros(int(r["apres"] * HZ), np.float32)); t += d + r["apres"]; fins.append(t - .05)
    sons.append(np.zeros(int(1.5 * HZ), np.float32)); actions.sort(key=lambda g: g["debut"])
    return np.concatenate(sons), dict(titre=T.titre, beats=beats, actions=actions, total=t + 1.5, ips=IPS), cues, fins


def main():
    import soundfile as sf
    T = charger(sys.argv[1]); son, plan, cues, fins = assembler(T)
    tmp = os.path.join(os.path.expanduser("~"), ".rendu-tuto", T.nom); os.makedirs(tmp, exist_ok=True)
    f, c = os.path.join(tmp, "plan.json"), json.dumps(plan)
    neuf = c + str(os.path.getmtime(os.path.join(ICI, "tableau.html")))
    trace = os.path.join(tmp, "trace.txt")
    if not os.path.exists(trace) or open(trace).read() != neuf:
        for z in os.listdir(tmp):
            if z.startswith("morceau-"): os.remove(os.path.join(tmp, z))
        open(trace, "w").write(neuf)
    open(f, "w").write(c)
    print("durée %d min %02d, %d mots" % (plan["total"] // 60, plan["total"] % 60, sum(len(r.get("texte", "").split()) for r in T.par)), flush=True)
    if "--images" in sys.argv:
        d = sys.argv[sys.argv.index("--images") + 1]
        q = sys.argv[sys.argv.index("--a") + 1] if "--a" in sys.argv else ",".join("%.2f" % z for z in fins)
        subprocess.run(["node", os.path.join(ICI, "capturer.js"), f, d, "--images", q], check=True); return
    wav, muet, sortie = os.path.join(tmp, "voix.wav"), os.path.join(tmp, "muet.mp4"), os.path.join(RACINE, "videos", T.nom + ".mp4")
    sf.write(wav, son, HZ)
    subprocess.run(["node", os.path.join(ICI, "capturer.js"), f, muet], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", muet, "-i", wav, "-c:v", "copy", "-af", "loudnorm=I=-17:TP=-1.5", "-ar", "24000", "-c:a", "aac", "-b:a", "64k", "-ac", "1", "-shortest", "-movflags", "+faststart", sortie], check=True)
    h = lambda s: "%02d:%02d:%06.3f" % (s // 3600, s % 3600 // 60, s % 60)
    with open(sortie[:-4] + ".vtt", "w", encoding="utf-8") as v:
        v.write("WEBVTT\n\n" + "".join("%d\n%s --> %s\n%s\n\n" % (i, h(a), h(b), x) for i, (a, b, x) in enumerate(cues, 1)))
    print(os.path.basename(sortie), "%.1f Mo" % (os.path.getsize(sortie) / 1e6))


if __name__ == "__main__":
    main()
