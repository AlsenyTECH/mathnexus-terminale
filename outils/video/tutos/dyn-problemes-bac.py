# -*- coding: utf-8 -*-
"""Dynamique, étape « problemes-bac ». Valeurs contrôlées par outils/verif_dynamique_suite.py."""
from cours import *

T = TUTO = Lecon("dyn-problemes-bac", "Réussir un problème de bac")
T.objectif([
    ("Bonjour ! Tu connais maintenant tous les morceaux de la dynamique. Aujourd'hui, on apprend à les enchaîner, comme au bac.", "Enchaîner les situations, comme au bac."),
    ("La difficulté n'est pas le calcul. C'est de changer d'outil au bon moment.", "La difficulté : changer d'outil au bon moment."),
    ("La méthode tient en trois mots : je découpe, je choisis, je passe le relais.", "!Je découpe. Je choisis. Je passe le relais."),
])
# piste-saut : 130 px = 1 m
K = 150
BX, BY = 330, 520
S30, C30 = .5, cos(rad(30))
AX, AY = BX - 260, BY - 1.8 * K
CX = BX + 2 * K * .8
R = .5 * K
DX, DY = CX + R * sin(rad(60)), BY - R * .5
def parcours():
    p = []
    n1 = 40
    for i in range(n1 + 1): u = (i / n1) ** 2; p.append((AX + (BX - AX) * u, AY + (BY - AY) * u))
    for i in range(1, 29): u = i / 28; s = u * (1 + .09 * (1 - u)); p.append((BX + (CX - BX) * s, BY))
    for i in range(1, 9): a = rad(60) * i / 8; p.append((CX + R * sin(a), BY - R * (1 - cos(a))))
    for i in range(1, 56): t = .8345 * i / 55; p.append((DX + K * 2.236 * t, DY - K * (3.873 * t - 5 * t * t)))
    return [(x, y - 12) for x, y in p]
T.section("Regarde", "Je coupe dès que les forces changent.")
T.fait(efface(), duree=0.6)
arc = [(CX + R * sin(rad(6 * i)), BY - R * (1 - cos(rad(6 * i)))) for i in range(11)]
T.dit("Voici le problème. Une pente lisse, un plat rugueux, un arc de cercle, puis un saut.", ecrire("ti", 40, 82, "Une pente, un plat, un arc, un saut", couleur="rouge", taille=36),
      poly("s", [(AX, AY), (BX, BY), (CX, BY)] + arc + [(DX, BY), (1240, BY), (1240, BY + 14), (AX, BY + 14)], bord=[(AX, AY), (BX, BY), (CX, BY)] + arc + [(DX, BY), (1240, BY)]),
      trait("rug", BX, BY + 3, CX, BY + 3, couleur="orange", epaisseur=6), mobile("b", "balle", *parcours()[0], r=12),
      *[ecrire("n" + n, x, y, "$%s$" % n, couleur="noir", taille=34) for n, x, y in [("A", AX - 34, AY - 30), ("B", BX - 12, BY + 14), ("C", CX - 12, BY + 14), ("D", DX + 8, DY - 6)]])
T.fait(suit("b", parcours(), 5.0, trace="bleu", tirets=True), duree=5.4)
T.dit("Combien de morceaux ? Je coupe à chaque fois que les forces changent. En B, le frottement apparaît. En C, la piste devient un cercle. En D, il n'y a plus de contact. Quatre morceaux.",
      entoure("eB", BX - 14, BY - 14, 28, 28, a=0.3), entoure("eC", CX - 14, BY - 14, 28, 28, a=0.5), entoure("eD", DX - 14, DY - 14, 28, 28, a=0.7), ecrire("q4", 700, 150, "4 morceaux", couleur="rouge", taille=42, a=0.9))
