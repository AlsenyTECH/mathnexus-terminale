# -*- coding: utf-8 -*-
"""Dynamique, le projectile, en UNE vidéo : le tir oblique à fond (TCI, vitesses, positions, trajectoire), puis flèche, portée, obstacle, tir horizontal.
Valeurs : outils/verif_dynamique_suite.py (v0 = 20 m/s, cos = 0,8, sin = 0,6)."""
from prof import *

T = TUTO = Cours("dyn-tir", "Le projectile")
OX, OY, K = 700, 500, 13.6      # 38,4 m sur 522 px ; hauteur doublée pour bien voir
KY = 34
P = lambda t: (OX + K * 16 * t, OY - KY * (12 * t - 5 * t * t))
def axes(): return [vec("ax", OX - 20, OY, 560, 0, "x", "gris", w=3, fl=False, lx=6, ly=34), vec("ay", OX, OY + 20, 0, -390, "y", "gris", w=3, fl=False, lx=-24, ly=16), lettre("O", OX - 22, OY + 34, "O")]
S = P(1.2)
Pv = r"\textcolor{#bd1f2b}{\vec P}"

T.section("Le problème", "Une seule force pendant tout le vol : le poids.")
T.montre(0.4, *axes(), mobile("b", *P(0), "balle", r=13, couleur="bleu"))
T.dit("Bonjour ! Un ballon est lancé à vingt mètres par seconde, ", [vec("v0", OX, OY, 104, -132, "v", "violet", ind="0", lx=26, ly=-4), ligne("arc", [[OX + 60, OY], [OX + 57, OY - 22], [OX + 48, OY - 43], [OX + 38, OY - 48]], "bleu", 3), lettre("al", OX + 82, OY - 20, "α", "bleu")], "avec un angle alpha au-dessus du sol. ", [suit("b", echant(P, 0, 2.4), 2.2, trace="gris", tirets=True)],
      "Il monte, il redescend. À quelle hauteur ? À quelle distance ? Tout le monde a peur de ce chapitre, et pourtant il n'y a qu'une seule force.")
T.dit("Laquelle ? Pendant le vol, le pied ne touche plus le ballon. L'air, on le néglige. Il ne reste que ", [suit("b", [list(P(2.4)), list(P(0.7))], 0.6), vec("P", *P(0.7), 0, 105, "P", "rouge")], "le poids. Théorème du centre d'inertie : ", [formule("a1", 40, 95, Pv + r"=m\,\vec a\ \Rightarrow\ m\vec g=m\vec a\ \Rightarrow\ \vec a=\vec g", taille=33)], "le poids égale m a. La masse s'en va : a égale g, du début à la fin.")

T.section("Deux mouvements en un", "On projette : rien sur Ox, tout sur Oy.")
T.dit("Je projette. Sur O x, l'horizontale : le poids est vertical, il ne donne rien. ", [formule("x1", 40, 165, r"Ox:\quad a_x=0", taille=34)], "a x égale zéro. Sur O y, qui monte, le poids descend : ", [formule("y1", 40, 225, r"Oy:\quad a_y=-g", taille=34, couleur="rouge")], "a y égale moins g. Voilà toute l'idée : le ballon fait deux mouvements à la fois. Il avance sans jamais accélérer, et il monte puis retombe, comme si on l'avait lancé tout droit.")
T.dit("La vitesse de départ, maintenant. Elle est de travers, donc on la coupe en deux. ", [efface(["P"], d=0.3), vec("vx", OX, OY, 104, 0, "", "violet", w=5), vec("vy", OX, OY, 0, -132, "", "violet", w=5), ligne("p1", [[OX + 104, OY - 132], [OX + 104, OY]], "violet", 2, tirets=True), ligne("p2", [[OX + 104, OY - 132], [OX, OY - 132]], "violet", 2, tirets=True)],
      "Le côté qui touche l'angle, horizontal : v zéro cosinus alpha. Le côté en face, vertical : v zéro sinus alpha. ", [formule("v0f", 40, 300, r"\vec v_0\ \left(v_0\cos\alpha\ ;\ v_0\sin\alpha\right)=(16\ ;\ 12)", taille=32, couleur="violet")], "Ici, seize, et douze mètres par seconde.")
