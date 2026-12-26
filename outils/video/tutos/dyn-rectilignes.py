# -*- coding: utf-8 -*-
"""Dynamique, étape « rectilignes ». Valeurs contrôlées par outils/verif_dynamique_suite.py."""
from cours import *

T = TUTO = Lecon("dyn-rectilignes", "Les mouvements en ligne droite")
T.objectif([
    ("Bonjour ! Aujourd'hui, tous les mouvements en ligne droite : tirer, freiner, descendre une pente, la remonter, tomber.", "Tirer, freiner, descendre, monter, tomber."),
    ("Pourquoi ? C'est presque toujours le début d'un problème. La vitesse trouvée ici sert pour la suite.", "Pourquoi : c'est le début de presque tous les problèmes."),
    ("Comment ? Avec une seule méthode. D'un cas à l'autre, il n'y a que deux choses qui changent : les forces, et le sens de l'axe.", "+Une seule méthode. Ce qui change : les forces, l'axe."),
])
T.choix([
    ("Une accélération, une force, une durée : le T C I, puis les équations horaires.", "une accélération, une force, une durée", "TCI"),
    ("Une vitesse ou une distance, sans durée : le T E C.", "une vitesse ou une distance, sans durée", "TEC"),
    ("Et si la vitesse est constante : le principe de l'inertie.", "la vitesse est constante", "principe de l'inertie"),
])
T.page("Descendre une pente", "Premier cas, le plus fréquent : la pente. Un solide de deux kilos descend une pente de trente degrés, longue de six mètres. Il part sans vitesse, et il y a un frottement de quatre newtons.",
       fig="rect-descente", section="Descendre", note="(Ox) dans le sens du mouvement donne a. (Oy) perpendiculaire donne la réaction.")
T.l("Trois forces : le poids, la réaction normale, et le frottement, opposé à la vitesse. On écrit le T C I.", "!$\\vec P+\\vec R_N+\\vec f=m\\,\\vec a$")
T.l("Je projette sur l'axe des x, le long de la pente. Le poids donne m g sinus alpha. La réaction donne zéro. Le frottement donne moins f.", "sur $(Ox)$ :  $mg\\sin\\alpha+0-f=ma$")
T.l("Donc a égale g sinus alpha moins f sur m. Cinq moins deux : trois mètres par seconde au carré.", "$a=g\\sin\\alpha-\\dfrac fm=5-2$", "!$a=3\\ \\mathrm{m/s^2}$")
T.l("Sur l'axe des y, le solide ne décolle pas : pas d'accélération. Donc la réaction égale m g cosinus alpha.", "sur $(Oy)$ :  $R_N=mg\\cos\\alpha\\approx17{,}3$ N")
T.l("La vitesse en bas, avec le T E C. Le poids travaille : soixante joules. Le frottement enlève vingt-quatre joules. Il reste trente-six. La vitesse est de six mètres par seconde.",
    "TEC :  $\\frac12mv^2=60-24=36$ J", "$v=6$ m/s")
T.l("L'autre façon, avec le T C I : v carré égale deux a d. Deux fois trois fois six, trente-six. C'est pareil.", "~ou bien :  $v^2=2\\,a\\,d=2\\times3\\times6=36$")
T.l("Et la durée ? v égale a t, donc deux secondes.", "$v=at$,  donc  $t=2$ s")

T.page("Monter, puis redescendre", "Deuxième cas : on lance le solide vers le haut, à six mètres par seconde. Le frottement est maintenant de deux newtons.", fig="rect-montee",
       section="Monter, redescendre", note="Le sens change, donc le frottement change de sens. Je refais le schéma.")
C, S = cos(rad(30)), .5
X0, Y0 = 1180, 620
def pt(d): return (X0 - 95 * d * C, Y0 - 95 * d * S, 30)
T.dit("Regarde. Il monte, il ralentit, il s'arrête, puis il redescend. Il va moins vite au retour qu'à l'aller.",
      poly("pente", [(X0, Y0), (X0 - 420, Y0 - 420 * .5774), (X0 - 420, Y0)], bord=[(X0, Y0), (X0 - 420, Y0 - 420 * .5774)], a=0.0),
      mobile("m", "caisse", *pt(0)[:2], w=44, h=32, angle=30, a=0.02))
