# -*- coding: utf-8 -*-
"""Dynamique, étape « outils », vidéo 2 sur 3 : questions 2 et 3 (TEC, énergie mécanique, principe de l'inertie).
Valeurs contrôlées par outils/verif_dynamique_outils.py."""
from dynamique import *

T = Tuto("dyn-outils-2", "La boîte à outils (2) : l'énergie et l'inertie", lent=True)
TUTO = T

T.section("L'objectif", "On continue la boîte à outils de la dynamique.")
objectif(T, "Où en est-on ?", [
    ("Bonjour ! On continue notre boîte à outils pour la dynamique. Tu as déjà le T C I, pour les forces, l'accélération et la durée.",
     "Déjà vu : le TCI (force, accélération, durée).", "vert"),
    ("Dans cette vidéo, deux nouveaux besoins. Trouver une vitesse, sans passer par la durée.",
     "Trouver une vitesse sans la durée :  l'énergie.", "bleu"),
    ("Et comprendre ce qui se passe quand les forces se compensent.",
     "Forces qui se compensent :  l'inertie.", "bleu"),
    ("Ces outils te serviront partout : plans inclinés, pendules, pistes circulaires.",
     "Ça servira pour : plans inclinés, pendules, pistes…", "vert"),
])

# ─── Question 2, façon 1 : TEC ─────────────────────────────────────────────
T.section("Question 2", "Façon 1 : le TEC, le plus utilisé en Terminale S2.")
page(T, garder=())
T.fait(piste(), duree=0.6)
T.dit("On retrouve notre chariot, en haut de la pente. Deuxième question : à quelle vitesse arrive-t-il en bas ?",
      ecrire("q", 40, 298, "Question 2.  À quelle vitesse arrive-t-il en bas ?", couleur="rouge", taille=34, a=0.4, d=1.6))
T.dit("On demande une vitesse, sans parler de durée. Il y a deux façons de faire. La première, la plus utilisée en Terminale S2, c'est le théorème de l'énergie cinétique, le T E C.",
      ecrire("b1", 40, 346, "Façon 1 : le théorème de l'énergie cinétique (TEC)", couleur="vert", taille=30, a=0.6, d=2.0))
gestes, GX, GY = pente(f=0.36)
P = 120
T.dit("L'énergie cinétique, c'est l'énergie de la vitesse : un demi de m v carré. Le théorème dit : entre A et B, sa variation est égale à la somme des travaux des forces. Ici, le poids et la réaction.",
      *gestes,
      ecrire("lA", 772, 366, "A", couleur="noir", taille=28, a=0.05), ecrire("lB", 1188, 600, "B", couleur="noir", taille=28, a=0.05),
      fleche("fp", GX, GY, GX, GY + P, couleur="rouge", a=0.1, epaisseur=5), ecrire("lp", GX + 10, GY + P - 30, "$\\vec P$", couleur="rouge", taille=32, a=0.14),
      fleche("fr", GX, GY, GX + P * C30 * S30, GY - P * C30 * C30, couleur="vert", a=0.1, epaisseur=5),
      ecrire("lr", GX + P * C30 * S30 + 14, GY - P * C30 * C30 - 12, "$\\vec R_N$", couleur="vert", taille=32, a=0.14),
      ecrire("b2", 40, 392, "$E_c(B)-E_c(A)=W(\\vec P)+W(\\vec R_N)$", cadre="rouge", taille=30, a=0.5))
T.dit("On prend les termes un par un. En A, il part sans vitesse. Donc E c en A est nulle.",
      ecrire("b3", 40, 456, "$E_c(A)=0$  car  $v_A=0$", taille=28, a=0.5, d=1.4))
T.dit("La réaction est perpendiculaire au déplacement. Elle ne pousse pas et ne freine pas. Son travail est nul.",
      ecrire("b4", 370, 456, "$W(\\vec R_N)=0$  car  $\\vec R_N\\perp\\vec{AB}$", couleur="vert", taille=28, a=0.5, d=1.6))
