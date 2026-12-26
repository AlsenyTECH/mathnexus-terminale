# -*- coding: utf-8 -*-
"""Cinématique, étape « outils ». Valeurs contrôlées par outils/verif_cinematique.py."""
from cours import *

T = TUTO = Lecon("cin-outils", "Les outils de la cinématique", parcours="physique-cinematique")
T.objectif([
    ("Bonjour ! La cinématique décrit un mouvement : où est l'objet, à quelle vitesse il va, et comment sa vitesse change.", "Décrire un mouvement : où ? à quelle vitesse ?"),
    ("Elle ne dit pas pourquoi il bouge. Les forces, ce sera la dynamique, juste après.", "Pourquoi il bouge : ce sera la dynamique."),
    ("On va suivre une moto-taxi, et se poser cinq questions. Chaque outil arrivera quand on en aura besoin.", "+Une moto, cinq questions, cinq outils."),
])
# le trajet : 1 m = 5 px sur la droite
T.section("Regarde", "Elle démarre, elle roule, elle tourne, elle freine.")
T.fait(efface(), duree=0.6)
YR, XA, KX = 560, 110, 6
xB, xC, RV = XA + 25 * KX, XA + 125 * KX, 120
def route(t):
    if t <= 5: return (XA + KX * t * t, YR)
    if t <= 15: return (xB + KX * 10 * (t - 5), YR)
    if t <= 18.14:
        u = (t - 15) / 3.14 * pi / 2
        return (xC + RV * sin(u), YR - RV + RV * cos(u), -u * 180 / pi)
    s = t - 18.14
    return (xC + RV, YR - RV - KX * 2 * (10 * s - 1.25 * s * s), -90)
T.dit("Voici son trajet.", ecrire("ti", 40, 82, "Le trajet de la moto", couleur="rouge", taille=36), trait("r1", XA - 40, YR + 16, xC, YR + 16, couleur="gris", d=0.6),
      trait("r3", xC + RV + 16, YR - RV, xC + RV + 16, 180, couleur="gris", d=0.6),
      mobile("m", "moto", *route(0)[:2], w=60, h=34),
      *[ecrire("n" + n, x, y, "$%s$" % n, couleur="noir", taille=36, a=0.3) for n, x, y in [("A", XA - 14, YR + 26), ("B", xB - 12, YR + 26), ("C", xC - 12, YR + 26), ("D", xC + RV + 34, YR - RV - 24), ("E", xC + RV + 34, YR - RV - 264)]])
T.fait(suit("m", echant(route, 0, 22.14, 140), 8.0, trace="bleu", tirets=True), duree=8.4)
T.dit("De A à B, elle démarre. De B à C, elle roule à vitesse constante. De C à D, elle tourne. De D à E, elle freine, et elle s'arrête.",
      ecrire("p1", XA + 10, 480, "démarre", couleur="vert", taille=30, a=0.05), ecrire("p2", 520, 480, "vitesse constante", couleur="vert", taille=30, a=0.28), ecrire("p3", xC - 30, 420, "tourne", couleur="vert", taille=30, a=0.55), ecrire("p4", xC - 10, 260, "freine", couleur="vert", taille=30, a=0.75))
