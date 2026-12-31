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
ok(round(29*2.07) == 60 == M("C3H8O") and (60 - 18)//14 == 3, "densité 2,07 : n = 3")
ok(Q(20, 100)/(Q(25, 100) - Q(20, 100)) == 4, "combustion : 0,20 mol de CO2 et 0,25 mol d'eau, n = 4")
ok(M("C5H10") == 70 and M("C5H12O") == 88 and Q(66, 10)/88*70/7 == Q(3, 4), "guidé : rendement 75 %")
nc, nh = Q(66, 10)/M("CO2"), Q(36, 10)/M("H2O")
ok(nc == Q(15, 100) and nh == Q(20, 100) and nc/(nh - nc) == 3 and 3/(nh - nc) == 60 == M("C3H8O"), "type bac : C3H8O, M = 60")
ok(M("C3H6") == 42 and Q(45, 10)/60*42/Q(42, 10) == Q(3, 4), "type bac : rendement 75 %")
ok(abs(29*1.93/14 - 4) < 0.01, "alcène mystère : n = 4")

# ─────────────────────────────── Étape « oxydation »
for f in ["CH3-CH2-CH(OH)-CH2-CH3", "CH3-CH(CH3)-CH2-CH2-OH", "CH3-CH2-C(CH3)=CH2", "CH3-CH(CH3)-CH=CH2"]:
    ok(set(valences(f)) == {4}, "quatre liaisons par carbone : " + f)
ok(all(atomes(f) == atomes("C5H12O") for f in ["CH3-CH2-CH(OH)-CH2-CH3", "CH3-CH(CH3)-CH2-CH2-OH", "CH3-C(CH3)(OH)-CH2-CH3"]), "l'enquête : trois isomères C5H12O")
ok(atomes("CH3-CO-CH3") == atomes("C3H6O") and atomes("CH3-CH(CH3)-CH2-COOH") == atomes("C5H10O2") and atomes("CH3-CH(CH3)-CHO") == atomes("C4H8O")
   and atomes("CH3-CH2-CO-CH2-CH3") == atomes("C5H10O") and atomes("CH3-COOH") == atomes("C2H4O2"), "formules des produits d'oxydation")


def oxydation(alcool, produit, oxydant):
    """Équilibre à partir des demi-équations : rend (alcool, oxydant, H+, produit, réduit, eau) en plus petits entiers."""
    a, b = atomes(alcool), atomes(produit)
    eau = b["O"] - a["O"]                    # eau apportée dans la demi-équation de l'alcool
    e = a["H"] + 2*eau - b["H"]              # autant de H+ que d'électrons
    red, eo, h, w = {"Cr": (2, 6, 14, 7), "Mn": (1, 5, 8, 4)}[oxydant]
    from math import gcd
    k = e*eo//gcd(e, eo)
    x, y = k//e, k//eo
    r = (x, y, y*h - x*e, x, y*red, y*w - x*eau)
    ion = {"Cr": ("Cr2O7", -2, "Cr", 3), "Mn": ("MnO4", -1, "Mn", 2)}[oxydant]
    ok(bilan([(r[0], alcool), (r[1], ion[0]), (r[2], "H")], [(r[3], produit), (r[4], ion[2]), (r[5], "H2O")], r[1]*ion[1] + r[2], r[4]*ion[3]),
       "%s → %s par %s : %s" % (alcool, produit, ion[0], r))
    return r


ok(oxydation("C4H10O", "C4H8O", "Cr") == (3, 1, 8, 3, 2, 7), "coefficients : modèle, butanal, oxydant en défaut")
ok(oxydation("C4H10O", "C4H8O2", "Cr") == oxydation("C2H6O", "C2H4O2", "Cr") == oxydation("C5H12O", "C5H10O2", "Cr") == (3, 2, 16, 3, 4, 11), "coefficients : acides en excès")
ok(oxydation("C4H10O", "C4H8O", "Mn") == oxydation("C3H8O", "C3H6O", "Mn") == (5, 2, 6, 5, 2, 8), "coefficients : permanganate")
ok(bilan([(3, "C4H10O"), (1, "Cr2O7"), (8, "H3O")], [(3, "C4H8O"), (2, "Cr"), (15, "H2O")], 6, 6), "version H3O+ : 15 H2O")
ok(bilan([(1, "C2H6O"), (Q(1, 2), "O2")], [(1, "C2H4O"), (1, "H2O")]) and bilan([(1, "C2H6O"), (1, "O2")], [(1, "C2H4O2"), (1, "H2O")]), "lampe sans flamme")
ok(Q(444, 100)/(3*74*Q(1, 10)) == Q(1, 5), "volume d'oxydant : 0,20 L")
ok(M("C3H6O") == 58 and Q(464, 100)/58*60/6 == Q(8, 10), "guidé : rendement 80 %")
Ca = Q(5, 100)*20/10
ok(Ca == Q(1, 10) and Q(220, 100)/(Ca*Q(1, 4)) == 88 == M("C5H12O"), "type bac : Ca = 0,10 mol/L, M = 88 g/mol")
ok(round(float(2*Q(220, 100)/(3*88*Q(1, 10))), 2) == 0.17, "type bac : V0 = 0,17 L")

print("\n%d erreur(s)" % echecs)
sys.exit(1 if echecs else 0)
