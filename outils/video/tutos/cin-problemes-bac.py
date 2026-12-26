# -*- coding: utf-8 -*-
"""Cinématique, étape « problemes-bac ». Valeurs contrôlées par outils/verif_cinematique.py."""
from cours import *

T = TUTO = Lecon("cin-problemes-bac", "Réussir un problème de cinématique", parcours="physique-cinematique")
T.objectif([
    ("Bonjour ! Tu as tous les outils de la cinématique. Aujourd'hui, on les rassemble dans un problème complet.", "Tous les outils, dans un seul problème."),
    ("Au bac, la cinématique termine souvent un exercice de dynamique. Il faut donc reconnaître vite le mouvement.", "Au bac, elle termine un exercice de dynamique."),
    ("Un réflexe en deux temps. De quoi je pars ? Et quel mouvement est-ce ?", "!De quoi je pars ?  Quel mouvement est-ce ?"),
])
T.choix([
    ("Accélération nulle : rectiligne uniforme.", "$\\vec a=\\vec 0$", "rectiligne uniforme"),
    ("Accélération constante sur une droite : uniformément varié.", "$a$ constante, sur une droite", "uniformément varié"),
    ("Accélération constante, et une vitesse de départ dans une autre direction : une parabole.", "$\\vec a$ constante, $\\vec v_0$ d'une autre direction", "parabole"),
    ("Vitesse constante, accélération vers un point fixe : circulaire uniforme.", "$v$ constante, $\\vec a$ vers un point fixe", "circulaire uniforme"),
    ("Accélération proportionnelle à moins x : sinusoïdal.", "$a=-\\omega^2x$", "sinusoïdal"),
], voix="D'abord, reconnaître le mouvement. Tout est dans l'accélération.", entetes=("Ce que je vois", "Le mouvement"))
T.section("Regarde", "Même durée pour le ballon et pour la coureuse.")
T.fait(efface(), duree=0.6)
XO, YO, K = 90, 590, 54
def ba(t): return (XO + K * 8 * t, YO - K * (3.2 + 6 * t - 5 * t * t))
def co(t): return (XO + K * (20 - 4.5 * t), YO)
T.dit("Le problème : un ballon part d'une hauteur de trois mètres vingt. Au même instant, une coureuse, à vingt mètres, se met à courir pour l'attraper à son point de chute.", ecrire("ti", 40, 82, "Le ballon et la coureuse", couleur="rouge", taille=36), sol(50, 1240, YO),
      trait("mur", XO, YO, XO, YO - K * 3.2, couleur="noir"), ecrire("lA", XO - 40, YO - K * 3.2 - 24, "$A$", couleur="noir", taille=32), mobile("b", "balle", *ba(0), r=13), mobile("f", "bonhomme", *co(0), couleur="rouge", h=84),
      ecrire("d", XO + K * 20 - 40, YO + 12, "20 m", couleur="noir", taille=26))
T.fait(suit("b", echant(ba, 0, 1.6), 3.6, trace="bleu"), suit("f", echant(co, 0, 1.6), 3.6), duree=4.0)
T.dit("Elle arrive juste à temps. À quelle vitesse courait-elle ?", ecrire("q", 760, 150, "À quelle vitesse court-elle ?", couleur="violet", taille=36, a=0.3))
T.page("Le ballon", "On connaît l'accélération du ballon : zéro, moins dix. On connaît sa vitesse de départ : huit, six. Donc je prends les primitives.", section="Le ballon", note="Je connais l'accélération : primitives, sur chaque axe.")
T.l("La vitesse : huit sur x. Moins dix t plus six sur y.", "$v_x=8$      $v_y=-10t+6$")
T.l("La position. N'oublie pas la hauteur de départ, trois virgule deux.", "!$x=8t$      $y=-5t^2+6t+3{,}2$")
T.l("Le point le plus haut : v y est nulle, à zéro virgule six seconde. La hauteur est de cinq mètres. Et la vitesse est de huit, pas zéro.", "Sommet :  $v_y=0$ ,  $t=0{,}6$ s ,  $y=5$ m ,  $v=8$ m/s")
T.l("La chute : y est nul. Une équation du second degré. On garde la solution positive : une seconde virgule six. x vaut douze mètres quatre-vingts.", "Chute :  $y=0$ ,  $t=1{,}6$ s ,  $x=12{,}8$ m")
T.l("La vitesse au sol : huit et moins dix. Avec Pythagore : douze virgule huit mètres par seconde environ.", "$v=\\sqrt{8^2+10^2}\\approx12{,}8$ m/s")
T.page("La courbe, puis la coureuse", "On demande maintenant les deux accélérations au départ : tangentielle et normale.", section="Frenet, rencontre", note="Rencontre : même endroit, même date.")
T.l("La vitesse au départ vaut dix. a tau : le produit scalaire de v et a, divisé par v. Moins six. Il ralentit.", "$a_\\tau=\\dfrac{\\vec v\\cdot\\vec a}v=\\dfrac{-60}{10}=-6\\ \\mathrm{m/s^2}$")
T.l("a n, par Pythagore : huit.", "$a_n=\\sqrt{10^2-6^2}=8\\ \\mathrm{m/s^2}$")
T.l("Le rayon de courbure : v carré sur a n. Douze mètres cinquante.", "$\\rho=\\dfrac{v^2}{a_n}=12{,}5$ m")
T.l("Et la coureuse ? Elle doit arriver au même endroit, à la même date. Sept mètres vingt, en une seconde virgule six : quatre mètres et demi par seconde.", "+Coureuse :  $\\dfrac{20-12{,}8}{1{,}6}=4{,}5$ m/s")
T.page("Les erreurs qui coûtent cher", "Cinq erreurs reviennent sans arrêt.", section="Attention", note="Je relis ces cinq points avant de rendre ma copie.")
T.l("Les unités. Kilomètres-heure, tours, centimètres : je convertis avant de calculer.", "1. Les unités : je convertis avant.")
T.l("L'origine des dates : une phase qui commence à t un s'écrit avec t moins t un.", "2. L'origine des dates : $(t-t_1)$.")
T.l("Les formules de l'accélération constante, utilisées partout. Elles sont fausses pour le sinusoïdal.", "3. Pas de $v=at+v_0$ si $a$ change.")
T.l("Le signe : a négatif ne veut pas dire qu'il ralentit. Je regarde a fois v.", "4. Il ralentit si $a\\cdot v<0$.")
T.l("La valeur de la vitesse : Pythagore, jamais une addition.", "5. $v=\\sqrt{v_x^2+v_y^2}$ , jamais $v_x+v_y$.")
T.atoi("À toi. L'accélération d'un mobile est égale à moins seize x. Quelle est la nature de son mouvement ?", "Accélération égale moins oméga carré x : c'est un mouvement rectiligne sinusoïdal. Oméga vaut quatre.", "+Sinusoïdal, avec $\\omega^2=16$ ,  $\\omega=4$ rad/s",
       ecrit="Sur un axe, $a=-16\\,x$. Quelle est la nature du mouvement ?")
T.resume([
    ("Un : je reconnais le mouvement grâce à l'accélération.", "L'accélération me dit le mouvement."),
    ("Deux : je pose l'origine, les axes, et les dates.", "Je pose l'origine, les axes, les dates."),
    ("Trois : je dérive, ou je prends les primitives.", "Je dérive, ou je prends les primitives."),
    ("Quatre : je vérifie les unités et le signe.", "Je vérifie les unités et les signes."),
], "Fais maintenant le problème guidé, puis les problèmes seul, et enfin les évaluations. Bon courage !")
