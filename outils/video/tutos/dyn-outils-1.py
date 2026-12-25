# -*- coding: utf-8 -*-
"""Dynamique, étape « outils », vidéo 1 sur 2 : le trajet d'un chariot, questions 1 à 3 (TCI, énergie mécanique, inertie).
Mêmes questions, mêmes valeurs que le cours (contrôlées par outils/verif_dynamique_outils.py)."""
import math
from tuto import *

T = Tuto("dyn-outils-1", "Le chariot (1) : la pente et le sol lisse", lent=True)
TUTO = T
T1, T2, T3, T4 = 1.0, 1.639, 3.039, 5.039      # bas de la pente, choc, sol rugueux, arrêt (secondes)
G = ("piste",)
S30, C30 = 0.5, math.sqrt(3) / 2


def question(n, texte, voix):
    T.fait(efface(garder=G), duree=0.6)
    T.dit(voix, ecrire("q", 40, 298, "Question %d.  %s" % (n, texte), couleur="rouge", taille=34, d=1.6))


# ─── L'histoire ────────────────────────────────────────────────────────────
T.section("L'histoire", "")
T.dit("Bonjour ! Voici un chariot. Il est en haut d'une pente. Regarde ce qui va lui arriver, sans rien calculer.",
      piste(a=0.1))
T.fait(roule(0, T4, 6.0), duree=6.6)
T.dit("Il descend. Il roule sur un sol lisse. Il accroche un autre chariot. Et les deux s'arrêtent sur un sol rugueux.",
      ecrire("h1", 40, 310, "1. il descend la pente", taille=32, a=0.0, d=0.9),
      ecrire("h2", 40, 358, "2. il roule sur un sol lisse", taille=32, a=0.2, d=0.9),
      ecrire("h3", 40, 406, "3. il accroche un autre chariot", taille=32, a=0.45, d=0.9),
      ecrire("h4", 40, 454, "4. ils s'arrêtent sur un sol rugueux", taille=32, a=0.72, d=0.9))
T.dit("Avec cette seule histoire, tu vas découvrir tous les outils de la dynamique. On pose cinq questions. À chaque question, un outil. Dans cette vidéo, les trois premières.",
      ecrire("h5", 40, 530, "5 questions, 5 outils.", cadre="rouge", taille=36, a=0.45))

# ─── Question 1 : TCI ──────────────────────────────────────────────────────
T.section("Question 1", "Système, référentiel, forces, loi, projection : la méthode en cinq temps.")
T.fait(roule(0, 0, 0.0), duree=0.1)
question(1, "En combien de temps descend-il ?", "Première question : en combien de temps descend-il la pente ?")
T.dit("Il va de plus en plus vite. Pour trouver la durée, il me faut son accélération. Et ce qui crée l'accélération, ce sont les forces.",
      ecrire("a1", 40, 348, "forces  →  accélération  →  durée", taille=30, a=0.3, d=1.8))
T.dit("Alors, avec méthode. Le système : le chariot. Le référentiel : terrestre, supposé galiléen.",
      ecrire("a2", 40, 394, "Système : le chariot.  Référentiel : terrestre, galiléen.", taille=28, a=0.2, d=2.4))
# gros plan : la pente, de (800, 400) à (1180, 620)
CX, CY = 960, 400 + 160 * math.tan(math.pi / 6)
GX, GY = CX + 34 * S30, CY - 34 * C30
P = 130
T.dit("Puis le bilan des forces. Qui agit à distance ? La Terre : c'est le poids, vertical, vers le bas.",
      poly("sol", [(800, 400), (1180, 619.4), (800, 619.4)], bord=[(800, 400), (1180, 619.4), (800, 619.4)], a=0.0),
      ecrire("al", 1094, 583, "$\\alpha$", couleur="noir", taille=30, a=0.05),
      chariot("gp", CX, CY, w=100, h=72, angle=30, a=0.05),
      fleche("fp", GX, GY, GX, GY + P, couleur="rouge", a=0.72, epaisseur=5),
      ecrire("lp", GX + 10, GY + P - 28, "$\\vec P$", couleur="rouge", taille=34, a=0.8))
