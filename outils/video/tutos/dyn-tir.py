# -*- coding: utf-8 -*-
"""Dynamique, le projectile, en UNE vidéo. Refait le 31/12/2026 selon les remarques d'Alseny : g dessiné et projeté, chaque primitive avec ses
constantes (C1, C2 puis C3, C4) trouvées par les conditions initiales, la deuxième façon directe, tout en lettres jusqu'à la trajectoire,
et chaque question écrite à l'écran.
Valeurs : outils/verif_dynamique_suite.py (v0 = 20 m/s, cos = 0,8, sin = 0,6)."""
from prof import *

T = TUTO = Cours("dyn-tir", "Le projectile")
OX, OY, K = 700, 500, 13.6      # 38,4 m sur 522 px ; hauteur doublée pour bien voir
KY = 34
P = lambda t: (OX + K * 16 * t, OY - KY * (12 * t - 5 * t * t))
def axes(): return [vec("ax", OX - 20, OY, 560, 0, "x", "gris", w=3, fl=False, lx=6, ly=34), vec("ay", OX, OY + 20, 0, -390, "y", "gris", w=3, fl=False, lx=-24, ly=16), lettre("O", OX - 22, OY + 34, "O")]
S = P(1.2)
Pv = r"\textcolor{#bd1f2b}{\vec P}"
def cas_(g, a, b): return g + r"\begin{cases}" + a + r"\\" + b + r"\end{cases}"
AC = cas_(r"\vec a", "a_x=0", "a_y=-g")
VC = cas_(r"\vec v", r"v_x=v_0\cos\alpha", r"v_y=-g\,t+v_0\sin\alpha")
MC = cas_(r"\overrightarrow{OM}", r"x=v_0\cos\alpha\;t", r"y=-\tfrac12g\,t^2+v_0\sin\alpha\;t")

T.section("Le problème", "Une seule force pendant tout le vol : le poids.")
T.montre(0.4, *axes(), mobile("b", *P(0), "balle", r=13, couleur="bleu"))
T.dit("Bonjour ! Un ballon est lancé avec une vitesse v zéro, ", [vec("v0", OX, OY, 104, -132, "v", "violet", ind="0", lx=26, ly=-4), ligne("arc", [[OX + 60, OY], [OX + 57, OY - 22], [OX + 48, OY - 43], [OX + 38, OY - 48]], "bleu", 3), lettre("al", OX + 82, OY - 20, "α", "bleu")], "qui fait un angle alpha avec le sol. ", [suit("b", echant(P, 0, 2.4), 2.2, trace="gris", tirets=True)],
      "Il monte, il redescend. On veut savoir où il est à chaque instant. ", [ecrire("d1", 40, 95, "1. L'accélération", taille=36), ecrire("d2", 40, 150, "2. La vitesse", taille=36), ecrire("d3", 40, 205, "3. La position", taille=36), ecrire("d4", 40, 260, "4. La trajectoire", taille=36)],
      "Pour y arriver, on suit toujours la même chaîne : l'accélération, puis la vitesse, puis la position, puis la trajectoire. Et on garde les lettres jusqu'au bout. Les nombres viendront après.")

T.section("L'accélération", "TCI, puis projection de g sur les deux axes.")
T.question("Étape 1 : quelle est l'accélération ?")
T.dit([efface(["d1", "d2", "d3", "d4"], d=0.4)], "Première étape, l'accélération. Quelles forces ? Pendant le vol, le pied ne touche plus le ballon. L'air, on le néglige. Il ne reste que ", [suit("b", [list(P(2.4)), list(P(0.7))], 0.6), vec("P", *P(0.7), 0, 105, "P", "rouge")], "le poids. Théorème du centre d'inertie : ",
      [formule("a1", 40, 90, Pv + r"=m\,\vec a\ \Rightarrow\ m\vec g=m\vec a\ \Rightarrow\ \vec a=\vec g", taille=33)], "le poids égale m a. Le poids, c'est m g. La masse s'en va, et il reste : a égale g.")
