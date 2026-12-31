"""Contrôle des équations et des calculs du parcours chimie-organique. Lancer : python outils/verif_chimie_organique.py

Les formules semi-développées sont lues comme des textes : on compte les atomes et les liaisons de chaque carbone.
"""
import re
import sys
from fractions import Fraction as Q

MASSES = dict(C=12, H=1, O=16, N=14, Na=23, S=32, P=31, K=39, Cr=52, Mn=55)
echecs = 0


def ok(test, nom):
    global echecs
    echecs += not bool(test)
    print(("ok     " if test else "ERREUR ") + nom)


def atomes(f):
    """CH3-CH(CH3)-CH2-OH ou C4H10O → {C: …, H: …}. Les parenthèses avec un nombre devant ou derrière sont développées."""
    f = f.replace("-", "").replace("=", "")
    while "(" in f:
        f = re.sub(r"\(([^()]*)\)(\d*)", lambda m: m.group(1) * int(m.group(2) or 1), f)
    d = {}
    for e, n in re.findall(r"([A-Z][a-z]?)(\d*)", f):
        d[e] = d.get(e, 0) + int(n or 1)
    return d


def M(f): return sum(MASSES[e] * n for e, n in atomes(f).items())


def bilan(gauche, droite, qg=0, qd=0):
    """Même nombre de chaque atome et même charge des deux côtés. Un côté : [(coefficient, formule), …]."""
    def somme(cote):
        d = {}
        for k, f in cote:
            for e, n in atomes(f).items():
                d[e] = d.get(e, 0) + Q(k) * n
        return d
    return somme(gauche) == somme(droite) and qg == qd


def valences(f):
    """Chaque carbone de la chaîne écrite a-t-il quatre liaisons ? Rend la liste des nombres de liaisons."""
    r = []
    morceaux = re.split(r"([-=])", f)
    noeuds, liens = morceaux[::2], morceaux[1::2]
    for i, n in enumerate(noeuds):
        if not n.lstrip("(").startswith("C") and not re.match(r"\(CH3\)\d", n):
            continue
        v = (0 if i == 0 else 1 + (liens[i - 1] == "=")) + (0 if i == len(liens) else 1 + (liens[i] == "="))
        for g, k in re.findall(r"\(([^()]*)\)(\d*)", n):
            v += int(k or 1)
        reste = re.sub(r"\([^()]*\)\d*", "", n)
        v += sum(int(k or 1) for k in re.findall(r"H(\d*)", reste))
        r.append(v)
    return r


# ─────────────────────────────── Étape « alcools »
QUATRE = ["CH3-CH2-CH2-CH2-OH", "CH3-CH2-CH(OH)-CH3", "CH3-CH(CH3)-CH2-OH", "CH3-C(CH3)(OH)-CH3"]
ok(all(atomes(f) == atomes("C4H10O") for f in QUATRE), "les quatre flacons : C4H10O")
FORMULES = QUATRE + ["CH3-CH2-CH=CH2", "CH3-CH=CH-CH3", "(CH3)2C=CH2", "CH3-CH2-CH(CH3)-CH2-OH", "CH3-C(CH3)(OH)-CH2-CH3", "CH3-CH(CH3)-CH(OH)-CH3",
                     "(CH3)2C=CH-CH3", "CH2=C(CH3)-CH2-CH3", "CH3-CH(C2H5)-CH2-OH", "CH3-CH2-C(CH3)(OH)-CH3", "CH3-CH2-CH2-OH", "CH3-CH(OH)-CH3", "CH3-CH=CH2"]
for f in FORMULES:
    ok(set(valences(f)) == {4}, "quatre liaisons par carbone : " + f)
ok(5 in valences("CH3-C(CH3)(CH3)(OH)-CH3"), "2,2-diméthylpropan-2-ol : cinq liaisons, impossible")
ok(all(M("C%dH%dO" % (n, 2*n + 2)) == 14*n + 18 for n in range(1, 9)), "M = 14n + 18")
ok(bilan([(1, "C4H8"), (1, "H2O")], [(1, "C4H10O")]), "hydratation du but-1-ène")
ok(bilan([(2, "CH3-CH2-OH")], [(1, "CH3-CH2-O-CH2-CH3"), (1, "H2O")]), "éther-oxyde")
ok(atomes("C2H6O") == dict(C=2, H=6, O=1), "éthanol, donc 4 C, 12 H, 2 O pour deux molécules")
ok(bilan([(1, "C5H10"), (1, "H2O")], [(1, "C5H12O")]) and bilan([(1, "C3H6"), (1, "H2O")], [(1, "C3H8O")]), "hydratation : guidé et type bac")
ok(all(bilan([(1, "C%dH%dO" % (n, 2*n + 2)), (Q(3*n, 2), "O2")], [(n, "CO2"), (n + 1, "H2O")]) for n in range(1, 9)), "combustion : 3n/2 O2")
ok(M("C4H8") == 56 and M("C4H10O") == 74 and Q(8, 10)*Q(14, 56)*74 == Q(148, 10), "modèle : 14,8 g de butan-2-ol")
ok(round(1600/21.6) == 74 and (74 - 18)//14 == 4, "21,6 % d'oxygène : n = 4")
ok(M("C5H10") == 70 and M("C5H12O") == 88 and Q(66, 10)/88*70/7 == Q(3, 4), "guidé : rendement 75 %")
nc, nh = Q(66, 10)/M("CO2"), Q(36, 10)/M("H2O")
ok(nc == Q(15, 100) and nh == Q(20, 100) and nc/(nh - nc) == 3 and 3/(nh - nc) == 60 == M("C3H8O"), "type bac : C3H8O, M = 60")
ok(M("C3H6") == 42 and Q(45, 10)/60*42/Q(42, 10) == Q(3, 4), "type bac : rendement 75 %")
ok(abs(29*1.93/14 - 4) < 0.01, "alcène mystère : n = 4")

print("\n%d erreur(s)" % echecs)
sys.exit(1 if echecs else 0)
