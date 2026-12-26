# -*- coding: utf-8 -*-
"""Dynamique, étape « projectile ». Valeurs contrôlées par outils/verif_dynamique_suite.py."""
from cours import *

T = TUTO = Lecon("dyn-projectile", "Le projectile")
T.objectif([
    ("Bonjour ! Aujourd'hui, le projectile : un ballon, un boulet, tout objet lancé en l'air. On veut savoir où il passe, à quelle hauteur il monte, et où il tombe.", "Où passe-t-il ? Quelle hauteur ? Où tombe-t-il ?"),
    ("C'est un grand classique du bac. Et la même démarche servira pour les particules dans un champ électrique.", "Pourquoi : un grand classique du bac."),
    ("Une seule force : le poids. Et ensuite, une chaîne, toujours la même : l'accélération, la vitesse, la position, la trajectoire.", "!$\\vec a$  →  $\\vec v$  →  position  →  trajectoire"),
])
# Animation : le tir et ses deux ombres (22 px = 1 m ; v0 = 20 m/s, cos = 0,8)
X0, Y0, K = 150, 560, 24
def tir(t): return (X0 + K * 16 * t, Y0 - K * (12 * t - 5 * t * t))
T.section("Regarde", "Deux mouvements en un.")
T.fait(efface(), duree=0.6)
T.dit("Regarde ce ballon, et ses deux ombres. Celle du sol, et celle du mur.", ecrire("ti", 40, 82, "Un mouvement, deux ombres", couleur="rouge", taille=36), sol(80, 1220, Y0 + 14),
      trait("mur", 90, 330, 90, Y0 + 14, couleur="noir"), mobile("b", "balle", *tir(0), r=13), mobile("h", "point", X0, Y0 + 40, "vert", r=7), mobile("v", "point", 90, Y0, "rouge", r=7))
def vol(d): return [suit("b", echant(tir, 0, 2.4), d, trace="bleu"), suit("h", echant(lambda t: (tir(t)[0], Y0 + 40), 0, 2.4), d), suit("v", echant(lambda t: (90, tir(t)[1]), 0, 2.4), d)]
T.fait(*vol(4.2), duree=4.5)
T.dit("L'ombre du sol avance toujours à la même vitesse. L'ombre du mur monte, ralentit, puis redescend, comme une balle lancée vers le haut.",
      ecrire("e1", 700, 150, "au sol : vitesse constante", couleur="vert", taille=32, a=0.1), ecrire("e2", 700, 200, "au mur : monte et redescend", couleur="rouge", taille=32, a=0.5))