T.dit("Dessinons g. ", [efface(["P"], d=0.3), vec("g", 1205, 105, 0, 105, "g", "rouge", lx=24, ly=-30)], "C'est une flèche verticale, dirigée vers le bas. Je la projette. Sur O x, l'horizontale : une flèche verticale ne donne rien. Donc g x égale zéro. Sur O y, qui monte : g descend, donc g y égale moins g. ",
      [formule("a2", 40, 170, cas_(r"\vec g", "g_x=0", "g_y=-g"), taille=33, couleur="rouge")], "On l'écrit avec une accolade : en haut la coordonnée sur x, en bas la coordonnée sur y. ", [formule("a3", 260, 170, r"\Rightarrow\quad " + AC, taille=33)], "Et comme a égale g, elles ont les mêmes coordonnées : a x égale zéro, a y égale moins g.", apres=0.9)

T.section("La vitesse", "Une primitive donne une constante. La vitesse de départ donne sa valeur.")
T.question("Étape 2 : quelle est la vitesse à l'instant t ?")
T.dit([efface(["a1", "a2", "a3"], d=0.4), formule("a4", 40, 90, AC, taille=32)], "Deuxième étape, la vitesse. L'accélération, c'est la dérivée de la vitesse. Donc pour revenir à la vitesse, on fait le chemin inverse : on prend une primitive. Attention, une primitive s'accompagne toujours d'une constante. ",
      "Sur x : quelle fonction a pour dérivée zéro ? Une constante. Je l'appelle C un. Sur y : la primitive de moins g, c'est moins g t, plus une autre constante, C deux. ", [formule("v1", 40, 205, cas_(r"\text{primitive :}\quad\vec v", "v_x=C_1", r"v_y=-g\,t+C_2"), taille=32)], "Voilà le vecteur vitesse, avec deux constantes à trouver.")
T.dit("Comment les trouver ? Avec ce que l'on connaît : la vitesse au départ, à t égale zéro. C'est v zéro. Elle est inclinée, donc je la coupe en deux. ", [vec("vx", OX, OY, 104, 0, "", "violet", w=5), vec("vy", OX, OY, 0, -132, "", "violet", w=5), ligne("p1", [[OX + 104, OY - 132], [OX + 104, OY]], "violet", 2, tirets=True), ligne("p2", [[OX + 104, OY - 132], [OX, OY - 132]], "violet", 2, tirets=True)],
      "Le côté qui touche l'angle : v zéro cosinus alpha. Le côté en face de l'angle : v zéro sinus alpha. ", [formule("v2", 40, 320, cas_(r"\text{à }t=0:\quad\vec v_0", r"v_0\cos\alpha", r"v_0\sin\alpha"), taille=32, couleur="violet")], "Ce sont les conditions initiales de la vitesse.")
T.dit("Je remplace t par zéro dans mes deux lignes. Sur x, il reste C un, donc C un égale v zéro cosinus alpha. Sur y, moins g fois zéro, ça fait zéro. Il reste C deux, donc C deux égale v zéro sinus alpha. ", [formule("v3", 40, 435, r"C_1=v_0\cos\alpha\qquad C_2=v_0\sin\alpha", taille=32, couleur="violet")],
      "Je remets ces valeurs à leur place. ", [formule("v4", 40, 500, VC, taille=33, cadre="rouge")], "Et voilà la vitesse à chaque instant. Sur x, elle ne change jamais. Sur y, elle diminue de g chaque seconde.", apres=1.0)

T.section("La position", "Même travail : une primitive, deux constantes, les conditions initiales.")
T.question("Étape 3 : où est le ballon à l'instant t ?")
T.dit([efface(["a4", "v1", "v2", "v3", "v4", "vx", "vy", "p1", "p2"], d=0.4), formule("w1", 40, 90, VC, taille=32)], "Troisième étape, la position. Même travail. La vitesse, c'est la dérivée de la position. Donc je prends encore une primitive. Sur x : la primitive d'une constante, c'est cette constante fois t. Donc v zéro cosinus alpha, fois t, plus C trois. ",
      "Sur y : la primitive de moins g t, c'est moins un demi de g t carré. Celle de v zéro sinus alpha, c'est v zéro sinus alpha, fois t. Et plus C quatre. ", [formule("w2", 40, 210, cas_(r"\overrightarrow{OM}", r"x=v_0\cos\alpha\;t+C_3", r"y=-\tfrac12g\,t^2+v_0\sin\alpha\;t+C_4"), taille=32)], "Encore deux constantes.")
