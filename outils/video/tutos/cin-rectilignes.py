# -*- coding: utf-8 -*-
"""Cinématique, étape « rectilignes ». Valeurs contrôlées par outils/verif_cinematique.py."""
from cours import *

T = TUTO = Lecon("cin-rectilignes", "Les mouvements en ligne droite", parcours="physique-cinematique")
T.objectif([
    ("Bonjour ! Aujourd'hui, tout ce qui se passe sur une ligne droite : vitesse constante, accélération, freinage, demi-tour.", "Vitesse constante, accélération, freinage, demi-tour."),
    ("Ces équations reviennent toute l'année, à chaque fois que les forces sont constantes.", "Pourquoi : elles servent toute l'année."),
    ("Le plus important, c'est de bien poser le départ : où est l'origine, quel est l'axe, et quand je déclenche le chronomètre.", "!D'abord : origine, axe, chronomètre."),
])
T.choix([
    ("Une durée ou une date : v égale a t plus v zéro, ou l'équation de x.", "une durée, une date", "$v=at+v_0$  ou  $x(t)$"),
    ("Une distance ou une vitesse, sans durée : la relation sans le temps.", "une distance, sans durée", "$v^2-v_0^2=2a(x-x_0)$"),
    ("Il s'arrête, ou il fait demi-tour : la vitesse est nulle.", "« s'arrête », « demi-tour »", "$v=0$"),
    ("Il passe par l'origine : x est nul.", "« passe par l'origine »", "$x=0$"),
])
T.page("Accélérer", "Une voiture passe de dix à vingt mètres par seconde en cinq secondes.", fig="cin-graphe-trois", w=500, hmax=340, fx=750, section="Accélérer", note="Deux façons : avec le temps, ou sans le temps.")
T.l("L'accélération, c'est ce que la vitesse gagne en une seconde. Dix en cinq secondes : deux mètres par seconde au carré.", "$a=\\dfrac{20-10}5=2\\ \\mathrm{m/s^2}$")
T.l("La distance. Avec le temps : un demi de a t carré, plus v zéro t. Soixante-quinze mètres.", "$d=\\frac12\\times2\\times25+10\\times5=75$ m")
T.l("Sans le temps : quatre cents moins cent, égale quatre d. Encore soixante-quinze. Choisis toujours celle qui utilise tes données.", "~ou :  $20^2-10^2=2\\times2\\times d$ ,  $d=75$ m")
T.page("Freiner", "Le freinage d'une voiture. Un piège classique : le conducteur ne freine pas tout de suite.", section="Freiner", note="Distance d'arrêt : réaction plus freinage.")
YV = 330
def fr(v0, t):
    if t <= 1: return 90 + 14 * v0 * t
    s = min(t - 1, v0 / 6.25); return 90 + 14 * (v0 + v0 * s - 3.125 * s * s)
T.dit("Regarde deux voitures. L'une à quatre-vingt-dix, l'autre à quarante-cinq kilomètres-heure. Elles voient le danger au même instant.", sol(60, 1240, YV - 60, "s1"), sol(60, 1240, YV + 60, "s2"),
      mobile("a", "bus", 90, YV - 60, "rouge", w=84, h=40, texte="90", taille=18), mobile("b", "bus", 90, YV + 60, "vert", w=84, h=40, texte="45", taille=18))
