# -*- coding: utf-8 -*-
"""Cinématique, étape « sinusoidal ». Valeurs contrôlées par outils/verif_cinematique.py."""
from cours import *

T = TUTO = Lecon("cin-sinusoidal", "Le mouvement sinusoïdal", parcours="physique-cinematique")
T.objectif([
    ("Bonjour ! Aujourd'hui, un objet qui fait des allers-retours réguliers sur un segment. Un poids au bout d'un ressort, par exemple.", "Des allers-retours réguliers sur un segment."),
    ("Ce mouvement revient toute l'année : le ressort, le pendule, le circuit électrique, les ondes.", "Pourquoi : ressort, pendule, circuit, ondes."),
    ("Bonne nouvelle : il y a une seule équation, et seulement trois nombres à trouver.", "!$x=X_m\\cos(\\omega t+\\varphi)$"),
])
T.section("Regarde", "Un cercle qui tourne, et son ombre qui oscille.")
T.fait(efface(), duree=0.6)
CX, CY, R, YA = 640, 330, 190, 590
def a_(t): return (CX + R * cos(t), CY - R * sin(t))
def o_(t): return (CX + R * cos(t), YA)
T.dit("Regarde ce point qui tourne régulièrement sur un cercle. Et regarde son ombre, sur l'axe, en bas.", ecrire("ti", 40, 82, "Le cercle et son ombre", couleur="rouge", taille=36), mobile("cer", "balle", CX, CY, "gris", r=R),
      fleche("ax", CX - 330, YA, CX + 330, YA, couleur="noir"), mobile("c", "point", CX, CY, "noir", r=5), mobile("p", "balle", *a_(rad(60)), r=13, ancre=[CX, CY]), mobile("o", "balle", *o_(rad(60)), couleur="rouge", r=13))
def tr(d, n=2): return [suit("p", echant(a_, rad(60), rad(60) + 2 * pi * n, 120), d), suit("o", echant(o_, rad(60), rad(60) + 2 * pi * n, 120), d)]
T.fait(*tr(6.4), duree=6.6)
T.dit("L'ombre fait des allers-retours. Elle va vite au milieu, et elle s'arrête aux deux bouts. C'est exactement le mouvement sinusoïdal.",
      ecrire("l1", CX - R - 40, YA + 16, "$-X_m$", couleur="noir", taille=30, a=0.2), ecrire("l2", CX + R - 14, YA + 16, "$X_m$", couleur="noir", taille=30, a=0.3), ecrire("l3", CX - 8, YA + 16, "$O$", couleur="noir", taille=30, a=0.4),
      ecrire("m1", 900, 200, "au milieu : rapide", couleur="vert", taille=34, a=0.5), ecrire("m2", 900, 250, "aux bouts : arrêt", couleur="vert", taille=34, a=0.7))
