# -*- coding: utf-8 -*-
"""Dynamique, étape « circulaires-1 ». Valeurs contrôlées par outils/verif_dynamique_suite.py."""
from cours import *

T = TUTO = Lecon("dyn-circulaires-1", "Pendule et pistes circulaires")
T.objectif([
    ("Bonjour ! Aujourd'hui, l'objet tourne : une boule au bout d'un fil, un solide dans une piste creuse.", "Un objet qui se déplace sur un arc de cercle."),
    ("On te demandera presque toujours deux choses. D'abord sa vitesse. Ensuite la force qui le tient sur le cercle : la tension du fil, ou la réaction de la piste.", "Deux questions : sa vitesse, puis la force qui le tient."),
    ("Et la réponse est toujours dans cet ordre : T E C pour la vitesse, puis T C I pour la force.", "!TEC pour la vitesse, puis TCI pour la force"),
])
# pendule simulé
OX, OY, LG = 820, 100, 400
def pend(th): return (OX + LG * sin(th), OY + LG * cos(th))
def swing(d, th0=rad(-60), n=160):
    th, w, pts, dt = th0, 0.0, [], d / 4000
    for i in range(4001):
        if i % (4000 // n) == 0: pts.append(pend(th))
        w -= 11.1 * sin(th) * dt; th += w * dt
    return pts
T.page("La base de Frenet", "Sur une ligne droite, les axes ne bougent pas. Sur un cercle, la direction change sans arrêt. Alors on prend deux axes qui suivent l'objet.", fig="circ-frenet", w=420, fx=800,
       section="Le repère", note="$a_n$ dit que la direction change : sur un cercle, elle n'est jamais nulle tant que ça avance.")
T.l("Tau, tangent au cercle, dans le sens du mouvement. Et n, toujours dirigé vers le centre.", "$\\vec\\tau$ : tangent, dans le sens du mouvement", "$\\vec n$ : toujours vers le centre")
T.l("L'accélération a deux morceaux. Le long de tau : d v sur d t. Elle dit si la valeur de la vitesse change.", "$a_\\tau=\\dfrac{dv}{dt}$     la valeur change")
T.l("Le long de n : v carré sur R. Elle dit que la direction change.", "!$a_n=\\dfrac{v^2}{R}$", "    la direction change")
T.l("Attention : l'accélération change tout le temps. Donc v égale a t plus v zéro, c'est interdit ici.", "*Interdit ici : $v=at+v_0$ et $v^2-v_0^2=2ax$")

T.section("Le pendule", "La tension est toujours perpendiculaire à la trajectoire : elle ne travaille pas.")
T.fait(efface(), duree=0.6)
T.dit("Regarde ce pendule. On l'écarte de soixante degrés, et on le lâche.", mobile("p", "balle", *pend(rad(-60)), r=22, ancre=[OX, OY]), trait("pl", OX - 90, OY, OX + 90, OY, couleur="noir", epaisseur=5),
      ecrire("ti", 40, 82, "Le pendule simple", couleur="rouge", taille=36))
T.fait(suit("p", swing(5.6), 5.6, trace="gris", tirets=True), duree=5.8)
T.page("Le pendule simple", "Où va-t-il le plus vite ? En bas. Calculons sa vitesse et la tension du fil. Masse : cent grammes. Fil : quatre-vingt-dix centimètres.", fig="circ-pendule", w=400, hmax=400, fx=840)
T.l("La vitesse, avec le T E C, de A à B. Il part sans vitesse.", "TEC :  $\\frac12mv_B^2-0=W(\\vec P)+W(\\vec T)$")
T.l("La tension est perpendiculaire à la trajectoire : son travail est nul. Le poids fait descendre la boule : son travail est m g h.", "$W(\\vec T)=0$     $W(\\vec P)=mgh$")
T.l("D'où vient h ? En bas, la boule est à une distance L sous le point O. Au départ, elle est à L cosinus soixante degrés. La différence, c'est h.", "$h=L-L\\cos60^\\circ=0{,}45$ m", g=())
T.l("v carré égale deux g h, soit neuf. La vitesse est de trois mètres par seconde.", "$v_B^2=2gh=9$,   $v_B=3$ m/s")
T.l("Maintenant la tension, avec le T C I, projeté sur n, vers le haut. La tension moins le poids égale m v carré sur L.", "TCI sur $\\vec n$ :  $T-mg=m\\dfrac{v_B^2}{L}$")
T.l("Un newton de poids, plus un newton pour tourner : la tension vaut deux newtons. Deux fois le poids.", "!$T=1+1=2$ N")
T.l("Le piège : écrire que la tension est égale au poids en bas. Le fil doit porter la boule, et la faire tourner.", "*Piège : écrire $T=mg$ en bas.")

T.page("La piste creuse", "Deuxième cas : un solide descend un quart de cercle, sans frottement. Même méthode.", fig="circ-quart", w=420, hmax=350, fx=820, section="La piste", note="Regarde toujours d'où part l'angle avant d'écrire la hauteur.")
T.l("Mais attention : ici, l'angle part de l'horizontale. La hauteur descendue est R sinus thêta. Pour le pendule, c'était un cosinus.", "Ici l'angle part de l'horizontale :", "$h=R\\sin\\theta$")
T.l("T E C : v carré égale deux g R sinus thêta.", "TEC :  $v^2=2gR\\sin\\theta$")
T.l("T C I sur n : la réaction moins m g sinus thêta égale m v carré sur R. On remplace v carré.", "TCI :  $R_N-mg\\sin\\theta=m\\dfrac{v^2}{R}$")
T.l("La réaction vaut trois m g sinus thêta. En bas : trois fois le poids.", "!$R_N=3mg\\sin\\theta$", "En bas :  $R_N=3mg$")
T.l("Et s'il y a un frottement constant ? On utilise le T E C avec son travail : moins f, fois la longueur de l'arc. Pas la hauteur, pas la corde : l'arc.", "+Frottement :  $W(\\vec f)=-f\\times$ longueur de l'arc")
T.atoi("À toi. Une voiture tourne dans un rond-point à vitesse constante. Son accélération est-elle nulle ?", "Non. La valeur de la vitesse ne change pas, mais sa direction change. L'accélération est dirigée vers le centre.", "+Non : $a_n=\\dfrac{v^2}{R}$, vers le centre.",
       ecrit="Une voiture tourne à vitesse constante. Son accélération est-elle nulle ?")
T.resume([
    ("Un : sur un cercle, T E C pour la vitesse, puis T C I sur n pour la force.", "TEC pour la vitesse, puis TCI sur $\\vec n$ pour la force."),
    ("Deux : n est toujours dirigé vers le centre, et l'accélération normale est v carré sur R.", "$\\vec n$ vers le centre, $a_n=v^2/R$."),
    ("Trois : je regarde d'où part l'angle avant d'écrire la hauteur.", "D'où part l'angle ? Puis j'écris $h$."),
    ("Quatre : la tension et la réaction normale ne travaillent pas.", "$W(\\vec T)=0$ et $W(\\vec R_N)=0$."),
    ("Cinq : pour le frottement, je prends la longueur de l'arc.", "$W(\\vec f)=-f\\times$ arc."),
], "Passe aux fiches, puis à l'exercice de la balançoire. À bientôt !")