T.dit("Qui touche le chariot ? La pente. C'est la réaction. Il n'y a pas de frottement, elle est donc perpendiculaire à la pente.",
      fleche("fr", GX, GY, GX + P * C30 * S30, GY - P * C30 * C30, couleur="vert", a=0.25, epaisseur=5),
      ecrire("lr", GX + P * C30 * S30 + 14, GY - P * C30 * C30 - 12, "$\\vec R_N$", couleur="vert", taille=34, a=0.35))
T.dit("Maintenant, la loi : la somme des forces est égale à la masse fois l'accélération. C'est le théorème du centre d'inertie, le T C I.",
      ecrire("a3", 40, 442, "TCI :  $\\vec P+\\vec R_N=m\\,\\vec a$", cadre="rouge", taille=32, a=0.15))
T.dit("On projette le long de la pente. La réaction ne tire pas le long de la pente. Une partie du poids, si : c'est m g sinus alpha.",
      fleche("fx", GX, GY, GX + P * S30 * C30, GY + P * S30 * S30, couleur="orange", a=0.7, epaisseur=5),
      ecrire("lx", GX + P * S30 * C30 + 16, GY + P * S30 * S30 - 26, "$mg\\sin\\alpha$", couleur="orange", taille=32, a=0.8),
      ecrire("a4", 40, 510, "$mg\\sin\\alpha=ma$", taille=32, a=0.85, d=1.2))
T.dit("La masse se simplifie. L'accélération vaut dix fois un demi : cinq mètres par seconde au carré.",
      ecrire("a5", 290, 510, "donc  $a=10\\times0{,}5=5\\ \\mathrm{m/s^2}$", taille=32, a=0.25, d=1.8))
T.dit("Reste la durée. Il part sans vitesse, donc la distance est égale à un demi de a t carré. Deux mètres cinquante égale deux virgule cinq t carré. Donc t égale une seconde.",
      ecrire("a6", 40, 562, "$AB=\\frac12at^2$ :", taille=32, a=0.3, d=1.0),
      ecrire("a7", 225, 562, "$2{,}5=2{,}5\\,t^2$", taille=32, a=0.52, d=1.2),
      ecrire("a8", 445, 556, "$t=1\\ \\mathrm s$", cadre="rouge", taille=32, a=0.86))
T.dit("On vérifie, au ralenti. Regarde le chronomètre : une seconde. C'est bon.",
      roule(0, T1, 2.6, a=0.25))

# ─── Question 2 : énergie mécanique ────────────────────────────────────────
T.section("Question 2", "L'énergie compare le départ et l'arrivée. Elle ne donne jamais la durée.")
question(2, "À quelle vitesse arrive-t-il en bas ?", "Deuxième question : à quelle vitesse arrive-t-il en bas ?")
T.dit("Cette fois, pas de durée, et pas de frottement. Il y a plus court : on compare le départ et l'arrivée.",
      roule(T1, 0, 0.8, a=0.1),
      ecrire("b1", 40, 350, "Pas de durée, pas de frottement : on compare départ et arrivée.", taille=28, a=0.2, d=2.4))
T.dit("En haut, il a de l'énergie parce qu'il est haut : l'énergie potentielle, m g h.",
      ecrire("b2", 40, 402, "en haut :  $E_p=mgh$", couleur="rouge", taille=32, a=0.3, d=1.4),
      jauges("jg", 850, 372, a=0.5))
T.dit("En bas, il a de l'énergie parce qu'il va vite : l'énergie cinétique, un demi de m v carré.",
      ecrire("b3", 40, 450, "en bas :  $E_c=\\frac12mv^2$", taille=32, a=0.3, d=1.4))
T.dit("Regarde les jauges pendant la descente. La rouge se vide, la bleue se remplit. La verte, la somme, ne bouge pas.",
      roule(0, T1, 4.5, a=0.25))
T.dit("Sans frottement, l'énergie mécanique se conserve. C'est le deuxième outil.",
      ecrire("b4", 40, 502, "$E_m(A)=E_m(B)$", cadre="rouge", taille=32, a=0.2),
      ecrire("b4b", 330, 508, "énergie mécanique", couleur="rouge", taille=30, a=0.6, d=0.8))
T.dit("Donc m g h égale un demi de m v carré. La masse se simplifie encore. La hauteur, c'est deux mètres cinquante fois un demi : un mètre vingt-cinq.",
      ecrire("b5", 40, 570, "$v=\\sqrt{2gh}$", taille=32, a=0.3, d=1.0),
      ecrire("b6", 215, 570, "avec $h=2{,}5\\times0{,}5=1{,}25$ m", taille=30, a=0.62, d=1.8))
