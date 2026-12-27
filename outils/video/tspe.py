# -*- coding: utf-8 -*-
"""Couche commune aux vidéos de Terminale spécialité : pages, lignes posées l'une sous l'autre, repère, points, résumé."""
from tuto import *
from tuto import _g


class Video(Tuto):
    def __init__(self, nom, titre):
        super().__init__(nom, titre, lent=True)
        self.y, self.n = 95, 0

    def page(self, titre, note="", y=95):
        """Un tableau neuf."""
        self.section(titre, note)
        if self.repliques:
            self.fait(efface(), duree=0.6)
        self.y = y

    def l(self, texte, a=0.0, h=52, x=40, couleur="bleu", taille=34, cadre=None, id=None, d=None, **k):
        """Une ligne manuscrite sous la précédente."""
        self.n += 1
        g = ecrire(id or "l%d" % self.n, x, self.y, texte, couleur=couleur, taille=taille, a=a, cadre=cadre, d=d, **k)
        self.y += h
        return g

    def f(self, tex, a=0.0, h=70, x=60, couleur="", taille=29, cadre=None, id=None, d=1.4):
        """Une formule sous la précédente."""
        self.n += 1
        g = formule(id or "f%d" % self.n, x, self.y, tex, couleur=couleur, taille=taille, a=a, d=d, cadre=cadre)
        self.y += h
        return g

    def resume(self, *points):
        self.page("En résumé", "Refais l'exemple seul, sans regarder la vidéo.")
        self.dit("Récapitulons. Voici ce qu'il faut retenir.", self.l("Ce qu'il faut retenir", couleur="rouge", taille=42, h=95))
        for i, p in enumerate(points, 1):
            dit, ecrit = p if isinstance(p, tuple) else (p, p)
            self.dit(dit, self.l("%d. %s" % (i, ecrit), x=60, taille=36, h=88, d=1.6))
        self.dit("Maintenant, prends une feuille et refais l'exemple seul, sans regarder. À bientôt !")


def point(id, x, y, couleur="bleu", r=6, a=0.0):
    return _g("mobile", a, 0.3, id=id, x=x, y=y, forme="point", r=r, couleur=couleur)


class Repere:
    """Repère orthogonal : (ox, oy) en pixels, ux et uy pixels par unité."""
    def __init__(self, ox, oy, ux, uy):
        self.ox, self.oy, self.ux, self.uy = ox, oy, ux, uy

    def X(self, x): return round(self.ox + self.ux * x, 1)

    def Y(self, y): return round(self.oy - self.uy * y, 1)

    def axes(self, xmax, ymax, a=0.0, xmin=0, ymin=0):
        return [fleche("ax", self.X(xmin), self.oy, self.X(xmax), self.oy, couleur="noir", a=a, epaisseur=2.5),
                fleche("ay", self.ox, self.Y(ymin), self.ox, self.Y(ymax), couleur="noir", a=a, epaisseur=2.5)]

    def seg(self, id, x1, y1, x2, y2, **k):
        return trait(id, self.X(x1), self.Y(y1), self.X(x2), self.Y(y2), **k)

    def pt(self, id, x, y, **k): return point(id, self.X(x), self.Y(y), **k)
