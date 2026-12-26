# -*- coding: utf-8 -*-
"""Cinématique, étape « circulaires ». Valeurs contrôlées par outils/verif_cinematique.py."""
from cours import *

T = TUTO = Lecon("cin-circulaires", "Les mouvements circulaires", parcours="physique-cinematique")
T.objectif([
    ("Bonjour ! Aujourd'hui, tout ce qui tourne : une roue, un manège, un ventilateur.", "Une roue, un manège, un ventilateur."),
    ("On en aura besoin en dynamique, pour les pendules, les pistes et les virages.", "Pourquoi : pendules, pistes, virages en dynamique."),
    ("L'idée est simple : sur un cercle, on remplace la distance par un angle.", "!distance  →  angle, en radians"),
])
T.section("Regarde", "Même angle pour tous les points, mais pas la même vitesse.")
T.fait(efface(), duree=0.6)
CX, CY, R1, R2 = 420, 380, 220, 110
def c(R, t): return (CX + R * cos(t), CY - R * sin(t))
T.dit("Regarde ce manège. Deux enfants : l'un au bord, l'autre à mi-chemin du centre.", ecrire("ti", 40, 82, "Un manège vu de dessus", couleur="rouge", taille=36),
      mobile("disq", "balle", CX, CY, "gris", r=R1 + 18), mobile("ax", "point", CX, CY, "noir", r=6), mobile("e2", "balle", *c(R2, 0), couleur="vert", r=15, ancre=[CX, CY]), mobile("e1", "balle", *c(R1, 0), couleur="rouge", r=15, ancre=[CX, CY]))
def tour_(R): return echant(lambda t: c(R, t), 0, 1.75 * pi, 100)
T.fait(suit("e1", tour_(R1), 5.0, trace="rouge"), suit("e2", tour_(R2), 5.0, trace="vert"), duree=5.3)
T.dit("Dans le même temps, ils ont tourné du même angle. Mais celui du bord a fait deux fois plus de chemin : il va deux fois plus vite.",
      ecrire("a1", 740, 230, "même angle, même durée", couleur="bleu", taille=34, a=0.2), ecrire("a2", 740, 290, "au bord : 2 fois plus de chemin", couleur="rouge", taille=34, a=0.6))
T.dit("C'est pour cela qu'on compte en angles : un seul nombre décrit toute la roue.", ecrire("a3", 740, 370, "L'angle décrit toute la roue.", couleur="vert", taille=34, a=0.4))
T.page("De l'angle à la distance", "Pour passer de l'angle à la distance, on multiplie par le rayon.", fig="circ-angle", w=420, hmax=380, fx=810, section="Les angles", note="Je multiplie par R pour passer de la roue à un point de la roue.")
T.l("L'arc parcouru : R fois l'angle, en radians.", "$s=R\\,\\theta$")
T.l("La vitesse angulaire, oméga : l'angle balayé en une seconde. La vitesse du point : R oméga.", "!$v=R\\,\\omega$      ($\\omega$ en rad/s)")
T.l("Et l'accélération angulaire, thêta deux points : ce que oméga gagne en une seconde.", "$a_\\tau=R\\,\\ddot\\theta$      ($\\ddot\\theta$ en rad/s²)")
T.l("Avant tout calcul, je convertis. Un tour : deux pi radians. Des tours par minute : je multiplie par deux pi, et je divise par soixante.", "+1 tour $=2\\pi$ rad", "+$N$ tours/min  →  $\\dfrac{2\\pi N}{60}$ rad/s")
T.page("L'accélération en deux morceaux", "Sur une courbe, l'accélération a deux morceaux.", fig="circ-frenet2", w=460, hmax=360, fx=780, section="Frenet", note="Uniforme ne veut pas dire sans accélération.")
T.l("Le long de la vitesse : a tau. La valeur de la vitesse change.", "$a_\\tau=\\dfrac{dv}{dt}$     la valeur change")
T.l("Vers le centre : a n. La direction change.", "!$a_n=\\dfrac{v^2}R=R\\,\\omega^2$", "la direction change")
T.l("L'accélération totale : Pythagore.", "$a=\\sqrt{a_\\tau^2+a_n^2}$")
T.l("Si la roue tourne régulièrement, a tau est nulle. Mais pas a n ! Le mouvement est uniforme, et pourtant il y a une accélération.", "*Uniforme : $a_\\tau=0$, mais $a_n\\neq0$ !")
T.page("Une roue qui tourne régulièrement", "Une roue de trente centimètres de rayon fait cent vingt tours par minute.", section="Uniforme", note="D'abord les radians et les secondes.")
T.l("Je convertis : quatre pi radians par seconde, environ douze virgule six.", "$\\omega=\\dfrac{2\\pi\\times120}{60}=4\\pi\\approx12{,}6$ rad/s")
T.l("La période, c'est la durée d'un tour : une demi-seconde.", "$T=\\dfrac{2\\pi}\\omega=0{,}5$ s")
T.l("Un point du bord : v égale R oméga, trois mètres virgule huit par seconde.", "$v=R\\omega=0{,}3\\times12{,}6\\approx3{,}8$ m/s")
T.l("Son accélération : R oméga carré, quarante-sept, vers le centre.", "$a=R\\omega^2\\approx47\\ \\mathrm{m/s^2}$ ,  vers le centre")
T.page("Démarrer, s'arrêter", "Un ventilateur passe de zéro à vingt radians par seconde en cinq secondes.", section="Varié", note="Les formules de la ligne droite, avec des angles.")
T.l("Les formules sont celles de la ligne droite. Je remplace x par thêta, v par oméga, a par thêta deux points.", "$\\omega=\\ddot\\theta\\,t+\\omega_0$", "$\\theta=\\frac12\\ddot\\theta\\,t^2+\\omega_0t$", "$\\omega^2-\\omega_0^2=2\\,\\ddot\\theta\\,\\theta$")
T.l("L'accélération angulaire : vingt divisé par cinq, quatre.", "$\\ddot\\theta=\\dfrac{20}5=4$ rad/s²")
T.l("L'angle : cinquante radians. En tours, je divise par deux pi : environ huit tours.", "$\\theta=\\frac12\\times4\\times25=50$ rad $\\approx8$ tours")
T.l("Le piège : mettre des tours dans ces formules. Toujours des radians.", "*Toujours des radians dans ces formules.")
T.atoi("À toi. Une roue lancée à trente radians par seconde s'arrête après avoir tourné de quarante-cinq radians. Quelle est son accélération angulaire ?", "Pas de durée : la relation sans le temps. Moins neuf cents égale quatre-vingt-dix fois thêta deux points. On trouve moins dix.", "+$0-900=2\\,\\ddot\\theta\\times45$ ,  $\\ddot\\theta=-10$ rad/s²",
       ecrit="Une roue à 30 rad/s s'arrête après 45 rad. Accélération angulaire ?", s=8)
T.resume([
    ("Un : je convertis en radians et en secondes.", "Je convertis : radians, secondes."),
    ("Deux : v égale R oméga.", "$v=R\\omega$."),
    ("Trois : a n égale v carré sur R, ou R oméga carré, vers le centre.", "$a_n=v^2/R=R\\omega^2$, vers le centre."),
    ("Quatre : circulaire uniforme, l'accélération n'est pas nulle.", "Uniforme : $a_\\tau=0$, $a_n\\neq0$."),
    ("Cinq : quand la roue démarre ou freine, les formules de la ligne droite, avec des angles.", "Varié : les formules de la droite, avec des angles."),
], "Passe aux fiches, puis au manège guidé. À bientôt !")