T.dit("Il reste le travail du poids. Il descend, donc ce travail est positif : m g h. h, c'est la hauteur de la descente.",
      ecrire("b5", 40, 506, "$W(\\vec P)=mgh$", couleur="rouge", taille=28, a=0.4, d=1.2),
      fleche("fh", 786, 402, 786, 616, couleur="violet", a=0.7, epaisseur=4), ecrire("lh", 758, 490, "$h$", couleur="violet", taille=32, a=0.75))
T.dit("Comment trouver h ? Regarde le triangle. Sinus alpha, c'est le côté opposé, h, sur l'hypoténuse, A B. Donc h égale A B sinus alpha : deux virgule cinq fois un demi, un mètre vingt-cinq.",
      ecrire("b6", 300, 506, "$\\sin\\alpha=\\dfrac{h}{AB}$  donc  $h=AB\\sin\\alpha$", couleur="violet", taille=28, a=0.35, d=2.0),
      ecrire("b7", 40, 556, "$h=2{,}5\\times0{,}5=1{,}25$ m", couleur="violet", taille=28, a=0.75, d=1.4))
T.dit("On remplace. Un demi de m v B carré égale m g h. La masse se simplifie. v B égale racine de deux g h, racine de vingt-cinq : cinq mètres par seconde.",
      ecrire("b8", 40, 604, "$\\frac12mv_B^2=mgh$", taille=30, a=0.12, d=1.3),
      ecrire("b9", 300, 604, "$v_B=\\sqrt{2gh}=\\sqrt{25}=5\\ \\mathrm{m/s}$", couleur="rouge", taille=30, a=0.6, d=2.0))
T.dit("On regarde le compteur, en bas de la pente : cinq mètres par seconde. C'est bon.",
      roule(0, T1, 2.4, a=0.2), apres=1.2)

# ─── Question 2, façon 2 : énergie mécanique ───────────────────────────────
T.section("Question 2", "Façon 2 : sans frottement, l'énergie mécanique se conserve.")
page(T)
T.dit("Deuxième façon : l'énergie mécanique. C'est la somme de l'énergie cinétique, liée à la vitesse, et de l'énergie potentielle, liée à la hauteur.",
      roule(T1, 0, 0.8, a=0.05),
      ecrire("c0", 40, 298, "Façon 2 : l'énergie mécanique   $E_m=E_c+E_p$", couleur="vert", taille=32, a=0.12, d=2.4),
      jauges("jg", 850, 362, h=190, a=0.6))
T.dit("En haut, en A, il est immobile. La vitesse est nulle, donc E c est nulle. Toute son énergie est de l'énergie potentielle : m g h.",
      ecrire("c1", 40, 350, "En A :  $v_A=0$,  donc  $E_c(A)=0$", taille=30, a=0.2, d=1.8),
      ecrire("c2", 100, 396, "$E_m(A)=E_p(A)=mgh$", couleur="rouge", taille=30, a=0.65, d=1.6))
T.dit("En bas, en B, la hauteur est nulle. Donc l'énergie potentielle est nulle. Toute son énergie est de l'énergie cinétique : un demi de m v B carré.",
      ecrire("c3", 40, 446, "En B :  $h=0$,  donc  $E_p(B)=0$", taille=30, a=0.2, d=1.8),
      ecrire("c4", 100, 492, "$E_m(B)=E_c(B)=\\frac12mv_B^2$", couleur="bleu", taille=30, a=0.65, d=1.6))
T.dit("Regarde les jauges pendant la descente. L'énergie potentielle se vide. L'énergie cinétique se remplit. Et la somme, en vert, ne change pas.",
      roule(0, T1, 5.0, a=0.2))
T.dit("Pourquoi ? Parce qu'il n'y a pas de frottement. L'énergie mécanique se conserve : elle est la même en A et en B.",
      ecrire("c5", 40, 540, "Sans frottement :  $E_m(A)=E_m(B)$", cadre="rouge", taille=30, a=0.35))
