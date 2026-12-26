# -*- coding: utf-8 -*-
"""Cinématique, étape « deux-mobiles ». Valeurs contrôlées par outils/verif_cinematique.py."""
from cours import *

T = TUTO = Lecon("cin-deux-mobiles", "Rencontres et graphiques", parcours="physique-cinematique")
T.objectif([
    ("Bonjour ! Aujourd'hui, on suit deux mobiles à la fois. Vont-ils se croiser ? Où ? Et quand ?", "Deux mobiles : se croisent-ils ? Où ? Quand ?"),
    ("Une poursuite, un dépassement, un bus à rattraper : ce sont des questions classiques.", "Pourquoi : poursuite, dépassement, bus à rattraper."),
    ("Une seule règle nouvelle : le même repère, et le même chronomètre, pour les deux. Ensuite, on écrit que les positions sont égales.", "!Même repère, même chronomètre, puis $x_1=x_2$"),
])
T.page("Rattraper le bus", "Tu cours à six mètres par seconde derrière un bus arrêté. Tu es à seize mètres de la porte quand il démarre, avec une accélération de un.", section="Le bus", note="La porte et le voyageur : même position, même date.")
YB, K0, X0 = 580, 17, 120
def vo(t): return (X0 + K0 * 6 * t, YB)
def bu(t): return (X0 + K0 * (16 + t * t / 2) + 75, YB)
T.dit("Regarde : est-ce que tu le rattrapes ?", sol(60, 1240, YB, "s"), mobile("v", "bonhomme", *vo(0), "rouge", h=70), mobile("b", "bus", *bu(0), w=150, h=78))
T.fait(suit("v", echant(vo, 0, 4), 4.4), suit("b", echant(bu, 0, 4), 4.4), duree=4.7)
T.l("Oui, tu arrives à la porte. Écrivons-le. Toi : x un égale six t. La porte : x deux égale un demi de t carré, plus seize.", "Toi :  $x_1=6t$", "La porte :  $x_2=\\frac12t^2+16$")
T.l("La rencontre : x un égale x deux. C'est une équation du second degré.", "$x_1=x_2$ :   $t^2-12t+32=0$")
T.l("Elle donne deux dates : quatre et huit secondes.", "!$t=4$ s    ou    $t=8$ s")
T.l("Pourquoi deux ? À quatre secondes, tu vas plus vite que le bus : tu le rattrapes. Si tu ne montes pas et que tu continues à courir, tu le dépasses. Et à huit secondes, c'est lui qui te redépasse.", "+4 s : tu le rattrapes.  8 s : il te redépasse.")
T.page("Et si on part de plus loin ?", "Et si tu étais à vingt mètres ? On refait l'équation.", section="Le cas limite", note="Pas de solution : pas de rencontre.")
T.l("Cette fois, le discriminant est négatif. Pas de solution : tu ne le rattrapes jamais.", "$t^2-12t+40=0$ ,   $\\Delta=-16<0$", "*Jamais rattrapé.")
T.l("De combien le rates-tu ? L'écart est le plus petit quand les vitesses sont égales. Le bus roule à six au bout de six secondes. Il te manque deux mètres.", "Écart minimal : même vitesse,  $t=6$ s", "écart $=18+20-36=2$ m")
T.l("La distance limite ? Quand le discriminant est nul. Dix-huit mètres.", "Cas limite :  $\\Delta=0$ ,  $D=18$ m")
T.page("La poursuite, sur un graphe", "Une voiture passe à vingt mètres par seconde devant un motard arrêté. Il démarre aussitôt, avec une accélération de quatre.", fig="mob-poursuite", w=500, hmax=400, fx=750, section="Le graphe", note="Même vitesse ne veut pas dire même position.")
T.l("La voiture : vingt t, une droite. Le motard : deux t carré, une parabole.", "$x_1=20t$        $x_2=2t^2$")
T.l("Elles se croisent à dix secondes, à deux cents mètres.", "$2t^2=20t$ :  $t=10$ s ,  $x=200$ m")
T.l("Le piège : croire qu'il la rattrape quand il a la même vitesse, à cinq secondes. À ce moment, au contraire, l'écart est le plus grand : cinquante mètres.", "*À $t=5$ s : même vitesse, écart maximal (50 m) !")
T.l("Donc attention à l'axe vertical du graphe. Si les courbes de position se croisent, c'est une rencontre. Si les courbes de vitesse se croisent, ils ont seulement la même vitesse.", "courbes $x(t)$ : croisement = rencontre", "courbes $v(t)$ : croisement = même vitesse")
T.page("Lire un enregistrement", "Dernière compétence : l'enregistrement, comme en travaux pratiques. Un point toutes les quarante millisecondes.", fig="mob-enregistrement", w=560, hmax=240, fx=700, section="L'enregistrement", note="Je regarde les différences entre distances successives.")
T.l("Je mesure les distances entre les points : deux, deux virgule huit, trois virgule six, quatre virgule quatre centimètres.", "2,0 ;  2,8 ;  3,6 ;  4,4 cm")
T.l("La différence est toujours la même : huit millimètres. Le mouvement est uniformément accéléré.", "différence : toujours 0,8 cm → MRUV")
T.l("L'accélération : cette différence, divisée par tau au carré. Cinq mètres par seconde au carré.", "!$a=\\dfrac{\\Delta d}{\\tau^2}=\\dfrac{0{,}008}{0{,}04^2}=5\\ \\mathrm{m/s^2}$")
T.l("N'oublie pas le carré, ni les unités : en mètres et en secondes.", "*$\\tau$ au carré, en mètres et en secondes !")
T.atoi("À toi. Une moto et une voiture sont à trois cents mètres, et roulent l'une vers l'autre, à vingt et dix mètres par seconde. Quand se croisent-elles ?", "La moto : vingt t. La voiture : trois cents moins dix t. Elles se croisent à dix secondes.", "+$20t=300-10t$ ,  $t=10$ s",
       ecrit="Face à face, à 300 m : une moto à 20 m/s, une voiture à 10 m/s. Quand se croisent-elles ?", s=8)
T.resume([
    ("Un : même repère, même chronomètre.", "Même repère, même chronomètre."),
    ("Deux : rencontre, x un égale x deux. Puis je choisis la bonne date.", "Rencontre : $x_1=x_2$. Je choisis la bonne date."),
    ("Trois : pas de solution, pas de rencontre.", "$\\Delta<0$ : pas de rencontre."),
    ("Quatre : même vitesse, l'écart est le plus grand, ou le plus petit.", "Même vitesse : écart maximal ou minimal."),
    ("Cinq : enregistrement, delta d sur tau carré.", "Enregistrement : $a=\\Delta d/\\tau^2$."),
], "Passe aux fiches, puis au bus guidé. À bientôt !")
