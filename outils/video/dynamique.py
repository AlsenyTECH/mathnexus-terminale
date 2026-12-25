# -*- coding: utf-8 -*-
"""Gestes communs aux tutos de dynamique : question, page, résumé, gros plan sur la pente."""
import math
from tuto import *

T1, T2, T3, T4 = 1.0, 1.639, 3.039, 5.039      # bas de la pente, choc, sol rugueux, arrêt (secondes réelles)
S30, C30 = 0.5, math.sqrt(3) / 2
PENTE = [(800, 400), (1180, 619.4), (800, 619.4)]


def page(T, garder=("piste",)):
    """Efface le tableau, sauf la piste."""
    T.fait(efface(garder=garder), duree=0.6)


def question(T, n, texte, voix):
    page(T)
    T.dit(voix, ecrire("q", 40, 298, "Question %d.  %s" % (n, texte), couleur="rouge", taille=34, d=1.6))


def pente(a=0.0, f=0.42):
    """La pente en gros plan et le chariot, à la fraction f de la descente. Rend (gestes, Gx, Gy)."""
    x, y = 800 + 380 * f, 400 + 219.4 * f
    gx, gy = x + 34 * S30, y - 34 * C30
    return [poly("sol", PENTE, bord=PENTE, a=a), chariot("gp", x, y, w=100, h=72, angle=30, a=a + 0.02),
            ecrire("al", 1094, 583, "$\\alpha$", couleur="noir", taille=30, a=a + 0.02)], gx, gy


def objectif(T, titre, lignes, y0=95, pas=62):
    """Le tableau d'objectif : un titre, puis des lignes [(voix, écrit, couleur)]."""
    for i, (voix, ecrit, couleur) in enumerate(lignes):
        gestes = [ecrire("ob%d" % i, 60, y0 + 70 + pas * i, ecrit, couleur=couleur, taille=32, a=0.15, d=2.0)]
        if i == 0:
            gestes.insert(0, ecrire("ob", 40, y0, titre, couleur="rouge", taille=38, a=0.0, d=1.0))
        T.dit(voix, *gestes)


def resume(T, points, fin):
    T.section("En résumé", "Ce qu'il faut retenir de cette vidéo.")
    page(T, garder=())
    T.dit("Récapitulons.", ecrire("rz", 40, 95, "Ce qu'il faut retenir", couleur="rouge", taille=38, d=1.0))
    for i, (voix, ecrit) in enumerate(points):
        T.dit(voix, ecrire("rz%d" % i, 60, 175 + 80 * i, "%d. %s" % (i + 1, ecrit), taille=34, d=2.0))
    T.dit(fin)