T.dit("Donc m g h égale un demi de m v B carré. C'est la même égalité que tout à l'heure, et le même résultat : cinq mètres par seconde.",
      ecrire("c6", 40, 606, "$mgh=\\frac12mv_B^2$   donc   $v_B=\\sqrt{2gh}=5\\ \\mathrm{m/s}$", couleur="rouge", taille=30, a=0.1, d=2.6))
T.dit("Retiens la différence. Le T E C marche toujours, même avec du frottement. L'égalité entre A et B, seulement sans frottement. Et aucun des deux ne donne la durée : pour la durée, c'est le T C I.")

# ─── Question 3 : inertie ──────────────────────────────────────────────────
T.section("Question 3", "Pas besoin de force pour garder sa vitesse.")
question(T, 3, "Rien ne le pousse : pourquoi continue-t-il ?", "Troisième question. Sur le sol lisse, rien ne pousse le chariot. Alors, pourquoi continue-t-il ?")
T.dit("Refaisons le bilan. Le poids, vers le bas. La réaction, vers le haut. Elles se compensent.",
      poly("sol", [(800, 540), (1230, 540), (1230, 554), (800, 554)], bord=[(800, 540), (1230, 540)]),
      chariot("gp", 960, 540, w=130, h=90, a=0.05),
      fleche("fp", 960, 492, 960, 612, couleur="rouge", a=0.3, epaisseur=5), ecrire("lp", 972, 580, "$\\vec P$", couleur="rouge", taille=34, a=0.35),
      fleche("fr", 960, 492, 960, 372, couleur="vert", a=0.55, epaisseur=5), ecrire("lr", 974, 362, "$\\vec R_N$", couleur="vert", taille=34, a=0.6),
      ecrire("d1", 40, 360, "$\\vec P+\\vec R_N=\\vec 0$", taille=34, a=0.75, d=1.0))
T.dit("Rien ne le pousse, c'est vrai. Mais rien ne le freine non plus. Il garde donc la même vitesse, en ligne droite.",
      fleche("fv", 1040, 495, 1160, 495, couleur="violet", a=0.55, epaisseur=5), ecrire("lv", 1090, 448, "$\\vec v$", couleur="violet", taille=34, a=0.6),
      ecrire("d2", 40, 420, "Rien ne pousse, mais rien ne freine.", taille=32, a=0.3, d=1.6))
T.dit("C'est le principe de l'inertie. Forces compensées : repos, ou vitesse constante en ligne droite.",
      ecrire("d3", 40, 480, "Principe de l'inertie :  $\\sum\\vec F=\\vec 0$  ⟺  $\\vec v$ constant", cadre="rouge", taille=30, a=0.15))
T.dit("Regarde le compteur : cinq mètres par seconde, et ça ne change pas jusqu'au point C.",
      roule(T1, T2 - 0.004, 3.2, a=0.2),
      ecrire("d4", 40, 560, "$v_C=5\\ \\mathrm{m/s}$", couleur="vert", taille=34, a=0.7, d=1.0))

resume(T, [
    ("Un : si on demande une vitesse ou une distance, sans durée, je prends le T E C.", "Une vitesse ou une distance, sans durée : le TEC."),
    ("Deux : sans frottement, je peux aussi prendre l'énergie mécanique.", "Sans frottement : l'énergie mécanique marche aussi."),
    ("Trois : la réaction est perpendiculaire au déplacement, son travail est nul. Le travail du poids, en descente, est m g h.", "$W(\\vec R_N)=0$   et, en descente,   $W(\\vec P)=mgh$."),
    ("Quatre : si les forces se compensent, la vitesse ne change pas. C'est le principe de l'inertie.", "Forces compensées : vitesse constante, en ligne droite."),
], "Dans la troisième vidéo, notre chariot va en heurter un autre. Et on apprendra à choisir le bon outil. À tout de suite !")