T.dit("Racine de deux fois dix fois un virgule vingt-cinq, c'est racine de vingt-cinq. Il arrive à cinq mètres par seconde.",
      ecrire("b7", 40, 606, "$v=\\sqrt{25}=5\\ \\mathrm{m/s}$", couleur="vert", taille=34, a=0.4, d=1.4))

# ─── Question 3 : inertie ──────────────────────────────────────────────────
T.section("Question 3", "Pas besoin de force pour garder sa vitesse.")
question(3, "Rien ne le pousse : pourquoi continue-t-il ?", "Troisième question. Sur le sol lisse, rien ne pousse le chariot. Alors, pourquoi continue-t-il ?")
T.dit("Refaisons le bilan. Le poids, vers le bas. La réaction, vers le haut. Elles se compensent.",
      poly("sol", [(800, 540), (1230, 540), (1230, 554), (800, 554)], bord=[(800, 540), (1230, 540)]),
      chariot("gp", 960, 540, w=130, h=90, a=0.05),
      fleche("fp", 960, 492, 960, 612, couleur="rouge", a=0.3, epaisseur=5), ecrire("lp", 972, 580, "$\\vec P$", couleur="rouge", taille=34, a=0.35),
      fleche("fr", 960, 492, 960, 372, couleur="vert", a=0.55, epaisseur=5), ecrire("lr", 974, 362, "$\\vec R_N$", couleur="vert", taille=34, a=0.6),
      ecrire("c1", 40, 360, "$\\vec P+\\vec R_N=\\vec 0$", taille=34, a=0.75, d=1.0))
T.dit("Rien ne le pousse, c'est vrai. Mais rien ne le freine non plus. Il garde donc la même vitesse, en ligne droite.",
      fleche("fv", 1040, 495, 1160, 495, couleur="violet", a=0.55, epaisseur=5), ecrire("lv", 1090, 448, "$\\vec v$", couleur="violet", taille=34, a=0.6),
      ecrire("c2", 40, 420, "Rien ne pousse, mais rien ne freine.", taille=32, a=0.3, d=1.6))
T.dit("C'est le principe de l'inertie. Forces compensées : vitesse constante, en ligne droite.",
      ecrire("c3", 40, 480, "Principe de l'inertie :  $\\sum\\vec F=\\vec 0$  ⟺  $\\vec v$ constant", cadre="rouge", taille=30, a=0.15))
T.dit("Regarde le compteur : cinq mètres par seconde, et ça ne change pas jusqu'au point C.",
      roule(T1, T2 - 0.004, 3.2, a=0.2),
      ecrire("c4", 40, 560, "$v_C=5\\ \\mathrm{m/s}$", couleur="vert", taille=34, a=0.7, d=1.0))

# ─── En résumé ─────────────────────────────────────────────────────────────
T.section("En résumé", "Ce qu'il faut retenir de cette vidéo.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons.", ecrire("rz0", 40, 95, "Ce qu'il faut retenir", couleur="rouge", taille=38, d=1.0))
T.dit('Un : une durée, une accélération, une force. Je prends le T C I.',
      ecrire("rz1", 60, 175, '1. Une durée, une accélération, une force : le TCI.', taille=34, d=2.0))
T.dit("Deux : une vitesse ou une hauteur, sans frottement. Je prends l'énergie mécanique.",
      ecrire("rz2", 60, 255, "2. Une vitesse ou une hauteur, sans frottement : l'énergie mécanique.", taille=34, d=2.0))
T.dit("Trois : forces compensées, vitesse constante en ligne droite. C'est le principe de l'inertie.",
      ecrire("rz3", 60, 335, '3. Forces compensées : vitesse constante, en ligne droite.', taille=34, d=2.0))
T.dit('Et toujours la même méthode : système, référentiel, forces, loi, projection.',
      ecrire("rz4", 60, 415, '4. Méthode : système, référentiel, forces, loi, projection.', taille=34, d=2.0))
T.dit("Dans la deuxième vidéo, le chariot va en heurter un autre, puis s'arrêter. À tout de suite !")
