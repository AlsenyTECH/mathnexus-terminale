"""Contrôle des calculs de l'étape « chocs » (plateforme/physique-dynamique). Lancer : python outils/verif_dynamique_chocs.py"""
import sys
from math import acos, degrees
from sympy import Rational as Q, simplify, solve, sqrt, symbols

echecs = 0


def ok(test, nom):
    global echecs
    echecs += not bool(test)
    print(("ok     " if test else "ERREUR ") + nom)


def ec(m, v):
    return Q(1, 2)*m*v**2


def elastique(m1, v1, m2, v2=0):
    """Résout les deux conservations et garde la solution où il y a eu un choc."""
    a, b = symbols("a b", real=True)
    s = [x for x in solve([m1*v1 + m2*v2 - m1*a - m2*b, ec(m1, v1) + ec(m2, v2) - ec(m1, a) - ec(m2, b)], [a, b]) if x[1] != v2]
    return s[0]


g, sin30 = 10, Q(1, 2)
M1, M2, V1 = symbols("m1 m2 v1", positive=True)
a, b = elastique(M1, V1, M2)
ok(simplify(a - (M1 - M2)/(M1 + M2)*V1) == 0 and simplify(b - 2*M1/(M1 + M2)*V1) == 0, "formules du choc élastique, cible immobile")

ok(Q(20*3, 30) == 2 and Q(20*3 - 10*3, 30) == 1, "fiche 1 : 2 m/s ; face à face, 1 m/s")
ok(ec(20000, 3) == 90000 and ec(30000, 2) == 60000, "fiche 1 : 90 000 J puis 60 000 J")
ok(elastique(Q(3, 10), 4, Q(1, 10)) == (2, 6), "fiche 2 : 2 et 6 m/s")
ok(ec(Q(3, 10), 4) == Q(24, 10) and ec(Q(3, 10), 2) == Q(6, 10) and ec(Q(1, 10), 6) == Q(18, 10), "fiche 2 : 2,4 = 0,6 + 1,8 J")
ok(elastique(Q(1, 5), 3, Q(2, 5), Q(-3, 2)) == (-3, Q(3, 2)), "fiche 2, volet : −3 et 1,5 m/s")
ok(Q(1, 100)*800/4 == 2 and ec(Q(1, 100), 800) == 3200 and ec(4, 2) == 8, "fiche 3 : 2 m/s, 3200 J, 8 J")
m, M = Q(2, 100), Q(198, 100)
V = m*200/(M + m)
ok(V == 2 and V**2/(2*g) == Q(1, 5), "fiche 4 : V = 2 m/s, h = 0,2 m")
ok(ec(m, 200) == 400 and ec(m + M, V) == 4 and ec(m, 200)/((M + m)*g) == 20, "fiche 4 : 400 J, 4 J restants, faux h = 20 m")

L, m1, m2 = Q(16, 10), Q(1, 10), Q(3, 10)
h = L*(1 - Q(1, 2))
v = sqrt(2*g*h)
ok(h == Q(8, 10) and v == 4, "guidé 1 : h = 0,8 m, v1 = 4 m/s")
ok(elastique(m1, v, m2) == (-2, 2), "guidé 3 : −2 et 2 m/s")
ok(Q(4, 20) == Q(1, 5) and abs(degrees(acos(1 - 0.2/1.6)) - 29) < 0.1, "guidé 4 : h' = 0,2 m, angle 29°")
ok(ec(m2, 2)/Q(3, 10) == 2, "guidé 5 : d = 2 m")
ok(m1*v/(m1 + m2) == 1 and ec(m1, v) - ec(m1 + m2, 1) == Q(6, 10), "guidé 6 : 1 m/s, perte 0,6 J")

ok(elastique(700, 5, 700) == (0, 5), "exo 1 a : 0 et 5 m/s")
r = elastique(700, 5, 14)
ok(round(float(r[0]), 1) == 4.8 and round(float(r[1]), 1) == 9.8, "exo 1 b : 4,8 et 9,8 m/s")
ok([2*x + y for x, y in ((1, 4), (Q(3, 2), 3), (2, 3))] == [6, 6, 7], "exo 2 a : 6, 6, 7 kg·m/s")
ok([ec(2, x) + ec(1, y) for x, y in ((1, 4), (Q(3, 2), 3))] == [9, Q(27, 4)] and ec(2, 3) == 9, "exo 2 b : 9 J et 6,75 J")
ok(Q(10*200, 1000) == 2 and ec(1000, 2)/500 == 4 and 2/Q(500, 1000) == 4, "exo 3 a-c : 2 m/s, 4 m, 4 s")
ok(Q((10*200)**2, 2*500*2000) == 2, "exo 3 d : masse doublée, 2 m")

m1, m2, f = Q(1, 5), Q(1, 10), Q(35, 100)
vB = sqrt(2*g*Q(16, 10)*sin30)
vC = sqrt(vB**2 - 2*f*2/m1)
ok(vB == 4 and vC == 3, "exo 4 q1-2 : 4 et 3 m/s")
ok(elastique(m1, vC, m2) == (1, 4) and ec(m1, 3) == ec(m1, 1) + ec(m2, 4) == Q(9, 10), "exo 4 q4 : 1 et 4 m/s, 0,9 J")
ok(Q(16)/(2*g*sin30) == Q(16, 10), "exo 4 q5 : d = 1,6 m")
ok(m1*vC/(m1 + m2) == 2 and Q(4)/(2*g*sin30) == Q(4, 10) and Q(9, 10) - ec(m1 + m2, 2) == Q(3, 10), "exo 4 q6 : 0,4 m, perte 0,3 J")
ok(Q(1, 100)*500/5 == 1, "QCM : recul 1 m/s")

print("%d erreur(s)" % echecs)
sys.exit(1 if echecs else 0)