T.page("Les trois nombres", "Trois nombres décrivent ce mouvement.", fig="sin-axe", w=520, hmax=260, fx=730, section="Les nombres", note="Xm : jusqu'où. Oméga : à quel rythme. Phi : le départ.")
T.l("X m, l'amplitude : jusqu'où il va, de chaque côté. Attention, le segment mesure deux X m.", "$X_m$ : jusqu'où.  Segment $=2X_m$")
T.l("Oméga, la pulsation : le rythme. Deux pi sur T, où T est la durée d'un aller-retour.", "$\\omega=\\dfrac{2\\pi}T$ : le rythme")
T.l("Et phi, la phase : où il est au départ, et dans quel sens il va.", "$\\varphi$ : le départ, position et sens")
T.l("On dérive pour avoir la vitesse. On dérive encore pour l'accélération.", "$v=-X_m\\,\\omega\\,\\sin(\\omega t+\\varphi)$", "$a=-X_m\\,\\omega^2\\cos(\\omega t+\\varphi)$")
T.l("Regarde : on retrouve x. L'accélération est égale à moins oméga carré x. Elle ramène toujours l'objet vers le centre. C'est la signature de ce mouvement.", "!$a=-\\omega^2x$")
T.page("Trouver la phase sans se tromper", "Le point difficile, c'est phi. Exemple : un segment de dix centimètres, une période d'une demi-seconde. Au départ, il est en deux virgule cinq, et il va vers les x négatifs.", fig="sin-cercle", w=460, hmax=420, fx=780, section="La phase", note="Le cosinus donne deux angles. Le sens du départ choisit.")
T.l("X m vaut cinq. Oméga vaut quatre pi.", "$X_m=5$ cm      $\\omega=\\dfrac{2\\pi}{0{,}5}=4\\pi$ rad/s")
T.l("À t égale zéro, cinq cosinus phi égale deux virgule cinq. Cosinus phi égale un demi. Deux angles possibles : pi sur trois, ou moins pi sur trois.", "$\\cos\\varphi=\\dfrac{2{,}5}5=\\dfrac12$   →   $\\varphi=\\pm\\dfrac\\pi3$")
T.l("C'est le sens du départ qui choisit. Il va vers les x négatifs : la vitesse est négative. Donc sinus phi est positif. Phi égale plus pi sur trois.", "$v_0<0$  donc  $\\sin\\varphi>0$ :  $\\varphi=\\dfrac\\pi3$", "!$x=5\\cos\\left(4\\pi t+\\dfrac\\pi3\\right)$")
T.l("Retiens : s'il part vers la gauche, phi est positif. Vers la droite, phi est négatif. La calculatrice, elle, donne toujours le positif.", "*La calculatrice ne donne que $+\\dfrac\\pi3$.")
T.page("Lire une courbe", "On te donne souvent la courbe. Il faut y lire les trois nombres.", fig="sin-courbe", w=540, hmax=360, fx=710, section="La courbe", note="Une période : d'un sommet au sommet suivant.")
T.l("La hauteur du sommet : X m, deux centimètres.", "sommet :  $X_m=2$ cm")
T.l("D'un sommet au suivant : la période, zéro virgule huit seconde. Oméga vaut deux virgule cinq pi.", "$T=0{,}8$ s ,   $\\omega=2{,}5\\pi$ rad/s")
T.l("À zéro, x vaut un : cosinus phi égale un demi. Et la courbe monte : la vitesse est positive, donc phi est négatif.", "$x_0=1$ et ça monte :  $\\varphi=-\\dfrac\\pi3$")
T.l("Le piège : mesurer la période entre deux passages par zéro qui se suivent. C'est seulement une demi-période.", "*Deux zéros qui se suivent : $\\dfrac T2$ !")
T.page("Vitesse, avec ou sans la date", "Dernière question : la vitesse. Reprenons le premier mouvement.", section="La vitesse", note="Je mets l'amplitude en mètres avant de calculer.")
T.l("La plus grande vitesse, au centre : X m oméga. Avec X m en mètres. Zéro virgule soixante-trois mètre par seconde.", "au centre :  $v_{max}=X_m\\,\\omega=0{,}05\\times4\\pi\\approx0{,}63$ m/s")
T.l("La plus grande accélération, aux deux bouts : X m oméga carré.", "aux bouts :  $a_{max}=X_m\\,\\omega^2\\approx7{,}9\\ \\mathrm{m/s^2}$")
T.l("Et la vitesse en un point, sans connaître la date ? Cette relation. Elle vient de cosinus carré plus sinus carré égale un.", "!$v^2=\\omega^2\\,(X_m^2-x^2)$")
T.l("En x égale trois centimètres : cinquante centimètres par seconde.", "en $x=3$ cm :  $|v|=4\\pi\\sqrt{25-9}\\approx50$ cm/s")
T.l("Le piège : utiliser les formules de l'accélération constante. Ici, elle change tout le temps.", "*Interdit : $v=at+v_0$. Ici $a$ change.")
T.atoi("À toi. Au départ, il passe par le centre, dans le sens positif. Que vaut phi ?", "x est nul : cosinus phi égale zéro, donc plus ou moins pi sur deux. La vitesse est positive, donc phi est négatif : moins pi sur deux.", "+$\\cos\\varphi=0$ et $v_0>0$ :  $\\varphi=-\\dfrac\\pi2$",
       ecrit="À $t=0$, il passe par $O$ dans le sens positif. Que vaut $\\varphi$ ?", s=8)
T.resume([
    ("Un : une équation, trois nombres.", "$x=X_m\\cos(\\omega t+\\varphi)$ : trois nombres."),
    ("Deux : phi, le cosinus donne deux angles, le sens du départ choisit.", "$\\varphi$ : signe contraire de $v_0$."),
    ("Trois : vitesse maximale au centre, accélération maximale aux bouts.", "$v$ max au centre, $a$ max aux bouts."),
    ("Quatre : a égale moins oméga carré x.", "$a=-\\omega^2x$ : la signature."),
    ("Cinq : sans la date, v carré égale oméga carré, fois X m carré moins x carré.", "Sans la date : $v^2=\\omega^2(X_m^2-x^2)$."),
], "Passe aux fiches, puis à l'exercice guidé. À bientôt !")