T.dit("Où est le ballon à t égale zéro ? ", [suit("b", [list(P(0.7)), list(P(0))], 0.6)], "Il part de l'origine O. Donc x égale zéro, et y égale zéro. ", [formule("w3", 40, 330, r"\text{à }t=0:\ x=0,\ y=0\ \Rightarrow\ C_3=C_4=0", taille=30, couleur="violet")], "Je remplace t par zéro : tous les termes avec t disparaissent. Il reste C trois égale zéro, et C quatre égale zéro. ",
      [formule("w4", 40, 405, MC, taille=33, cadre="rouge")], "Ce sont les équations horaires. Et si le ballon partait d'une hauteur h ? C quatre vaudrait h. Voilà à quoi servent les conditions initiales.", apres=1.0)

T.section("La deuxième façon, directe", "Valable parce que l'accélération est constante.")
T.question("Une deuxième façon, plus directe")
T.dit([efface(["w1", "w2", "w3", "w4"], d=0.4)], "Il y a une deuxième façon, beaucoup plus directe. Quand l'accélération est constante, on connaît déjà la forme de la réponse, sur chaque axe. ", [formule("e1", 40, 90, r"x=\tfrac12a_x\,t^2+v_{0x}\,t+x_0", taille=34, cadre="vert"), formule("e2", 40, 165, r"y=\tfrac12a_y\,t^2+v_{0y}\,t+y_0", taille=34, cadre="vert")],
      "x égale un demi de a x t carré, plus la vitesse de départ sur x, fois t, plus la position de départ. Et la même chose pour y.")
T.dit("Il ne reste qu'à aller chercher les coordonnées, une par une. L'accélération : zéro, et moins g. ", [formule("e3", 40, 255, cas_(r"\vec a", "0", "-g"), taille=32)], "La vitesse de départ : v zéro cosinus alpha, et v zéro sinus alpha. ", [formule("e4", 185, 255, cas_(r"\vec v_0", r"v_0\cos\alpha", r"v_0\sin\alpha"), taille=32, couleur="violet")], "La position de départ : zéro, et zéro. ", [formule("e5", 430, 255, cas_(r"\text{départ}", "x_0=0", "y_0=0"), taille=32, couleur="vert")],
      "Et je remplace, directement. ", [formule("e6", 40, 370, r"x=\tfrac12\times0\times t^2+v_0\cos\alpha\;t+0", taille=30), formule("e7", 40, 425, r"y=\tfrac12\times(-g)\times t^2+v_0\sin\alpha\;t+0", taille=30)], "On retrouve exactement les mêmes équations horaires. ", [formule("e8", 40, 490, MC, taille=33, cadre="rouge")], "La première façon montre d'où viennent les formules. La seconde va plus vite. Choisis celle que tu préfères, mais si l'énoncé dit « établir », montre d'où ça vient.", apres=1.0)

T.section("La trajectoire", "On chasse le temps entre x et y.")
T.question("Étape 4 : quelle est l'équation de la trajectoire ?")
T.dit([efface(["e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"], d=0.5), formule("x3", 40, 90, r"x=v_0\cos\alpha\;t\qquad(1)", taille=33), formule("y3", 40, 145, r"y=-\tfrac12g\,t^2+v_0\sin\alpha\;t\qquad(2)", taille=33, couleur="rouge")], "Quatrième étape, la trajectoire : c'est le dessin de la courbe. Une relation entre y et x, sans le temps. Donc on chasse le temps. De la première ligne, je tire t : ",
      [formule("t1", 40, 215, r"(1)\ \Rightarrow\ t=\dfrac{x}{v_0\cos\alpha}", taille=33)], "t égale x, sur v zéro cosinus alpha. Et je le mets dans la deuxième, partout où il y a t. ", [formule("t2", 40, 320, r"y=-\tfrac12g\left(\dfrac{x}{v_0\cos\alpha}\right)^{2}+v_0\sin\alpha\,\dfrac{x}{v_0\cos\alpha}", taille=28)],
      "Le premier terme : j'élève au carré. Le deuxième : v zéro se simplifie, et sinus sur cosinus, c'est la tangente. ", [formule("t3", 40, 450, r"y=-\dfrac{g}{2v_0^2\cos^2\alpha}\,x^2+x\tan\alpha", taille=35, cadre="rouge")], "Voilà l'équation de la trajectoire. Du x carré : c'est une parabole.", apres=1.0)

