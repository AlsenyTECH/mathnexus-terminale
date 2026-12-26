# -*- coding: utf-8 -*-
"""Cinématique, étape « vecteurs ». Valeurs contrôlées par outils/verif_cinematique.py."""
from cours import *

T = TUTO = Lecon("cin-vecteurs", "Le mouvement dans le plan", parcours="physique-cinematique")
T.objectif([
    ("Bonjour ! Cette fois, l'objet ne va plus en ligne droite : un ballon, un drone. Il faut deux coordonnées, x et y.", "Une trajectoire courbe : il faut $x$ et $y$."),
    ("C'est la base du projectile, un grand classique du bac.", "Pourquoi : c'est la base du projectile."),
    ("Rien de nouveau : on applique les outils une fois sur x, une fois sur y. Ensuite, on rassemble.", "+Une fois sur $x$, une fois sur $y$, puis je rassemble."),
])
T.section("Regarde", "La vitesse est toujours tangente à la trajectoire.")
T.fait(efface(), duree=0.6)
OX, OY, KU = 160, 600, 105
def P(t): return (OX + KU * 3 * t * .8, OY - KU * (-t * t + 4 * t))
T.dit("Voici un mobile. x égale trois t. y égale moins t carré plus quatre t. Suis-le des yeux.", ecrire("ti", 40, 82, "$x=3t$ \u2003 $y=-t^2+4t$", couleur="rouge", taille=36), fleche("ax", OX, OY, 1220, OY, couleur="noir"), fleche("ay", OX, OY, OX, 120, couleur="noir"),
      ecrire("lx", 1200, OY + 6, "$x$", couleur="noir", taille=30), ecrire("ly", OX - 34, 150, "$y$", couleur="noir", taille=30), mobile("m", "balle", *P(0), r=12))
T.fait(suit("m", echant(P, 0, 3.7), 4.2, trace="bleu"), duree=4.5)
def fv(id, t, a): x, y = P(t); return fleche(id, x, y, x + 3 * .8 * 48, y - (-2 * t + 4) * 48, couleur="violet", epaisseur=5, a=a)
T.dit("La vitesse est tangente à la trajectoire. Au départ, elle monte. En haut, elle est horizontale. Ensuite, elle descend.", fv("v0", 0.35, 0.1), fv("v2", 2, 0.45), fv("v3", 3.1, 0.75))
T.page("De la position à l'accélération", "Une chaîne, la même que sur une droite, mais écrite deux fois.", fig="plan-vecteurs", w=480, hmax=360, fx=760, section="Dériver", note="Je dérive chaque coordonnée, puis Pythagore.")
T.l("Je dérive x : trois. Je dérive y : moins deux t plus quatre.", "$v_x=3$      $v_y=-2t+4$")
T.l("Je dérive encore : zéro, et moins deux. L'accélération est constante, vers le bas.", "$a_x=0$      $a_y=-2$")
T.l("La valeur de la vitesse ? Les deux morceaux sont perpendiculaires : Pythagore.", "!$v=\\sqrt{v_x^2+v_y^2}$")
T.l("Au départ : trois et quatre, donc cinq mètres par seconde. Pas sept ! On n'additionne pas.", "$t=0$ :  $v=\\sqrt{9+16}=5$ m/s", "*Pas $3+4=7$ !")
T.l("Au point le plus haut, v y est nulle. t vaut deux secondes. La vitesse est horizontale : trois mètres par seconde.", "Sommet : $v_y=0$ ,  $t=2$ s ,  $v=3$ m/s")
T.page("La trajectoire", "La trajectoire, c'est la relation entre x et y, sans le temps.", fig="plan-vecteurs", w=440, hmax=320, fx=800, section="La trajectoire", note="Équation horaire : il y a t. Trajectoire : il n'y a plus que x et y.")
T.l("Je tire t de l'équation la plus simple. Et je le remplace dans l'autre.", "$t=\\dfrac x3$", "!$y=-\\dfrac{x^2}9+\\dfrac{4x}3$")
T.l("Un terme en x carré : c'est une parabole.", "un $x^2$ → une parabole")
T.l("Et s'il y a un cosinus et un sinus ? On ne cherche pas t. On élève au carré et on ajoute.", "$x=4\\cos2t$      $y=4\\sin2t$", "$x^2+y^2=16$ → un cercle de rayon 4 m")
T.page("Remonter", "Dans l'autre sens, on connaît l'accélération, et on cherche la position. Ce sont les primitives, axe par axe.", section="Remonter", note="Chaque axe a sa vitesse de départ.")
T.l("Exemple : l'accélération est zéro, moins dix. La vitesse au départ : six, huit. On part de la hauteur quatre.", "$\\vec a\\,(0\\,;-10)$      $\\vec v_0\\,(6\\,;8)$      départ $(0\\,;4)$")
T.l("La vitesse : six, et moins dix t plus huit.", "$v_x=6$      $v_y=-10t+8$")
T.l("La position : six t. Et moins cinq t carré, plus huit t, plus quatre.", "!$x=6t$      $y=-5t^2+8t+4$")
T.l("Il retombe à la hauteur zéro après deux secondes, à douze mètres.", "$y=0$ :  $t=2$ s ,  $x=12$ m")
T.l("Le piège : mettre la vitesse entière, dix, sur les deux axes. Chaque axe a sa part.", "*Piège : mettre $v_0$ entière sur chaque axe.")
T.page("Accéléré ou retardé ?", "Dernière question : le mouvement est-il accéléré ou retardé ? Dans le plan, on regarde le produit scalaire de la vitesse et de l'accélération.", section="Accéléré ?", note="Il faut les deux vecteurs, pas seulement le signe de l'accélération.")
T.l("Positif : l'accélération pousse dans le sens du mouvement, il est accéléré. Négatif : elle le retient, il est retardé.", "!$\\vec v\\cdot\\vec a=v_xa_x+v_ya_y$", "$>0$ : accéléré      $<0$ : retardé")
T.l("Notre exemple : trois fois zéro, plus moins deux fois moins deux t plus quatre. Cela fait quatre t moins huit.", "$\\vec v\\cdot\\vec a=-2(-2t+4)=4t-8$")
T.l("Avant deux secondes, retardé. Après, accéléré. À deux secondes, la vitesse est la plus petite.", "avant 2 s : retardé      après 2 s : accéléré")
T.atoi("À toi. x égale deux t, et y égale t carré moins quatre t plus trois. À quelle date la vitesse est-elle horizontale ?", "v y égale deux t moins quatre. Elle est nulle à deux secondes.", "+$v_y=2t-4=0$ ,  $t=2$ s", ecrit="$x=2t$ et $y=t^2-4t+3$. À quelle date la vitesse est-elle horizontale ?")
T.resume([
    ("Un : je dérive x et y, chacun de son côté.", "Je dérive $x$ et $y$, chacun de son côté."),
    ("Deux : la valeur, c'est Pythagore.", "La valeur : $\\sqrt{v_x^2+v_y^2}$."),
    ("Trois : pour la trajectoire, j'élimine t.", "Trajectoire : j'élimine $t$."),
    ("Quatre : au point le plus haut, v y est nulle.", "Point le plus haut : $v_y=0$."),
    ("Cinq : accéléré ou retardé, le signe du produit scalaire.", "Accéléré ou retardé : le signe de $\\vec v\\cdot\\vec a$."),
], "Passe aux fiches, puis au mouvement guidé. À bientôt !")
