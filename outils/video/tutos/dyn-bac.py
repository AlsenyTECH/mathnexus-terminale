# -*- coding: utf-8 -*-
"""Dynamique, problèmes type bac, en UNE vidéo : un problème complet découpé (pente, frottement, choc mou, saut).
Valeurs : outils/verif_dynamique_suite.py (h = 3,2 m ; BC = 2 m ; f = 1,4 N ; m = 0,2 kg deux fois ; table 0,8 m)."""
from prof import *

T = TUTO = Cours("dyn-bac", "Mener un problème de bac")
A, B, C_, S = (650, 150), (850, 290), (1060, 290), 470
vol = lambda t: (C_[0] + 36 + 330 * t, 276 + (S - 14 - 276) * (t / .4) ** 2)
def cotes(): return [ligne("bs", [[668, 290], [850, 290]], "gris", 2, 0.4, tirets=True), vec("h1", 676, 224, 0, -58, "", "vert", w=3), vec("h2", 676, 224, 0, 64, "", "vert", w=3), lettre("hn", 698, 236, "h", "vert"),
    vec("H1", 1088, 380, 0, -88, "", "vert", w=3), vec("H2", 1088, 380, 0, 88, "", "vert", w=3), lettre("Hn", 1110, 372, "H", "vert"), ligne("xl", [[1060, 545], [1196, 545]], "vert", 3), ecrire("xq", 1096, 550, "x = ?", couleur="vert", taille=30)]
def scene(): return [ligne("p", [[A[0] - 20, A[1]], list(A), list(B), list(C_), [C_[0], S], [1260, S]], "noir", 5, 0.8), ligne("ru", [[B[0], 297], [C_[0], 297]], "orange", 5, 0.4, tirets=True), mobile("a", A[0] + 4, A[1] - 14, "balle", r=14, couleur="bleu"), mobile("b", C_[0] - 14, 276, "balle", r=14, couleur="orange")] + [lettre(n, x, y, n, d=0.3) for n, x, y in (("A", 640, 110), ("B", 850, 340), ("C", 1036, 340), ("I", 1200, 505))]

T.section("L'énoncé", "Je lis tout, je refais le schéma, et je coupe.")
T.question("À quelle distance de la table tombent-ils ?")
T.montre(0.6, *scene(), *cotes())
T.dit("Bonjour ! Un problème de bac fait peur parce qu'il est long. Mais regarde bien : ce sont des petits exercices que tu connais, mis bout à bout. Un solide de deux cents grammes descend une pente lisse, ", [suit("a", [[A[0] + 4, A[1] - 14], [B[0], 276]], 0.9)], "glisse sur un plat qui frotte, ", [suit("a", [[B[0], 276], [C_[0] - 42, 276]], 0.7)], "heurte en C un solide identique, reste collé à lui, ",
      [suit("a", [[vol(t)[0] - 28, vol(t)[1]] for t in [i / 100 for i in range(41)]], 0.9), suit("b", [list(vol(i / 100)) for i in range(41)], 0.9)], "et les deux tombent de la table. Où ?")
T.dit("Première règle : ne calcule rien. Coupe. À chaque fois que les forces changent, ou qu'il y a un choc, tu changes de morceau. ", [table("t", 40, 95, [["A → B", "", ""], ["B → C", "", ""], ["choc en C", "", ""], ["C → I", "", ""]], entetes=["Morceau", "Je connais", "Mon outil"], taille=28)], "Ici, quatre morceaux. La pente, le plat, le choc, la chute.")
T.dit("Deuxième règle : un outil par morceau. Sur la pente, une hauteur, une vitesse, pas de temps : ", [cellule("t", 1, 1, "h = 3,2 m"), cellule("t", 1, 2, "énergie cinétique", couleur="rouge")], "énergie cinétique. Sur le plat, une distance, un frottement : ", [cellule("t", 2, 1, "2 m, f = 1,4 N"), cellule("t", 2, 2, "énergie cinétique", couleur="rouge")], "encore l'énergie cinétique. Au choc : ", [cellule("t", 3, 1, "collés"), cellule("t", 3, 2, "quantité de mouvement", couleur="rouge")], "quantité de mouvement, toujours. Et la chute : ",
      [cellule("t", 4, 1, "H = 0,8 m"), cellule("t", 4, 2, "TCI : projectile", couleur="rouge")], "un projectile. Ton plan est fait, et tu n'as pas encore touché la calculatrice.", apres=1.0)