def rappel(): return [formule("x3", 40, 85, r"x=v_0\cos\alpha\;t\qquad v_y=-g\,t+v_0\sin\alpha", taille=28), formule("y3", 40, 130, r"y=-\tfrac12g\,t^2+v_0\sin\alpha\;t", taille=28)]
T.section("Question 1 : la hauteur", "Au sommet, la vitesse verticale est nulle.")
T.question("Question 1 : quelle est la hauteur maximale H ?")
T.dit([efface(["x3", "y3", "t1", "t2", "t3"], d=0.4)] + rappel(), "Maintenant, on peut répondre aux questions. La première : quelle est la hauteur maximale ? ", [suit("b", echant(P, 0, 1.2), 1.1), vec("vs", S[0], S[1], 104, 0, "v", "violet", ind="x"), ligne("H", [[S[0], S[1]], [S[0], OY]], "vert", 3, tirets=True), lettre("Hn", S[0] + 26, (S[1] + OY) / 2, "H", "vert")], "C'est cette distance, H, du sol au sommet. Au sommet, le ballon ne monte plus, et ne descend pas encore. C'est v y qui est nulle, pas la vitesse : il avance toujours. ",
      [formule("q1", 40, 190, r"v_y=0:\quad -g\,t_S+v_0\sin\alpha=0", taille=31)], "J'en tire la date du sommet : ", [formule("q1b", 40, 240, r"t_S=\dfrac{v_0\sin\alpha}{g}", taille=31)], "v zéro sinus alpha, sur g. ", [formule("q2", 40, 325, r"H=y(t_S)=\dfrac{v_0^2\sin^2\alpha}{2g}", taille=34, cadre="rouge")], "Je mets cette date dans y, et je trouve H : v zéro carré, sinus carré alpha, sur deux g.")
T.dit("Voilà l'expression. Beaucoup d'exercices s'arrêtent là. Et si on te donne des nombres, tu remplaces à la fin. ", [ecrire("q3", 40, 438, "$v_0=20$ m/s,  $\\cos\\alpha=0{,}8$,  $\\sin\\alpha=0{,}6$,  $g=10$ m/s²", couleur="violet", taille=30)], "Avec vingt mètres par seconde, et un sinus de zéro virgule six : ", [formule("q4", 40, 492, r"H=\dfrac{20^2\times0{,}6^2}{2\times10}=\dfrac{144}{20}=7{,}2\ \text{m}", taille=33)], "cent quarante-quatre sur vingt, sept mètres vingt.", apres=0.9)
T.section("Question 2 : la portée", "Au sol, y = 0.")
T.question("Question 2 : à quelle distance retombe-t-il ?")
T.dit([efface(["q1", "q1b", "q2", "q3", "q4", "vs", "H", "Hn"], d=0.4)], "Deuxième question : où retombe-t-il ? ", [suit("b", echant(P, 1.2, 2.4), 1.2), lettre("I", P(2.4)[0] - 22, OY + 36, "I"), ligne("oi", [[OX, OY + 58], [P(2.4)[0], OY + 58]], "vert", 3), ecrire("oit", 925, OY + 62, "OI = ?", couleur="vert", taille=30)], "On cherche la distance O I, qu'on appelle la portée. Au sol, y est nul. ",
      [formule("q1", 40, 200, r"y=0:\quad t\left(-\tfrac12g\,t+v_0\sin\alpha\right)=0", taille=31)], "Je mets t en facteur. Deux solutions : t égale zéro, c'est le départ. L'autre, c'est la chute : ", [formule("q2", 40, 265, r"t_I=\dfrac{2v_0\sin\alpha}{g}", taille=32)], "deux v zéro sinus alpha, sur g. Je la mets dans x : ",
      [formule("q3", 40, 355, r"OI=v_0\cos\alpha\;t_I=\dfrac{v_0^2\sin2\alpha}{g}", taille=33, cadre="rouge")], "et j'obtiens l'expression de la portée. Deux sinus cosinus, c'est le sinus de deux alpha. Avec les nombres : ", [formule("q4", 40, 480, r"OI=\dfrac{2\times400\times0{,}6\times0{,}8}{10}=38{,}4\ \text{m}", taille=32)], "trente-huit mètres quarante.", apres=0.9)