T.fait(suit("a", echant(lambda t: (fr(25, t), YV - 60), 0, 5, 80), 5.0), suit("b", echant(lambda t: (fr(12.5, t), YV + 60), 0, 5, 80), 5.0), duree=5.4)
T.y = 450
T.l("À quatre-vingt-dix, pendant une seconde de réaction, elle avance de vingt-cinq mètres. Puis elle freine sur cinquante. Total : soixante-quinze.", "à 90 km/h :  $25+\\dfrac{25^2}{2\\times6{,}25}=25+50=75$ m")
T.l("À quarante-cinq, il faut seulement vingt-cinq mètres. Deux fois moins vite, trois fois moins de distance.", "à 45 km/h :  $12{,}5+12{,}5=25$ m")
T.page("Le demi-tour", "Le demi-tour, maintenant. x égale t carré moins six t plus cinq.", section="Demi-tour", note="Je découpe au demi-tour, puis j'ajoute les distances.")
YD, KD, OD = 575, 62, 760
def dt_(t): return (OD + KD * (t * t - 6 * t + 5), YD)
T.dit("Regarde-le bouger sur son axe.", fleche("axe", 480, YD + 14, 1200, YD + 14, couleur="noir"), trait("o", OD, YD + 4, OD, YD + 24, couleur="noir"), ecrire("lo", OD - 8, YD + 24, "$O$", couleur="noir", taille=28),
      ecrire("l5", OD + 5 * KD - 6, YD + 24, "$5$", couleur="noir", taille=28), ecrire("l4", OD - 4 * KD - 16, YD + 24, "$-4$", couleur="noir", taille=28), mobile("m", "balle", *dt_(0), r=13))
T.fait(suit("m", echant(dt_, 0, 5, 90), 5.0), duree=5.3)
T.l("Il part de cinq, il recule, il s'arrête, puis il repart en avant. Quand fait-il demi-tour ? Quand la vitesse est nulle. Deux t moins six égale zéro : trois secondes. Il est alors à moins quatre.", "$v=2t-6=0$ ,  $t=3$ s ,  $x=-4$ m")
T.l("Quelle distance a-t-il parcourue en cinq secondes ? De cinq à moins quatre : neuf mètres. De moins quatre à zéro : quatre mètres. Treize en tout.", "Distance :  $9+4=13$ m")
T.l("Et pas cinq, l'écart entre le départ et l'arrivée. C'est le piège.", "*Pas $x(5)-x(0)$ : je découpe !")
T.page("Un trajet en plusieurs phases", "Une sprinteuse court un cent mètres. Elle accélère, puis garde sa vitesse.", section="Les phases", note="L'accélération change : nouvelle phase. La vitesse et la position passent le relais.")
T.l("Phase une : deux mètres et demi par seconde au carré, pendant quatre secondes. À la fin : dix mètres par seconde, et vingt mètres.", "Phase 1 (4 s) :  $v_1=2{,}5\\times4=10$ m/s ,  $x_1=20$ m")
T.l("Phase deux : l'accélération change, donc de nouvelles équations. Elle commence à quatre secondes, en vingt mètres. J'écris donc t moins quatre.", "Phase 2 :", "!$x=10\\,(t-4)+20$")
T.l("L'arrivée : x égale cent. On trouve douze secondes.", "$x=100$ :  $t=12$ s")
T.l("Le piège : écrire dix t plus vingt. À quatre secondes, elle serait déjà à soixante mètres.", "*Piège : $x=10t+20$. À 4 s, cela donnerait 60 m !")
T.atoi("À toi. x égale moins deux t carré plus douze t. Quelle est l'accélération ?", "Le nombre devant t carré, c'est un demi de a. Donc a vaut moins quatre.", "+$\\frac12a=-2$ ,  donc  $a=-4\\ \\mathrm{m/s^2}$", ecrit="$x=-2t^2+12t$. Quelle est l'accélération ?")
T.resume([
    ("Un : origine, axe, origine des dates.", "Origine, axe, origine des dates."),
    ("Deux : avec une durée, les équations horaires. Sans durée, la relation sans le temps.", "Avec durée : $x(t)$, $v(t)$. Sans : $v^2-v_0^2=2a(x-x_0)$."),
    ("Trois : demi-tour, vitesse nulle, et je découpe.", "Demi-tour : $v=0$, et je découpe."),
    ("Quatre : nouvelle accélération, nouvelle phase.", "Nouvelle accélération : nouvelle phase."),
    ("Cinq : arrêt d'une voiture, réaction plus freinage.", "Arrêt : réaction + freinage."),
], "Passe aux fiches, puis à la course guidée. À bientôt !")