T.fait(suit("m", echant(lambda t: pt(6 * t - 3 * t * t), 0, 1), 2.0), duree=2.2)
T.fait(suit("m", echant(lambda t: pt(3 - 2 * t * t), 0, 1.2247), 2.45), duree=2.7)
T.l("En montée, le poids et le frottement freinent tous les deux. a vaut moins cinq, moins un : moins six.", "Montée :  $a=-(5+1)=-6\\ \\mathrm{m/s^2}$")
T.l("Il s'arrête après trois mètres.", "$0-6^2=2\\times(-6)\\,d$,   $d=3$ m")
T.l("Va-t-il redescendre ? Oui, car m g sinus alpha, dix newtons, est plus grand que le frottement.", "+Il redescend car $mg\\sin\\alpha>f$.")
T.l("En descente, le frottement a changé de sens. Il freine toujours, mais vers le haut. a vaut cinq moins un : quatre.", "Descente :  $a=5-1=4\\ \\mathrm{m/s^2}$")
T.l("Il revient à quatre virgule neuf mètres par seconde. Moins qu'au départ : le frottement a pris de l'énergie.", "$v=\\sqrt{2\\times4\\times3}\\approx4{,}9$ m/s")
T.l("Le piège : garder la même accélération pour l'aller et le retour.", "*Piège : garder la même accélération.")

T.page("La chute libre", "Dernier cas : la chute libre. Libre veut dire : une seule force, le poids.", section="Chute libre", note="Toutes les masses tombent de la même façon.")
T.l("Le T C I donne : m g égale m a. La masse se simplifie. L'accélération est g, pour tous les objets.", "$m\\vec g=m\\vec a$,   donc", "!$\\vec a=\\vec g$",
    g=(sol(820, 1220, 600, a=0.1), mobile("b1", "balle", 920, 120, r=26, texte="lourd", taille=16, a=0.12), mobile("b2", "balle", 1100, 120, "vert", r=13, a=0.12)))
T.fait(suit("b1", echant(lambda t: (920, 120 + 454 * t * t), 0, 1), 1.8), suit("b2", echant(lambda t: (1100, 120 + 467 * t * t), 0, 1), 1.8), duree=2.6)
T.l("Et si on lance une balle vers le haut ? On garde un seul axe, vers le haut, et une seule accélération : moins g. À la montée comme à la descente. Une seule équation, de la main jusqu'au sol.",
    "Lancer vers le haut, axe vers le haut :", "$a=-g$ tout le temps", "$z=-\\frac12gt^2+v_0t+h$")
T.l("Au sommet, la vitesse est nulle. Mais pas l'accélération : le poids agit toujours.", "*Au sommet : $v=0$, mais $a=-g$.")
T.atoi("À toi. Une voiture freine sur quarante mètres, à vingt mètres par seconde. À quarante mètres par seconde, avec la même force, quelle distance lui faut-il ?",
       "La distance est proportionnelle au carré de la vitesse. Deux fois plus vite, quatre fois plus de distance : cent soixante mètres.", "+Freinage : $d$ proportionnelle à $v_0^2$ → 160 m",
       ecrit="À 20 m/s, une voiture freine sur 40 m. À 40 m/s, même force : quelle distance ?")
T.resume([
    ("Un : l'axe des x dans le sens du mouvement donne l'accélération. L'axe des y donne la réaction.", "$(Ox)$ donne $a$, $(Oy)$ donne $R_N$."),
    ("Deux : sur une pente, m g sinus alpha le long du plan, m g cosinus alpha perpendiculairement.", "Pente : $mg\\sin\\alpha$ le long, $mg\\cos\\alpha$ perpendiculaire."),
    ("Trois : le frottement est opposé à la vitesse. Si le sens change, je refais le schéma.", "$\\vec f$ est opposé à la vitesse."),
    ("Quatre : une durée, T C I. Une vitesse ou une distance, T E C.", "Durée : TCI. Vitesse, distance : TEC."),
    ("Cinq : en chute libre, l'accélération est g.", "Chute libre : $\\vec a=\\vec g$."),
], "À toi de jouer : les fiches, puis l'exercice du skieur. À bientôt !")