mx = OX + K * 10
T.section("Question 3 : l'obstacle", "Je calcule y à l'endroit du mur, et je compare.")
T.question("Question 3 : passe-t-il au-dessus du mur ?")
T.dit([efface(["x3", "y3", "q1", "q2", "q3", "q4", "oi", "oit"], d=0.4)], "Troisième question : passe-t-il au-dessus du mur ? ", [ligne("mur", [[mx, OY], [mx, OY - 2 * KY]], "orange", 10), ecrire("mt", mx - 62, OY + 8, "d = 10 m", couleur="orange", taille=27), ecrire("mh", mx + 14, OY - 58, "2 m", couleur="orange", taille=27)], "Il est à dix mètres, et il fait deux mètres de haut. Ici, on ne parle pas de temps, mais d'une position x. On prend donc l'équation de la trajectoire : ",
      [formule("q1", 40, 95, r"y=-\dfrac{g}{2v_0^2\cos^2\alpha}\,x^2+x\tan\alpha", taille=32)], "et je remplace x par la distance du mur, d. ", [formule("q2", 40, 205, r"y_{\text{mur}}=-\dfrac{g\,d^2}{2v_0^2\cos^2\alpha}+d\tan\alpha", taille=32, cadre="rouge"), suit("b", [list(P(2.4)), list(P(0.625))], 0.5)], "C'est la hauteur du ballon juste au-dessus du mur. Avec les nombres : ",
      [formule("q3", 40, 335, r"y_{\text{mur}}=-\dfrac{10\times100}{2\times400\times0{,}64}+7{,}5\approx5{,}5\ \text{m}", taille=30)], "cinq mètres cinquante. ", [formule("q4", 40, 430, r"5{,}5\ \text{m}>2\ \text{m}\ :\ \text{il passe}", taille=34, couleur="vert")], "C'est plus que deux : il passe. N'oublie jamais d'écrire la comparaison, c'est elle qui rapporte les points.", apres=1.0)

H = lambda t: (OX + 110 + 13 * 15 * t, 180 + 16 * 5 * t * t)
T.section("Nouveau schéma : tir horizontal", "Même chaîne. Seules les conditions initiales changent.")
T.question("Nouveau schéma : quelles sont les équations horaires ?")
T.dit([efface(garder=["O"], d=0.5), vec("ax", OX - 20, OY, 560, 0, "x", "gris", w=3, fl=False, lx=6, ly=34), vec("ay", OX, OY + 20, 0, -410, "y", "gris", w=3, fl=False, lx=-24, ly=16)], "On change de situation. Une bille quitte une table, à la hauteur h, avec une vitesse horizontale v zéro. ", [ligne("tab", [[OX, 180], [OX + 110, 180], [OX + 110, OY]], "noir", 5), mobile("b", *H(0), "balle", r=13, couleur="bleu"), vec("v0", OX + 125, 165, 100, 0, "v", "violet", ind="0"), vec("h1", OX - 22, 345, 0, -160, "", "vert", w=3, fl=False), vec("h2", OX - 22, 345, 0, 150, "", "vert", w=3, fl=False), lettre("h", OX - 44, 355, "h", "vert")],
      "Quelle est la force ? Toujours le poids, tout seul. Théorème du centre d'inertie : a égale g. ", [vec("g", 1205, 105, 0, 105, "g", "rouge", lx=24, ly=-30), formule("a1", 40, 90, Pv + r"=m\,\vec a\ \Rightarrow\ " + AC, taille=32)], "Donc a x égale zéro, et a y égale moins g. Rien n'a changé.")