T.dit([efface(["a1", "vx", "vy", "p1", "p2"], d=0.4)], "De l'accélération à la vitesse, on prend une primitive. Sur O x, rien ne change : ", [formule("x2", 40, 375, r"v_x=v_0\cos\alpha", taille=34)], "la vitesse reste v zéro cosinus alpha. Sur O y, elle perd g chaque seconde : ", [formule("y2", 40, 430, r"v_y=-g\,t+v_0\sin\alpha", taille=34, couleur="rouge")], "moins g t, plus la vitesse de départ. ",
      "Encore une primitive, et on a la position. ", [formule("x3", 40, 500, r"x=v_0\cos\alpha\;t", taille=34), formule("y3", 40, 555, r"y=-\tfrac12g\,t^2+v_0\sin\alpha\;t", taille=34, couleur="rouge")], "x égale v zéro cosinus alpha, fois t. y égale moins un demi de g t carré, plus v zéro sinus alpha, fois t. On part de l'origine, donc on n'ajoute rien.", apres=0.9)

T.section("La trajectoire", "On chasse le temps entre x et y.")
T.dit([efface(["x1", "y1", "v0f", "x2", "y2", "x3", "y3"], d=0.5), formule("x3", 40, 95, r"x=16\,t", taille=34), formule("y3", 40, 150, r"y=-5t^2+12\,t", taille=34, couleur="rouge")], "Avec nos nombres : x égale seize t, y égale moins cinq t carré, plus douze t. Ces deux lignes suffisent pour tout le reste. ",
      "Pour avoir le dessin de la trajectoire, on élimine le temps. De la première, je tire ", [formule("t1", 40, 220, r"t=\dfrac{x}{v_0\cos\alpha}", taille=34)], "t égale x sur v zéro cosinus alpha. Et je le mets dans la seconde : ", [formule("t2", 40, 320, r"y=-\dfrac{g}{2v_0^2\cos^2\alpha}\,x^2+x\tan\alpha", taille=33, cadre="rouge")], "voilà l'équation de la trajectoire. Du x carré : c'est une parabole.", apres=0.9)

T.section("Les trois questions", "Le sommet, le point de chute, l'obstacle.")
T.dit([efface(["t1", "t2"], d=0.4)], "Première question : la hauteur maximale. ", [suit("b", echant(P, 0.7, 1.2), 0.8), vec("vs", S[0], S[1], 104, 0, "v", "violet", ind="x")], "Au sommet, le ballon ne monte plus, et ne descend pas encore. C'est v y qui est nulle, pas la vitesse : il avance toujours. ", [formule("q1", 40, 220, r"v_y=0:\quad -10t+12=0\ \Rightarrow\ t=1{,}2\ \text{s}", taille=31)],
      "Donc t égale un virgule deux seconde. ", [formule("q2", 40, 270, r"y=-5\times1{,}44+12\times1{,}2=7{,}2\ \text{m}", taille=31, couleur="rouge"), ligne("H", [[S[0], S[1]], [S[0], OY]], "vert", 3, tirets=True), lettre("Hn", S[0] + 26, (S[1] + OY) / 2, "H", "vert")], "Je mets cette date dans y : sept mètres vingt.")
T.dit("Deuxième question : où retombe-t-il ? Au sol, y est nul. ", [efface(["vs"], d=0.3), suit("b", echant(P, 1.2, 2.4), 1.2), formule("q3", 40, 345, r"y=0:\quad t(-5t+12)=0\ \Rightarrow\ t=2{,}4\ \text{s}", taille=31)], "Deux solutions : t égale zéro, c'est le départ. Et t égale deux virgule quatre secondes, c'est la chute. ", [formule("q4", 40, 395, r"x=16\times2{,}4=38{,}4\ \text{m}", taille=31, couleur="rouge"), lettre("I", P(2.4)[0] - 22, OY + 36, "I")], "Je la mets dans x : trente-huit mètres quarante.")
mx = OX + K * 10
T.dit("Troisième question : passe-t-il au-dessus d'un mur ? ", [ligne("mur", [[mx, OY], [mx, OY - 2 * KY]], "orange", 10), ecrire("mt", mx - 30, OY + 8, "10 m", couleur="orange", taille=27)], "Le mur est à dix mètres, il fait deux mètres de haut. Je calcule la hauteur du ballon juste au-dessus du mur : ", [formule("q5", 40, 470, r"x=10:\ t=0{,}625\ \text{s},\ y\approx5{,}5\ \text{m}>2\ \text{m}", taille=28), suit("b", [list(P(2.4)), list(P(0.625))], 0.5)], "cinq mètres cinquante. C'est plus que deux : il passe. N'oublie jamais d'écrire la comparaison, c'est elle qui rapporte les points.", apres=1.0)

