# -*- coding: utf-8 -*-
"""Dynamique, étape « chute-fluide ». Valeurs contrôlées par outils/verif_dynamique_suite.py."""
from cours import *
from math import exp

T = TUTO = Lecon("dyn-chute-fluide", "La chute dans un fluide")
T.objectif([
    ("Bonjour ! Jusqu'ici, on négligeait l'air. Aujourd'hui, l'objet tombe dans un fluide qui le freine : une bille dans l'huile, un parachutiste dans l'air.", "Une chute freinée : bille dans l'huile, parachutiste."),
    ("À quoi ça sert ? À mesurer la viscosité d'une huile. Et à comprendre pourquoi un parachutiste ne va pas de plus en plus vite.", "Pourquoi : mesurer une viscosité."),
    ("Les outils : le T C I au début, et le principe de l'inertie à la fin.", "+Le TCI au début, l'inertie à la fin."),
])
T.section("Regarde", "Plus elle va vite, plus le fluide la freine.")
T.fait(efface(), duree=0.6)
# bille dans un tube + courbe v(t) ; vl = 3 m/s, tau = 0,4 s
GX, GY = 620, 560
def z(t): return 3 * (t - .4 * (1 - exp(-t / .4)))
def gr(t): return (GX + 230 * t, GY - 120 * 3 * (1 - exp(-t / .4)))
T.dit("Regarde cette bille qu'on lâche dans l'huile, et sa vitesse sur le graphe.", ecrire("ti", 40, 82, "Une bille dans l'huile", couleur="rouge", taille=36),
      poly("tube", [(200, 170), (380, 170), (380, 630), (200, 630)], fond="#e3ecfb"), trait("t1", 200, 140, 200, 630, couleur="noir"), trait("t2", 380, 140, 380, 630, couleur="noir"), trait("t3", 200, 630, 380, 630, couleur="noir"),
      fleche("ax", GX, GY, 1220, GY, couleur="noir", a=0.5), fleche("ay", GX, GY, GX, 130, couleur="noir", a=0.5), ecrire("lt", 1190, GY + 8, "temps", couleur="noir", taille=26, a=0.6), ecrire("lv", GX + 14, 118, "vitesse", couleur="noir", taille=26, a=0.6),
      mobile("b", "balle", 290, 190, r=18, a=0.1), mobile("g", "point", *gr(0), couleur="rouge", r=7, a=0.6))
T.fait(suit("b", echant(lambda t: (290, 190 + 62 * z(t)), 0, 2.35), 5.4), suit("g", echant(gr, 0, 2.35), 5.4, trace="rouge"), duree=5.8)
T.dit("Au départ, pas de vitesse, donc pas de frottement : elle accélère. Ensuite, plus elle va vite, plus le fluide la freine. À la fin, la vitesse ne change plus. C'est la vitesse limite.",
      ecrire("k1", 640, 590, "accélère", couleur="vert", taille=30, a=0.2), trait("lim", GX, GY - 360, 1190, GY - 360, couleur="violet", a=0.8), ecrire("k2", 940, 214, "vitesse limite", couleur="violet", taille=34, a=0.85))
T.page("Les trois forces", "Trois forces agissent sur la bille.", fig="fluide-forces", w=360, hmax=420, fx=870, section="Les forces", note="La poussée d'Archimède utilise la masse volumique du fluide.")
T.l("Le poids, vers le bas : m g.", "Poids :  $P=mg$ ,  vers le bas")
T.l("La poussée d'Archimède, vers le haut. C'est le poids du fluide déplacé. Donc on utilise la masse volumique du fluide, pas celle de la bille.", "Archimède :  $\\Pi=\\rho_{\\text{fluide}}\\,V\\,g$ ,  vers le haut", "*Celle du fluide, pas de la bille !")
T.l("Et le frottement, opposé à la vitesse. Il est proportionnel à la vitesse : k fois v. Pour une bille, six pi êta r v, où êta est la viscosité.", "Frottement :  $f=k\\,v$     (bille : $f=6\\pi\\eta rv$)")
T.page("L'équation différentielle", "On écrit le T C I, projeté sur la verticale, vers le bas.", fig="fluide-forces", w=360, hmax=420, fx=870, section="L'équation", note="L'accélération n'est pas constante : pas de formules du MRUV ici.")
T.l("m g, moins la poussée, moins k v, égale m fois d v sur d t.", "$mg-\\Pi-kv=m\\,\\dfrac{dv}{dt}$")
T.l("On divise tout par m, et on met les v du même côté.", "$\\dfrac{dv}{dt}+\\dfrac km\\,v=g-\\dfrac{\\Pi}{m}$")
T.l("On l'écrit sous cette forme. Tau est un temps, m sur k. C est l'accélération au départ.", "!$\\dfrac{dv}{dt}+\\dfrac v\\tau=C$", "$\\tau=\\dfrac mk$        $C=g\\left(1-\\dfrac{\\rho_f}{\\rho}\\right)$")
T.l("Le piège : utiliser v égale a t. C'est faux ici, car l'accélération change tout le temps.", "*Interdit : $v=at$. L'accélération change.")
T.page("La vitesse limite", "À la fin, la vitesse est constante. Donc sa dérivée est nulle.", fig="fluide-courbe", w=560, hmax=360, fx=700, section="La vitesse limite", note="Vitesse constante : les forces se compensent.")
T.l("d v sur d t égale zéro : il reste v sur tau égale C. La vitesse limite est C fois tau.", "$\\dfrac{dv}{dt}=0$   donc", "!$v_\\ell=C\\,\\tau$")
T.l("Sur la courbe : l'asymptote donne la vitesse limite. Ici, trois mètres par seconde.", "Asymptote :  $v_\\ell=3$ m/s")
T.l("Et tau ? On trace la tangente à l'origine. Elle coupe l'asymptote à la date tau : zéro virgule quatre seconde.", "Tangente à l'origine :  $\\tau=0{,}4$ s")
T.l("Attention, la courbe n'est pas plate à cette date. Elle ne l'est qu'après cinq tau environ.", "*La courbe n'est plate qu'après $5\\tau$.")
T.l("Pour mesurer une viscosité : on chronomètre la bille, une fois la vitesse limite atteinte. On écrit que les forces se compensent, et on tire êta.", "+Viscosité : je mesure $v_\\ell$, puis je tire $\\eta$.")
T.atoi("À toi. Un parachutiste ouvre son parachute. Il ralentit d'un coup. Pourtant, son poids n'a pas changé. Pourquoi ?", "Le frottement devient d'un coup plus grand que le poids. La somme des forces est vers le haut : il est freiné, jusqu'à une nouvelle vitesse limite, plus petite.",
       "+Le frottement dépasse le poids : il est freiné.", ecrit="Un parachutiste ouvre son parachute et ralentit. Son poids n'a pas changé : pourquoi ?")
T.resume([
    ("Un : trois forces. Le poids, la poussée d'Archimède, le frottement.", "Trois forces : $\\vec P$, $\\vec\\Pi$, $\\vec f=-k\\vec v$."),
    ("Deux : le T C I donne une équation différentielle.", "TCI :  $\\frac{dv}{dt}+\\frac v\\tau=C$ , avec $\\tau=\\frac mk$."),
    ("Trois : vitesse limite, la dérivée est nulle.", "Vitesse limite :  $v_\\ell=C\\,\\tau$."),
    ("Quatre : l'asymptote donne la vitesse limite, la tangente à l'origine donne tau.", "Courbe : asymptote → $v_\\ell$, tangente → $\\tau$."),
], "Passe aux fiches, puis à la mesure de la viscosité. À bientôt !")