T.dit("Une primitive : C un, et moins g t plus C deux. La vitesse de départ est horizontale : v zéro sur x, et zéro sur y. ", [formule("a2", 40, 200, cas_(r"\vec v", r"v_x=C_1=v_0", r"v_y=-g\,t+C_2,\quad C_2=0"), taille=31, couleur="violet")], "Donc C un égale v zéro, et C deux égale zéro. Encore une primitive. Pour simplifier, je place x égale zéro au bord de la table. Au départ, la bille est à la hauteur h. ",
      [formule("a3", 40, 310, cas_(r"\text{départ}", "x=0", "y=h") + r"\ \Rightarrow\ C_3=0,\ C_4=h", taille=31, couleur="vert")], "Donc C trois égale zéro, et cette fois C quatre égale h. ", [formule("a4", 40, 430, cas_(r"\overrightarrow{OM}", r"x=v_0\,t", r"y=-\tfrac12g\,t^2+h"), taille=33, cadre="rouge")], "Voilà les équations horaires du tir horizontal.", apres=0.9)
T.question("Au bout de combien de temps touche-t-elle le sol ? Où ?")
T.dit([efface(["a1", "a2", "a3", "a4"], d=0.4), formule("x3", 40, 90, r"x=v_0\,t\qquad y=-\tfrac12g\,t^2+h", taille=31)], "Au bout de combien de temps touche-t-elle le sol, et à quelle distance ? ", [suit("b", echant(H, 0, 2), 1.6, trace="gris", tirets=True)], "Au sol, y est nul : un demi de g t carré égale h. ", [formule("q1", 40, 160, r"y=0\ \Rightarrow\ t=\sqrt{\dfrac{2h}{g}}", taille=33, cadre="rouge")], "Donc t égale racine de deux h sur g. Et x, c'est v zéro fois ce temps. ", [formule("q2", 40, 280, r"x=v_0\sqrt{\dfrac{2h}{g}}", taille=33, cadre="rouge")],
      "Avec vingt mètres de haut, et quinze mètres par seconde : ", [formule("q3", 40, 405, r"t=\sqrt{\dfrac{2\times20}{10}}=2\ \text{s}", taille=31), formule("q4", 40, 500, r"x=15\times2=30\ \text{m}", taille=31)], "deux secondes, à trente mètres. Et remarque : v zéro n'est pas dans la formule du temps. Lancée plus vite, elle va plus loin, mais elle tombe dans le même temps.", apres=0.9)
T.question("Avec quelle vitesse arrive-t-elle au sol ?")
T.dit([efface(["x3", "q1", "q2", "q3", "q4"], d=0.4)], "Dernière question : avec quelle vitesse arrive-t-elle au sol ? Une vitesse, une hauteur, pas de temps : théorème de l'énergie cinétique. ", [formule("q1", 40, 100, r"\tfrac12mv^2-\tfrac12mv_0^2=mg\,h", taille=34)], "Le poids donne m g h. La masse se simplifie, ", [formule("q2", 40, 180, r"v=\sqrt{v_0^2+2g\,h}", taille=36, cadre="rouge")], "et v égale racine de v zéro carré plus deux g h. ",
      [formule("q3", 40, 285, r"v=\sqrt{15^2+2\times10\times20}=25\ \text{m/s}", taille=31)], "Une ligne, et on trouve vingt-cinq mètres par seconde.", apres=1.0)

T.section("À retenir", "Une chaîne : accélération, vitesse, position, trajectoire.")
T.dit([efface(d=0.5)], "On résume. Le projectile, c'est une chaîne. ", [ecrire("k1", 40, 90, "TCI  →  accélération  →  vitesse  →  position  →  trajectoire", couleur="rouge", taille=36), ecrire("k2", 40, 145, "À chaque primitive, une constante. À $t=0$, je trouve sa valeur.", couleur="violet", taille=33)], "À chaque primitive, une constante. Et les conditions initiales donnent sa valeur. ",
      [table("t", 40, 215, [["La hauteur maximale", "$v_y=0$", "$H=\\frac{v_0^2\\sin^2\\alpha}{2g}$"], ["La portée", "$y=0$", "$OI=\\frac{v_0^2\\sin2\\alpha}{g}$"], ["L'obstacle", "$y$ à cet endroit", "je compare"], ["La vitesse en un point", "énergie cinétique", "$v^2=v_0^2\\pm2gh$"]], entetes=["On me demande", "J'écris", "Je trouve"], taille=31)], "Ensuite, je traduis la question. Le sommet : v y égale zéro. La chute : y égale zéro. L'obstacle : je calcule y, et je compare. D'abord l'expression, ensuite les nombres. À toi de jouer, avec le lancer du poids. À bientôt !")