H = lambda t: (OX + 110 + 13 * 15 * t, 180 + 16 * 5 * t * t)
T.section("Nouveau schéma : tir horizontal", "Même routine. Seuls le départ et la vitesse de départ changent.")
T.dit([efface(garder=["ax", "ay", "O"], d=0.5)], "On change de situation. Une bille quitte une table, à vingt mètres du sol, avec une vitesse horizontale de quinze mètres par seconde. ", [ligne("tab", [[OX, 180], [OX + 110, 180], [OX + 110, OY]], "noir", 5), mobile("b", *H(0), "balle", r=13, couleur="bleu"), vec("v0", OX + 125, 165, 100, 0, "v", "violet", ind="0"), lettre("h", OX - 24, 190, "h", "vert")],
      "Quelle est la force ? Toujours le poids, tout seul. ", [formule("a1", 40, 95, Pv + r"=m\,\vec a\ \Rightarrow\ \vec a=\vec g", taille=34), formule("a2", 40, 155, r"a_x=0\qquad a_y=-g", taille=34)], "Donc a égale g. a x égale zéro, a y égale moins g. Rien n'a changé.")
T.dit("Ce qui change, c'est le départ. La vitesse est horizontale : v zéro sur O x, et zéro sur O y. Et la bille part de la hauteur h. ", [formule("x3", 40, 230, r"x=v_0\,t=15\,t", taille=34), formule("y3", 40, 290, r"y=-\tfrac12g\,t^2+h=-5t^2+20", taille=34, couleur="rouge")], "x égale v zéro t. y égale moins un demi de g t carré, plus h. ", [suit("b", echant(H, 0, 2), 1.6, trace="gris", tirets=True)],
      "Elle touche le sol quand y est nul : ", [formule("q1", 40, 370, r"5t^2=20\ \Rightarrow\ t=2\ \text{s}\qquad x=30\ \text{m}", taille=32)], "deux secondes, à trente mètres. Et remarque : v zéro n'intervient pas dans la durée. Lancée plus vite, elle va plus loin, mais elle tombe dans le même temps.")
T.dit("Et si on te demande la vitesse au sol ? Pas besoin de tout cela. ", [formule("q2", 40, 440, r"\tfrac12mv^2-\tfrac12mv_0^2=mg\,h\ \Rightarrow\ v^2=225+400", taille=28), formule("q3", 40, 500, r"v=25\ \text{m/s}", taille=34, couleur="rouge")], "Énergie cinétique, une ligne, et on trouve vingt-cinq mètres par seconde.", apres=1.0)

T.section("À retenir", "Une chaîne : accélération, vitesse, position. Puis je traduis la question.")
T.dit([efface(d=0.5)], "On résume. Le projectile, c'est une chaîne. ", [ecrire("k1", 40, 100, "TCI  →  accélération  →  vitesse  →  position  →  trajectoire", couleur="rouge", taille=36)], "Le théorème donne l'accélération. Une primitive donne la vitesse. Une autre donne la position. ",
      [table("t", 40, 185, [["La hauteur maximale", "$v_y=0$"], ["Le point de chute", "$y=0$ (ou la hauteur du sol)"], ["L'obstacle", "je calcule $y$ à cet endroit, et je compare"], ["La vitesse en un point", "énergie cinétique"]], entetes=["On me demande", "J'écris"], taille=30)], "Ensuite, je traduis la question. Le sommet : v y égale zéro. La chute : y égale zéro. L'obstacle : je calcule y, et je compare. À toi de jouer, avec le lancer du poids. À bientôt !")