T.choix([
    ("De A à B, une vitesse : T E C.", "A → B : pente lisse, une vitesse", "TEC"),
    ("De B à C, avec un frottement : T E C encore.", "B → C : plat rugueux", "TEC, avec le travail de f"),
    ("De C à D, sur le cercle : T E C pour la vitesse, puis T C I sur n pour la réaction.", "C → D : arc de cercle", "TEC, puis TCI vers le centre"),
    ("Après D, un projectile : T C I, et la chaîne.", "après D : en l'air", "projectile : TCI et la chaîne"),
], voix="Maintenant, un outil par morceau.", entetes=("Le morceau", "Mon outil"))
T.page("Je calcule, morceau par morceau", "Allons-y. Une masse de cent grammes, qui part d'un mètre quatre-vingts de haut.", fig="pb-piste", w=540, fx=715, hmax=260, section="Le relais", note="La vitesse à la fin d'un morceau est celle du début du suivant.")
T.l("Morceau un : v carré égale deux g h. Six mètres par seconde en B.", "A → B :  $v_B=\\sqrt{2gh}=6$ m/s")
T.l("Morceau deux : je pars de six. On mesure cinq en C. Le T E C donne le frottement.", "B → C :  $\\frac12m(v_C^2-v_B^2)=-f\\times BC$", "$v_C=5$ m/s,  donc  $f=0{,}275$ N")
T.l("Morceau trois : je pars de cinq. Il monte de vingt-cinq centimètres. v D carré vaut vingt.", "C → D :  $v_D^2=v_C^2-2gh'=20$")
T.l("Morceau quatre : je pars avec v D. Et dans quelle direction ? La tangente à la piste : soixante degrés.", "après D :  $\\vec v_D$ à 60° ,  $y=-x^2+1{,}73\\,x$")
T.l("Et au sol ? De C jusqu'au sol, c'est la même hauteur, sans frottement. Donc la même vitesse : cinq mètres par seconde. Un contrôle gratuit.", "+Contrôle :  $v_I=v_C=5$ m/s  (même hauteur)")
T.page("Les passages dangereux", "Trois passages font perdre des points.", section="Attention", note="C'est aux raccords qu'on se trompe, pas dans les calculs.")
T.l("Au choc : jamais de T E C par-dessus. J'arrête, j'écris la quantité de mouvement, et je repars.", "*1. Au choc : jamais de TEC par-dessus.", "    quantité de mouvement, puis je repars")
T.l("À l'entrée d'un arc : la vitesse ne change pas, mais la réaction, si. Elle passe d'un coup de m g, à m g plus m v carré sur R.", "*2. À l'entrée d'un arc : $R_N$ saute.", "    de $mg$  à  $mg+m\\dfrac{v^2}{R}$")
T.l("Pour le projectile : regarde où est l'origine. Le sol n'est pas toujours à y égale zéro.", "*3. Projectile : où est l'origine ?")
T.l("Et si une question te bloque ? Quand le résultat est donné, écris : on admet que. Et continue. Ne perds pas les points suivants.", "+Bloqué ? « On admet que… », et je continue.")
T.atoi("À toi. Un pendule heurte une bille, qui tombe de la table. Combien de morceaux, et quels outils ?", "Trois morceaux. T E C pour la descente. Quantité de mouvement pour le choc. Projectile pour la chute.", "+TEC, quantité de mouvement, projectile.",
       ecrit="Un pendule heurte une bille, qui tombe de la table. Combien de morceaux ? Quels outils ?", s=8)
T.resume([
    ("Un : je lis tout, et je refais le schéma en grand.", "Je lis tout, je refais le schéma."),
    ("Deux : je coupe dès que les forces changent.", "Je coupe quand les forces changent."),
    ("Trois : un morceau, un outil. La vitesse passe le relais.", "Un morceau, un outil. La vitesse passe le relais."),
    ("Quatre : je contrôle avec l'énergie quand il n'y a pas de frottement.", "Je contrôle avec l'énergie."),
], "Fais maintenant le problème guidé, puis les trois problèmes seul. Et ensuite, les évaluations. Bon courage !")
