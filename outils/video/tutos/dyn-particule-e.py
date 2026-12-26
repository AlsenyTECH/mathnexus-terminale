# -*- coding: utf-8 -*-
"""Dynamique, étape « particule-e ». Valeurs contrôlées par outils/verif_dynamique_suite.py."""
from cours import *

T = TUTO = Lecon("dyn-particule-e", "Une particule dans un champ électrique")
T.objectif([
    ("Bonjour ! Aujourd'hui, on lance des électrons. On les accélère, on les dévie, et ils frappent un écran.", "Accélérer, dévier, arriver sur un écran."),
    ("C'est ainsi que marchait l'écran des anciennes télévisions. Et c'est un exercice classique du bac.", "Pourquoi : c'est le principe de l'oscilloscope."),
    ("Bonne nouvelle : tu connais déjà tout. Accélérer, c'est un mouvement en ligne droite : T E C. Dévier, c'est un projectile : T C I, et la chaîne.", "+Accélérer : TEC.   Dévier : TCI, comme un projectile."),
])
# animation : plaques, faisceau
T.section("Regarde", "Entre les plaques : une courbe. Après : une droite.")
T.fait(efface(), duree=0.6)
XE, YE = 330, 370
def el(u):
    x = u * 800
    if x < 0: return (XE + x, YE)
    y = .0007 * min(x, 260) ** 2 + (x > 260) * 2 * .0007 * 260 * (x - 260)
    return (XE + x, YE - y)
T.dit("Regarde un électron. Il entre au milieu de deux plaques. Celle du haut est positive, celle du bas est négative.", ecrire("ti", 40, 82, "Le trajet d'un électron", couleur="rouge", taille=36),
      rect("pp", XE, 210, 260, 14, couleur="rouge", a=0.4), ecrire("sp", XE - 40, 190, "+", couleur="rouge", taille=44, a=0.55), rect("pm", XE, 516, 260, 14, couleur="bleu", a=0.7), ecrire("sm", XE - 40, 490, "−", couleur="bleu", taille=44, a=0.8),
      trait("ecr", 1110, 100, 1110, 620, couleur="noir", epaisseur=7), mobile("e", "balle", XE - 230, YE, r=10))
T.fait(suit("e", echant(el, -.29, .97, 90), 4.0, trace="vert"), duree=4.4)
T.dit("Entre les plaques, il est attiré par le haut : sa trajectoire se courbe. Après les plaques, plus rien ne l'attire : il file tout droit jusqu'à l'écran.",
      ecrire("c1", 390, 400, "parabole", couleur="vert", taille=34, a=0.3), ecrire("c2", 830, 330, "ligne droite", couleur="vert", taille=34, a=0.75))
T.page("La seule nouveauté : la force électrique", "Une seule chose est nouvelle : la force.", section="La force", note="La particule est attirée par la plaque de signe contraire.")
T.l("Entre deux plaques distantes de d, sous la tension U, le champ électrique vaut U sur d. Il va de la plaque plus vers la plaque moins.", "$E=\\dfrac Ud$ ,   de la plaque + vers la plaque −")
T.l("La force est q fois E. Si q est négative, comme pour l'électron, la force est opposée au champ.", "!$\\vec F=q\\,\\vec E$", "$q<0$ : $\\vec F$ est opposée à $\\vec E$")
T.l("En pratique : la particule est attirée par la plaque de signe contraire.", "+Attirée par la plaque de signe contraire.")
T.l("Et le poids ? Pour un électron, il est presque cent mille milliards de fois plus petit que la force électrique. On le néglige, et on l'écrit sur la copie.", "~Le poids est négligeable devant $F$ : à écrire !")
T.page("1. Accélérer", "Première partie : le canon à électrons. L'électron part sans vitesse, et on veut sa vitesse à la sortie. Une vitesse, sans durée : T E C.", fig="part-accel", w=500, fx=750, hmax=360, section="Accélérer", note="Une vitesse, sans durée : TEC.")
T.l("La variation d'énergie cinétique est égale au travail de la force électrique. Ce travail vaut la charge fois la tension.", "TEC :  $\\frac12mv_0^2-0=W(\\vec F)=|q|\\,U_0$")
T.l("D'où la vitesse : racine de deux q U zéro sur m.", "!$v_0=\\sqrt{\\dfrac{2|q|U_0}{m}}$")
T.l("Avec mille volts, un électron atteint dix-neuf mille kilomètres par seconde.", "1000 V :  $v_0\\approx1{,}9\\times10^7$ m/s")
T.page("2. Dévier", "Deuxième partie : la déviation. La vitesse est horizontale, la force est verticale et constante. Cela ne te rappelle rien ? C'est un tir horizontal.", fig="part-deviation", w=560, fx=700, hmax=310, section="Dévier", note="La même chaîne que pour le projectile.")
T.l("T C I : sur x, pas de force. Sur y, l'accélération vaut e U sur m d.", "$a_x=0$        $a_y=\\dfrac{eU}{md}$")
T.l("Les primitives. x égale v zéro t. y égale un demi de a t carré.", "$x=v_0t$        $y=\\frac12a_yt^2$")
T.l("On chasse le temps. C'est une parabole.", "!$y=\\dfrac{eU}{2mdv_0^2}\\,x^2$")
T.l("Sort-il sans toucher la plaque ? Je calcule y à la sortie, et je le compare à d sur deux. Pas à d : il est entré au milieu.", "Il sort si  $y_S<\\dfrac d2$", "*Pas $d$ : il est entré au milieu !")
T.page("3. L'écran", "Troisième partie : après les plaques. Plus de champ, donc plus de force. Principe de l'inertie : il va tout droit.", fig="part-deviation", w=560, fx=700, hmax=310, section="L'écran", note="Après les plaques, une ligne droite.")
T.l("Et cette droite, si on la prolonge en arrière, passe par le milieu C des plaques.", "+La droite semble venir du milieu $C$.")
T.l("L'angle de sortie : tangente alpha. C'est la pente de la parabole au point S.", "$\\tan\\alpha=\\dfrac{eU\\ell}{mdv_0^2}$")
T.l("La déviation sur l'écran : Y égale L, la distance de C à l'écran, fois tangente alpha.", "!$Y=L\\,\\tan\\alpha$")
T.l("Y est proportionnelle à la tension U. C'est comme cela qu'on mesure une tension avec un oscilloscope.", "$Y$ est proportionnelle à $U$.")
T.atoi("À toi. Un proton est dévié vers le haut. Quel est le signe de la plaque du haut ?", "Le proton est positif. Il est attiré par le signe contraire. La plaque du haut est négative.", "+Proton (+) : plaque du haut négative.", ecrit="Un proton est dévié vers le haut. Signe de la plaque du haut ?")
T.resume([
    ("Un : la force est q E, et la particule va vers la plaque de signe contraire.", "$\\vec F=q\\vec E$ , vers le signe contraire."),
    ("Deux : accélérer, c'est le T E C.", "Accélérer : $\\frac12mv_0^2=|q|U_0$."),
    ("Trois : dévier, c'est un tir horizontal. Une parabole.", "Dévier : TCI, puis la chaîne → parabole."),
    ("Quatre : elle sort si y S est plus petit que d sur deux.", "Elle sort si $y_S<d/2$."),
    ("Cinq : après, une droite qui vient du milieu des plaques.", "Écran : droite issue de $C$ , $Y=L\\tan\\alpha$."),
], "Passe aux fiches, puis au tube complet. À bientôt !")
