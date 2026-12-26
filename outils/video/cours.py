# -*- coding: utf-8 -*-
"""Tutos de cours : une couche simple au-dessus de tuto.py. Les lignes s'écrivent l'une sous l'autre, la figure du cours est à droite.

    T = Lecon("dyn-chocs", "Chocs et recul")
    T.objectif([("ce que dit la voix", "ce qui s'écrit"), …])
    T.page("Titre", "phrase", fig="chocs-mou")          # tableau neuf, figure SVG de plateforme/<parcours>/figures
    T.l("phrase", "ligne", "!formule encadrée")         # préfixes : ! encadré, + vert, * rouge, ~ violet, ^ orange
"""
import math
import os
import re
from tuto import *
from tuto import _g, RACINE

STYLES = {"+": "vert", "*": "rouge", "~": "violet", "^": "orange"}
pi, cos, sin, sqrt, rad = math.pi, math.cos, math.sin, math.sqrt, math.radians


def image(id, chemin, x, y, w, hmax=400, a=0.0, d=0.6):
    s = open(chemin, encoding="utf-8").read()
    s = s[s.index("<svg"):]
    _, _, vw, vh = map(float, re.search(r'viewBox="([^"]+)"', s).group(1).split())
    k = min(w / vw, hmax / vh)
    pre = re.sub(r"\W", "", id)
    s = re.sub(r'id="', 'id="%s_' % pre, s)
    s = re.sub(r'href="#', 'href="#%s_' % pre, s)
    s = re.sub(r"url\(#", "url(#%s_" % pre, s)
    return _g("image", a, d, id=id, x=round(x + (w - vw * k) / 2), y=y, w=round(vw * k), h=round(vh * k), svg=s)


def mobile(id, forme, x, y, couleur="bleu", r=14, w=60, h=44, texte="", ancre=None, angle=0, taille=24, a=0.0, d=0.4):
    return _g("mobile", a, d, id=id, forme=forme, x=x, y=y, couleur=couleur, r=r, w=w, h=h, texte=texte, ancre=ancre, angle=angle, taille=taille)


def suit(id, pts, d, a=0.0, trace=None, tirets=False):
    """Le mobile suit la liste de points (x, y[, angle]), régulièrement espacés dans le temps, en d secondes."""
    return _g("suit", a, d, id=id, pts=[[round(v, 1) for v in q] for q in pts], trace=trace, tirets=tirets)


def echant(f, t0, t1, n=60):
    return [f(t0 + (t1 - t0) * i / n) for i in range(n + 1)]


def sol(x1, x2, y, id="sol", couleur=None, a=0.0):
    return poly(id, [(x1, y), (x2, y), (x2, y + 12), (x1, y + 12)], bord=[(x1, y), (x2, y)], fond=couleur, a=a)


class Lecon(Tuto):
    def __init__(self, nom, titre, parcours="physique-dynamique"):
        super().__init__(nom, titre, lent=True)
        self.figures = os.path.join(RACINE, "plateforme", parcours, "figures")
        self.y, self.x, self.k, self.taille = 80, 40, 0, 33

    def _lignes(self, ecrits, a0=0.12):
        res, n = [], len(ecrits)
        for i, e in enumerate(ecrits):
            self.k += 1
            coul, cadre = "bleu", None
            if e[0] == "!":
                e, cadre = e[1:], "rouge"
            elif e[0] in STYLES:
                coul, e = STYLES[e[0]], e[1:]
            haut = "dfrac" in e
            self.y += (12 if haut and not cadre else 0) + (6 if cadre else 0)
            res.append(ecrire("l%d" % self.k, self.x, self.y, e, couleur=coul, cadre=cadre, taille=self.taille, a=a0 + (0.95 - a0) * i / n))
            self.y += (62 if haut else 48) + (26 if cadre else 0)
        return res

    def page(self, titre, voix=None, fig=None, w=490, hmax=330, fx=760, fy=84, note=None, section=None, g=(), a=0.05):
        if section or note:
            self.section(section or self._section, note or self._note)
        self.fait(efface(), duree=0.6)
        self.y, self.x = 136, 40
        self.dit(voix or titre, ecrire("ti", 40, 82, titre, couleur="rouge", taille=36, d=1.2),
                 *([image("fig", os.path.join(self.figures, fig + ".svg"), fx, fy, w, hmax, a=a)] if fig else []), *g)

    def l(self, voix, *ecrits, g=(), apres=None):
        # deux espaces ou plus dans le texte : un vrai blanc au tableau
        ecrits = [re.sub(r' {2,}', lambda m: '\u00a0' * (2 * len(m[0]) if len(m[0]) > 3 else 3), e) for e in ecrits]
        self.dit(voix, *self._lignes(ecrits), *g, apres=apres)

    def objectif(self, lignes, titre="Où va-t-on ?"):
        self.section("L'objectif", "Où va-t-on, pourquoi, et avec quels outils ?")
        self.y = 160
        for i, (v, e) in enumerate(lignes):
            self.y += 12
            g = self._lignes([e] if isinstance(e, str) else e)
            if i == 0:
                g.insert(0, ecrire("ti", 40, 90, titre, couleur="rouge", taille=40, d=1.0))
            self.dit(v, *g)

    def choix(self, lignes, voix="Que me demande-t-on, et quel outil je prends ?", entetes=("La question", "Je prends")):
        """Le tableau de choix : [(voix, question, outil)]."""
        self.section("Le bon outil", "Que me demande-t-on, et quel outil je prends ?")
        self.fait(efface(), duree=0.6)
        self.dit(voix, ecrire("ti", 40, 84, "Que me demande-t-on, et quel outil je prends ?", couleur="rouge", taille=36, d=1.4),
                 table("tb", 40, 150, [["", ""]] * len(lignes), entetes=list(entetes), taille=34, a=0.5))
        for i, (v, q, o) in enumerate(lignes):
            self.dit(v, cellule("tb", i + 1, 0, texte=q, a=0.0), cellule("tb", i + 1, 1, texte=o, couleur="rouge", fond="jaune", a=0.5))

    def atoi(self, question, reponse, *ecrits, ecrit=None, s=6):
        self.section("À toi", "Mets la vidéo en pause si tu as besoin de plus de temps.")
        self.dit(question)
        self.pause(ecrit or question, s)
        self.dit(reponse, *self._lignes(ecrits))

    def resume(self, points, fin):
        self.section("En résumé", "Ce qu'il faut retenir de cette vidéo.")
        self.fait(efface(), duree=0.6)
        self.dit("Récapitulons.", ecrire("ti", 40, 90, "Ce qu'il faut retenir", couleur="rouge", taille=38, d=1.0))
        for i, (v, e) in enumerate(points):
            self.dit(v, ecrire("rz%d" % i, 60, 168 + 82 * i, "%d. %s" % (i + 1, e), taille=33, d=1.8))
        self.dit(fin)