T.section("Morceaux 1 et 2", "La vitesse de fin d'un morceau est la vitesse de départ du suivant.")
T.question("Morceaux 1 et 2 : les vitesses en B, puis en C ?")
T.dit([efface(["t"], d=0.4), suit("a", [[A[0] + 4, A[1] - 14], [A[0] + 4, A[1] - 14]], 0.1), suit("b", [[C_[0] - 14, 276], [C_[0] - 14, 276]], 0.1)], "On déroule. De A à B : ", [formule("a1", 40, 95, r"\tfrac12mv_B^2-0=mgh+0", taille=33), suit("a", [[A[0] + 4, A[1] - 14], [B[0], 276]], 0.9)], "le poids travaille, m g h. La réaction, non : elle est perpendiculaire. ", [formule("a2", 40, 150, r"v_B=\sqrt{2gh}=\sqrt{2\times10\times3{,}2}=8\ \text{m/s}", taille=29, couleur="rouge")], "v B égale racine de deux g h. Avec les nombres, huit mètres par seconde.")
T.dit("On passe le relais : ces huit mètres par seconde sont le départ du morceau suivant. De B à C : ", [formule("b1", 40, 225, r"\tfrac12mv_C^2-\tfrac12mv_B^2=0+0-f\,BC", taille=31), suit("a", [[B[0], 276], [C_[0] - 42, 276]], 0.8)], "sur le plat, le poids et la réaction ne travaillent pas. Seul le frottement prend de l'énergie. ", [formule("b2", 40, 278, r"v_C=\sqrt{v_B^2-\tfrac{2f\,BC}{m}}=\sqrt{64-28}=6\ \text{m/s}", taille=29, couleur="rouge")], "J'isole v C, et il reste six mètres par seconde, juste avant le choc.")
T.section("Morceau 3 : le choc", "Jamais d'énergie cinétique par-dessus un choc.")
T.question("Morceau 3 : quelle vitesse juste après le choc ?")
T.dit("Le choc. C'est ici que les points se perdent. On n'écrit jamais l'énergie cinétique par-dessus. Système, les deux solides, pseudo-isolé : ", [formule("c1", 40, 355, r"m\,\vec v_C+\vec 0=2m\,\vec V", taille=33)], "m v C, égale deux m, fois V. Je projette sur l'horizontale : ", [formule("c2", 40, 410, r"V=\dfrac{v_C}{2}=3\ \text{m/s}", taille=33, couleur="rouge")], "trois mètres par seconde. La masse a doublé, la vitesse est divisée par deux.")
T.section("Morceau 4 : la chute", "Nouveau TCI : une seule force, le poids.")
T.question("Morceau 4 : où touchent-ils le sol ?")
T.dit("Dernier morceau. Ils quittent la table. ", [efface(["a1", "a2", "b1", "b2", "c1", "c2"], d=0.4), formule("d1", 40, 95, r"\textcolor{#bd1f2b}{\vec P}=2m\,\vec a\ \Rightarrow\ \vec a=\vec g", taille=34)], "Une seule force, le poids. Donc a égale g. Sur O x, rien : ", [formule("d2", 40, 160, r"x=V\,t", taille=33)], "x égale V fois t. Sur O y, vers le bas : ", [formule("d3", 40, 215, r"y=\tfrac12g\,t^2", taille=33)], "y égale un demi de g t carré. Le sol est à la hauteur H sous la table : ",
      [formule("d4", 40, 280, r"y=H\ \Rightarrow\ t=\sqrt{\dfrac{2H}{g}}=\sqrt{\dfrac{1{,}6}{10}}=0{,}4\ \text{s}", taille=32), suit("a", [[vol(t)[0] - 28, vol(t)[1]] for t in [i / 100 for i in range(41)]], 1.0), suit("b", [list(vol(i / 100)) for i in range(41)], 1.0)], "donc t égale racine de deux H sur g, zéro virgule quatre seconde. Et x égale ", [formule("d5", 40, 385, r"x=V\sqrt{\dfrac{2H}{g}}=3\times0{,}4=1{,}2\ \text{m}", taille=33, cadre="rouge")], "V fois ce temps : un mètre vingt du pied de la table.", apres=1.0)

T.section("À retenir", "Couper, choisir, passer le relais, contrôler.")
T.dit([efface(d=0.5)], "Voilà la méthode, pour tous les problèmes. ", [ecrire("k1", 40, 100, "1. Je lis tout, et je refais le schéma en grand", taille=36)], "Je lis tout, et je refais le schéma. ", [ecrire("k2", 40, 160, "2. Je coupe quand les forces changent", taille=36)], "Je coupe quand les forces changent. ", [ecrire("k3", 40, 220, "3. Un outil par morceau", taille=36)], "Je choisis un outil par morceau. ", [ecrire("k4", 40, 280, "4. La vitesse passe le relais", taille=36)], "Et la vitesse passe le relais. ",
      [ecrire("k5", 40, 380, "Bloqué ? « On admet que… », et j'avance.", couleur="rouge", taille=38)], "Et si une question te bloque, mais que l'énoncé donne le résultat, écris « on admet que », et avance. Les points de la suite t'attendent. À bientôt !")