T.dit("Pourquoi ? Le poids est vertical. Il ne peut rien changer à l'horizontale.", ecrire("e3", 700, 260, "Le poids est vertical : il n'agit", couleur="violet", taille=32, a=0.3), ecrire("e4", 700, 300, "que sur la verticale.", couleur="violet", taille=32, a=0.7))
T.page("La chaîne", "Écrivons-le. L'axe des x, horizontal. L'axe des y, vertical, vers le haut. L'angle de tir est alpha.", fig="proj-oblique", w=540, fx=715, section="La chaîne", note="À chaque étape, une primitive. Les constantes viennent du départ.")
T.l("Étape un, l'accélération. Le T C I : m g égale m a. Donc a égale g. Zéro sur x, et moins g sur y.", "$\\vec a=\\vec g$ :   $a_x=0$     $a_y=-g$")
T.l("Étape deux, la vitesse. Je prends les primitives, avec la vitesse de départ. v zéro cosinus alpha sur x. Moins g t, plus v zéro sinus alpha, sur y.", "$v_x=v_0\\cos\\alpha$", "$v_y=-gt+v_0\\sin\\alpha$")
T.l("Étape trois, la position. Encore une primitive.", "$x=v_0\\cos\\alpha\\;t$", "$y=-\\frac12gt^2+v_0\\sin\\alpha\\;t$")
T.l("Étape quatre, la trajectoire. Je tire le temps de la première équation, et je le remplace dans la seconde. C'est une parabole.", "On chasse $t$ :  $t=\\dfrac{x}{v_0\\cos\\alpha}$", "!$y=-\\dfrac{g}{2v_0^2\\cos^2\\alpha}x^2+x\\tan\\alpha$")
T.l("Si on part d'une hauteur h, on ajoute plus h.", "+Départ à la hauteur $h$ : on ajoute $+h$.")
T.page("Lire la question", "Un ballon part à vingt mètres par seconde, avec cosinus alpha égale zéro virgule huit, et sinus alpha zéro virgule six.", fig="proj-oblique", w=480, fx=770, section="Un exemple", note="Chaque question se traduit par une petite équation.")
T.l("On a donc x égale seize t. Et y égale moins cinq t carré, plus douze t.", "$x=16t$        $y=-5t^2+12t$")
T.l("Quelle est la hauteur maximale ? Au sommet, v y est nulle. t vaut une seconde virgule deux, et la flèche vaut sept mètres vingt.", "Sommet : $v_y=0$ ,  $t=1{,}2$ s ,  $H=7{,}2$ m")
T.l("Attention : au sommet, la vitesse n'est pas nulle. Il reste la vitesse horizontale, seize mètres par seconde.", "*Au sommet, il reste $v_x=16$ m/s !")
T.l("Où tombe-t-il ? y est nul. t vaut deux secondes virgule quatre. La portée : trente-huit mètres quarante.", "Chute : $y=0$ ,  $t=2{,}4$ s ,  $x=38{,}4$ m")
T.l("Passe-t-il au-dessus d'un mur de deux mètres, à dix mètres ? Je calcule y pour x égale dix. Cinq mètres cinquante. C'est plus que deux : il passe.", "Mur à 10 m : $y(10)\\approx5{,}5$ m $>2$ m → il passe")
T.l("Et la vitesse au sol ? Le plus rapide, c'est le T E C.", "+Vitesse au sol : TEC.")
# Rencontre
T.page("Le tir et la cible qui tombe", "Un dernier cas surprenant. On vise une cible, et elle tombe à l'instant du tir. Est-ce qu'on la rate ?", section="La rencontre", note="Rencontre : même position, à la même date.")
xx, yy, kk = 700, 560, 26
def p1(t): return (xx + kk * 16 * t, yy - kk * (12 * t - 5 * t * t))
def p2(t): return (xx + kk * 20, yy - kk * (15 - 5 * t * t))
T.dit("Regarde.", sol(660, 1240, yy + 12), trait("vis", xx, yy, *p2(0), couleur="gris", epaisseur=2), mobile("c", "balle", *p2(0), couleur="orange", r=15), mobile("q", "balle", *p1(0), r=10))
T.fait(suit("q", echant(p1, 0, 1.25), 3.2, trace="bleu"), suit("c", echant(p2, 0, 1.25), 3.2, trace="orange", tirets=True), duree=3.8)
T.l("Touchée ! Parce que le projectile et la cible tombent tous les deux de la même hauteur : un demi de g t carré.", "Les deux « tombent » de $\\frac12gt^2$.")
T.l("Pour une rencontre, j'écris les équations des deux mobiles, dans le même repère. Même x, même y, à la même date.", "!$x_1=x_2$ et $y_1=y_2$, à la même date")
T.l("Deux trajectoires qui se croisent, cela ne suffit pas.", "*Se croiser ne suffit pas : il faut la date.")
T.atoi("À toi. De la même hauteur, on lâche une bille, et on en lance une autre à l'horizontale. Laquelle touche le sol en premier ?", "Les deux en même temps. Sur la verticale, elles ont le même mouvement.", "+Les deux en même temps !",
       ecrit="On lâche une bille ; on en lance une autre à l'horizontale, de la même hauteur. Laquelle arrive en premier ?")
T.resume([
    ("Un : une seule force, le poids. L'accélération est g, tout le temps.", "Une seule force : $\\vec a=\\vec g$, tout le temps."),
    ("Deux : la chaîne. Accélération, vitesse, position, trajectoire.", "$\\vec a$ → $\\vec v$ → position → trajectoire."),
    ("Trois : sommet, v y nulle. Chute, y égale la hauteur du sol.", "Sommet : $v_y=0$. Chute : $y$ = hauteur du sol."),
    ("Quatre : obstacle, je calcule y et je compare.", "Obstacle : je calcule $y$, je compare."),
    ("Cinq : rencontre, même position à la même date.", "Rencontre : même position, même date."),
], "Passe aux fiches, puis au lancer du poids. À bientôt !")
