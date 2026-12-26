# -*- coding: utf-8 -*-
"""Dynamique, étape « solides-relies ». Valeurs contrôlées par outils/verif_dynamique_suite.py."""
from cours import *

T = TUTO = Lecon("dyn-solides-relies", "Solides reliés : fils et poulies")
T.objectif([
    ("Bonjour ! Aujourd'hui, plusieurs objets bougent ensemble : une voiture et sa remorque, ou deux masses reliées par un fil.", "Plusieurs objets qui bougent ensemble."),
    ("On cherche deux choses : leur accélération commune, et la force qui les relie. La tension du fil.", "On cherche : l'accélération, et la tension."),
    ("L'outil, c'est le T C I, écrit une fois par objet. La seule question nouvelle : quel système je choisis ?", ["+Le TCI, une fois par objet.", "*La vraie question : quel système ?"]),
])
T.choix([
    ("Je cherche la tension : je prends un seul objet. Alors la tension devient une force extérieure, et elle apparaît dans le T C I.", "la tension", "un seul objet"),
    ("Je cherche l'accélération sans la tension : je prends tous les objets ensemble. La tension est alors intérieure, et elle disparaît.", "l'accélération", "tous les objets ensemble"),
    ("Et pour une vitesse après une distance : l'ensemble, avec le T E C.", "une vitesse, après une distance", "l'ensemble, avec le TEC"),
], voix="Une force n'apparaît que si elle est extérieure au système. Donc le choix du système décide de tout.", entetes=("Je cherche", "Mon système"))
T.page("Une caisse, un fil, une masse", "Regarde ce montage. Une caisse sur une table lisse, un fil, une poulie, et une masse suspendue.", section="Regarde", note="Le fil est tendu : si l'une avance d'un mètre, l'autre descend d'un mètre.")
YT, PX, PY = 330, 1050, 314
def ca(s): return (560 + s, YT)
def ma(s): return (PX + 18, 400 + s)
T.dit("On lâche.", sol(420, 1035, YT, "tab"), trait("pied", 1020, YT, 1020, 620, couleur="noir"), mobile("pou", "balle", PX, PY + 14, "noir", r=18), mobile("c", "caisse", *ca(0), w=90, h=60, texte="1", ancre=[PX, PY - 4]),
      mobile("m", "caisse", *ma(60), couleur="vert", w=66, h=60, texte="2", ancre=[PX + 18, PY + 12]))
f = lambda t: 170 * t * t
T.fait(suit("c", echant(lambda t: ca(f(t)), 0, 1), 2.6), suit("m", echant(lambda t: ma(60 + f(t)), 0, 1), 2.6), duree=3.0)
T.dit("Les deux avancent de la même distance, en même temps. Donc elles ont la même vitesse, et la même accélération.", ecrire("r1", 60, 420, "Fil tendu : même $v$, même $a$", couleur="vert", taille=33, a=0.5))
T.dit("Et si le fil et la poulie ont une masse négligeable, la tension est la même aux deux bouts.", ecrire("r2", 60, 470, "Fil et poulie sans masse : même $T$", couleur="vert", taille=33, a=0.4))
T.page("Le calcul", "Calculons. La caisse : trois kilos. La masse suspendue : deux kilos.", fig="rel-poulie", w=440, fx=810, hmax=360, section="Le calcul", note="Un axe par objet, dans le sens de son mouvement.")
T.l("Solide un, la caisse. L'axe va vers la poulie. Une seule force sur cet axe : la tension. T égale m un a.", "Caisse :  $T=m_1a$")
T.l("Solide deux, la masse. L'axe va vers le bas. Le poids moins la tension égale m deux a.", "Masse :  $m_2g-T=m_2a$")
T.l("L'astuce : on ajoute les deux équations. Les tensions disparaissent.", "+J'ajoute :  $m_2g=(m_1+m_2)\\,a$")
T.l("a égale vingt divisé par cinq : quatre mètres par seconde au carré.", "!$a=\\dfrac{m_2g}{m_1+m_2}=4\\ \\mathrm{m/s^2}$")
T.l("Et la tension : trois fois quatre, douze newtons.", "$T=3\\times4=12$ N")
T.l("Douze, et pas vingt. Le piège, c'est d'écrire que la tension est égale au poids. Ce serait vrai si la masse ne bougeait pas.", "*Piège : écrire $T=m_2g$ (= 20 N).")
T.page("Avec une pente, et du frottement", "On remplace la table par une pente. Deux kilos de chaque côté, trente degrés, quatre newtons de frottement.", fig="rel-incline", w=480, fx=770, hmax=350, section="La pente", note="D'abord le sens du mouvement, ensuite les équations.")
T.l("Première question : dans quel sens cela part-il ? À droite, vingt newtons. À gauche, m g sinus alpha : dix newtons. L'écart dépasse le frottement. La masse deux descend.", "Sens :  $m_2g=20$ N  contre  $m_1g\\sin\\alpha=10$ N")
T.l("On écrit le T C I pour chacun.", "$T-m_1g\\sin\\alpha-f=m_1a$", "$m_2g-T=m_2a$")
T.l("On ajoute : vingt, moins dix, moins quatre, égale quatre a. a vaut un virgule cinq.", "$20-10-4=4a$", "!$a=1{,}5\\ \\mathrm{m/s^2}$")
T.l("Et la tension vaut dix-sept newtons.", "$T=m_2(g-a)=17$ N")
T.page("Et si le fil casse ?", "Le fil casse deux secondes après le départ. Que fait le solide sur la pente ?", fig="rel-incline", w=480, fx=770, hmax=350, section="Le fil casse", note="La tension disparaît. La vitesse, elle, ne change pas d'un coup.")
T.l("Il ne s'arrête pas net. Il ne redescend pas tout de suite. Il a une vitesse : trois mètres par seconde. Il continue de monter.", "*Il a encore sa vitesse : 3 m/s.")
T.l("On refait le bilan, sans la tension. L'accélération vaut moins sept.", "Sans $\\vec T$ :  $a'=-g\\sin\\alpha-\\dfrac f{m_1}=-7$")
T.l("Il monte encore de soixante-quatre centimètres, il s'arrête, puis il redescend.", "$d=\\dfrac{v^2}{2\\times7}\\approx0{,}64$ m,  puis il redescend")
T.atoi("À toi. Une voiture tire une remorque de cinq cents kilos, avec une accélération de un. Le frottement sur la remorque est de cent cinquante newtons. Quelle est la tension de la barre ?",
       "Je cherche la tension : je prends la remorque seule. T moins cent cinquante égale cinq cents. T vaut six cent cinquante newtons.", "+Remorque seule :  $T-150=500$ ,  $T=650$ N", ecrit="Remorque : 500 kg, a = 1 m/s², frottement 150 N. Tension de la barre ?")
T.resume([
    ("Un : pour la tension, un seul objet. Pour l'accélération, l'ensemble, ou j'ajoute les équations.", "Tension : un objet. Accélération : j'ajoute."),
    ("Deux : fil tendu, même accélération. Fil et poulie sans masse, même tension.", "Même $a$, même $T$ : à justifier sur la copie."),
    ("Trois : un axe par objet, dans le sens de son mouvement.", "Un axe par objet, dans le sens du mouvement."),
    ("Quatre : le fil casse, la tension devient nulle, mais la vitesse reste.", "Fil cassé : $T=0$, la vitesse reste."),
], "Passe aux fiches, puis à l'exercice guidé. À bientôt !")