T.page("Position, vitesse, accélération", "Première question : où est la moto ? Il faut un départ, un axe, et un chronomètre.", fig="cin-graphe-moto", w=500, hmax=330, fx=750, section="Dériver", note="Position, puis vitesse, puis accélération : à chaque pas, je dérive.")
T.l("L'équation horaire donne la position à chaque date. Pendant le démarrage : x égale t carré. Au bout de cinq secondes, elle est à vingt-cinq mètres.", "1. Où ?  $x=t^2$     $AB=25$ m")
T.l("Deuxième question : à quelle vitesse ? Distance sur durée, cela donne seulement la vitesse moyenne. Le compteur, lui, montre la vitesse à un instant. C'est la dérivée de la position.", "2. Vitesse :", "!$v=\\dfrac{dx}{dt}=2t$")
T.l("À cinq secondes, elle roule à dix mètres par seconde.", "$v_B=10$ m/s = 36 km/h")
T.l("Troisième question : comment la vitesse change-t-elle ? L'accélération, c'est ce que la vitesse gagne ou perd en une seconde. C'est la dérivée de la vitesse.", "3. Accélération :", "!$a=\\dfrac{dv}{dt}=2\\ \\mathrm{m/s^2}$")
T.l("Sur le graphe de la vitesse, l'accélération, c'est la pente. Et la distance, c'est l'aire sous la courbe.", "+Graphe de $v$ : pente $=a$, aire $=$ distance.")
T.page("Le chemin inverse", "Quatrième question : le freinage. Cette fois, on connaît l'accélération : moins deux virgule cinq. On cherche la distance.", section="Remonter", note="Je connais a, je cherche x : je prends les primitives.")
T.l("Au lieu de dériver, on fait le contraire : des primitives. Et il apparaît des constantes : la vitesse et la position au départ.", "$a$ constante  →  $v=at+v_0$", "    →  $x=\\frac12at^2+v_0t+x_0$")
T.l("Elle s'arrête quand la vitesse est nulle. Moins deux virgule cinq t, plus dix, égale zéro : quatre secondes.", "$v=-2{,}5t+10=0$ ,  $t=4$ s")
T.l("On remplace dans x : vingt mètres.", "$x=-1{,}25\\times16+10\\times4=20$ m")
T.l("L'autre façon, sans le temps : v carré moins v zéro carré égale deux a, fois la distance. On trouve aussi vingt mètres.", "~Sans le temps :", "!$v^2-v_0^2=2a\\,(x-x_0)$", "$0-100=-5\\,d$ ,  $d=20$ m")
T.l("Attention : ces formules marchent seulement si l'accélération est constante.", "*Seulement si $a$ est constante !")
T.page("Et dans le virage ?", "Cinquième question. Dans le virage, le compteur reste à dix mètres par seconde. Y a-t-il une accélération ?", fig="cin-virage", w=460, hmax=400, fx=780, section="Le virage", note="La valeur ne change pas, mais la direction change.")
T.l("Oui ! La vitesse est un vecteur. Sa valeur ne change pas, mais sa direction tourne. Donc il y a une accélération, vers le centre.", "+Oui : la direction change.")
T.l("L'accélération a deux morceaux. a tau, le long de la vitesse : la valeur change. a n, vers le centre : la direction change.", "!$a_\\tau=\\dfrac{dv}{dt}$      $a_n=\\dfrac{v^2}{R}$")
T.l("Ici, a tau est nulle. a n vaut cent sur vingt : cinq mètres par seconde au carré.", "$a_\\tau=0$ ,   $a_n=\\dfrac{100}{20}=5\\ \\mathrm{m/s^2}$")
T.choix([
    ("Je connais la position, je cherche la vitesse : je dérive.", "je connais $x(t)$, je cherche $v$ ou $a$", "je dérive"),
    ("Je connais l'accélération, je cherche la vitesse ou la position : je prends les primitives.", "je connais $a$, je cherche $v$ ou $x$", "les primitives"),
    ("Pas de durée dans la question : la relation sans le temps.", "$a$ constante, pas de durée", "$v^2-v_0^2=2a(x-x_0)$"),
    ("Une courbe : a tau et a n.", "une trajectoire courbe", "$a_\\tau$ et $a_n$"),
], voix="Voilà tous les outils. Le réflexe : que me donne-t-on, que me demande-t-on, quel outil je prends ?", entetes=("La situation", "L'outil"))
T.y = 480
T.atoi("À toi. La vitesse est de moins cinq, et l'accélération de moins deux. Le mobile ralentit-il ?", "Non ! Les deux ont le même signe : il accélère, dans le sens contraire de l'axe. C'est le signe du produit a fois v qui compte.", "+$a\\cdot v>0$ : il accélère, en reculant.",
       ecrit="$v=-5$ m/s et $a=-2$ m/s². Le mobile ralentit-il ?")
T.resume([
    ("Un : je pose l'origine, l'axe, et l'origine des dates.", "Origine, axe, origine des dates."),
    ("Deux : je dérive pour aller de x à v, puis à a.", "$x$ → $v$ → $a$ : je dérive."),
    ("Trois : je prends les primitives pour revenir.", "$a$ → $v$ → $x$ : les primitives, avec $v_0$ et $x_0$."),
    ("Quatre : a fois v positif, accéléré. Négatif, retardé.", "$a\\cdot v>0$ : accéléré. $a\\cdot v<0$ : retardé."),
    ("Cinq : dans un virage, il y a toujours une accélération.", "Virage : $a_n=v^2/R$, vers le centre."),
], "Passe à l'exercice du robot. À bientôt !")
