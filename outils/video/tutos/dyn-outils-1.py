# -*- coding: utf-8 -*-
"""Dynamique, étape « outils », vidéo 1 sur 3 : l'objectif de la partie, puis la question 1 (TCI, deux façons de trouver la durée).
Valeurs contrôlées par outils/verif_dynamique_outils.py."""
from dynamique import *

T = Tuto("dyn-outils-1", "La boîte à outils (1) : les forces et le TCI", lent=True)
TUTO = T

# ─── L'objectif ────────────────────────────────────────────────────────────
T.section("L'objectif", "Aujourd'hui, on prépare les outils. Les chapitres viennent après.")
objectif(T, "La dynamique : où va-t-on ?", [
    ("Bonjour ! On commence la dynamique. Le but : comprendre pourquoi un objet accélère, freine ou tourne. La réponse, ce sont les forces.",
     "Le but : expliquer un mouvement par les forces.", "bleu"),
    ("Dans ce chapitre, tu vas étudier des chocs, des plans inclinés, des pendules, des projectiles, et d'autres mouvements.",
     "Au programme : chocs, plans inclinés, pendules, projectiles…", "bleu"),
    ("Tous ces exercices ont l'air différents. Pourtant, on les résout toujours avec les mêmes cinq outils.",
     "Pour tout cela : 5 outils, toujours les mêmes.", "vert"),
    ("Ces vidéos te donnent ces outils. Attention : on n'étudie pas encore les chapitres. On prépare la boîte à outils.",
     "Ici, on prépare la boîte à outils.", "bleu"),
])
T.dit("À la fin des trois vidéos, tu sauras trois choses. Quels sont les outils. Quand on les utilise. Et devant une question, lequel choisir.",
      ecrire("o1", 60, 440, "✓ quels sont les outils", couleur="vert", taille=32, a=0.35, d=1.0),
      ecrire("o2", 60, 490, "✓ quand on les utilise", couleur="vert", taille=32, a=0.55, d=1.0),
      ecrire("o3", 60, 540, "✓ devant une question, lequel choisir", couleur="vert", taille=32, a=0.75, d=1.4))

# ─── L'histoire ────────────────────────────────────────────────────────────
T.section("L'histoire", "Une seule histoire, cinq questions.")
page(T, garder=())
T.dit("Comment va-t-on faire ? Avec une seule histoire : celle de ce chariot. Regarde-la d'abord, sans rien calculer.",
      piste(a=0.3))
T.fait(roule(0, T4, 6.0), duree=6.6)
T.dit("Il descend une pente. Il roule sur un sol lisse. Il accroche un autre chariot. Et les deux s'arrêtent sur un sol rugueux.",
      ecrire("h1", 40, 310, "1. il descend la pente", taille=32, a=0.0, d=0.9),
      ecrire("h2", 40, 358, "2. il roule sur un sol lisse", taille=32, a=0.24, d=0.9),
      ecrire("h3", 40, 406, "3. il accroche un autre chariot", taille=32, a=0.48, d=0.9),
      ecrire("h4", 40, 454, "4. ils s'arrêtent sur un sol rugueux", taille=32, a=0.74, d=0.9))
T.dit("On va lui poser cinq questions. Chaque question nous fera découvrir un outil. Voici la première.")

# ─── Question 1 : TCI ──────────────────────────────────────────────────────
T.section("Question 1", "Système, référentiel, forces, loi, projection : la méthode en cinq temps.")
T.fait(roule(0, 0, 0.0), duree=0.1)
question(T, 1, "En combien de temps descend-il ?", "En combien de temps descend-il la pente ?")
T.dit("Il va de plus en plus vite. Pour trouver la durée, il me faut son accélération. Et ce qui crée l'accélération, ce sont les forces. L'outil qui relie les deux, c'est le théorème du centre d'inertie, le T C I.",
      ecrire("a1", 40, 350, "forces  →  accélération  →  durée", taille=30, a=0.25, d=1.8),
      ecrire("a1b", 40, 402, "L'outil : le TCI (théorème du centre d'inertie)", couleur="rouge", taille=30, a=0.72, d=1.8))
T.fait(efface(["a1", "a1b"]), duree=0.5)
T.dit("On travaille avec méthode. Le système : le chariot. Le référentiel : terrestre, supposé galiléen.",
      ecrire("a2", 40, 346, "Système : le chariot.  Référentiel : terrestre, galiléen.", taille=28, a=0.25, d=2.4))
gestes, GX, GY = pente()
P = 130
T.dit("Le bilan des forces. Qui agit à distance ? La Terre : c'est le poids, vertical, vers le bas.",
      *gestes,
      fleche("fp", GX, GY, GX, GY + P, couleur="rouge", a=0.68, epaisseur=5),
      ecrire("lp", GX + 10, GY + P - 28, "$\\vec P$", couleur="rouge", taille=34, a=0.78))
T.dit("Qui touche le chariot ? La pente : c'est la réaction. Sans frottement, elle est perpendiculaire à la pente.",
      fleche("fr", GX, GY, GX + P * C30 * S30, GY - P * C30 * C30, couleur="vert", a=0.3, epaisseur=5),
      ecrire("lr", GX + P * C30 * S30 + 14, GY - P * C30 * C30 - 12, "$\\vec R_N$", couleur="vert", taille=34, a=0.4))
T.dit("La loi : la somme des forces est égale à la masse fois l'accélération. Poids plus réaction égale m a.",
      ecrire("a3", 40, 390, "TCI :  $\\vec P+\\vec R_N=m\\,\\vec a$", cadre="rouge", taille=32, a=0.15))
T.dit("Ce sont des vecteurs. Pour calculer, il faut projeter. Je choisis deux axes : l'axe des x, le long de la pente, dans le sens du mouvement. Et l'axe des y, perpendiculaire à la pente.",
      fleche("ax", 1140, 395, 1140 + 82 * C30, 395 + 82 * S30, couleur="noir", a=0.45, epaisseur=3),
      ecrire("lx0", 1218, 425, "$x$", couleur="noir", taille=28, a=0.5),
      fleche("ay", 1140, 395, 1140 + 82 * S30, 395 - 82 * C30, couleur="noir", a=0.78, epaisseur=3),
      ecrire("ly0", 1190, 306, "$y$", couleur="noir", taille=28, a=0.84))
T.dit("Le poids est penché par rapport à ces axes. L'angle alpha de la pente se retrouve ici, entre le poids et la perpendiculaire à la pente. Donc, le long de la pente, c'est le sinus : m g sinus alpha. Et perpendiculairement, c'est le cosinus : m g cosinus alpha.",
      ecrire("al2", GX - 28, GY + 62, "$\\alpha$", couleur="rouge", taille=24, a=0.3),
      fleche("fx", GX, GY, GX + P * S30 * C30, GY + P * S30 * S30, couleur="orange", a=0.58, epaisseur=5),
      ecrire("lx", GX + P * S30 * C30 + 16, GY + P * S30 * S30 - 22, "$mg\\sin\\alpha$", couleur="orange", taille=30, a=0.63),
      fleche("fy", GX, GY, GX - P * C30 * S30, GY + P * C30 * C30, couleur="orange", a=0.84, epaisseur=5),
      ecrire("ly", GX - P * C30 * S30 - 122, GY + P * C30 * C30 - 12, "$mg\\cos\\alpha$", couleur="orange", taille=30, a=0.9))
T.dit("Je projette sur l'axe des x. Le poids donne plus m g sinus alpha. La réaction est perpendiculaire à cet axe : elle donne zéro. Il reste : m g sinus alpha égale m a.",
      ecrire("a4", 40, 456, "sur $(Ox)$ :  $mg\\sin\\alpha+0=ma$", taille=32, a=0.3, d=2.2))
T.dit("Sur l'axe des y. Le chariot ne décolle pas et ne s'enfonce pas : pas d'accélération sur cet axe. La réaction moins m g cosinus alpha égale zéro.",
      ecrire("a5", 40, 506, "sur $(Oy)$ :  $R_N-mg\\cos\\alpha=0$", taille=32, a=0.6, d=2.0))
T.dit("L'axe des x donne l'accélération. La masse se simplifie. a égale g sinus alpha, dix fois un demi : cinq mètres par seconde au carré.",
      ecrire("a6", 40, 556, "$a=g\\sin\\alpha=10\\times0{,}5=5\\ \\mathrm{m/s^2}$", couleur="rouge", taille=32, a=0.35, d=2.2))
T.dit("Et l'axe des y donne la réaction : m g cosinus alpha, environ dix-sept virgule trois newtons. On n'en a pas besoin ici, mais on te la demandera souvent.",
      ecrire("a7", 40, 602, "$R_N=mg\\cos\\alpha\\approx17{,}3\\ \\mathrm N$", couleur="vert", taille=32, a=0.2, d=1.8))

# ─── Le temps, de deux façons ──────────────────────────────────────────────
T.section("Question 1", "Une accélération connue : deux façons de trouver la durée.")
page(T)
T.dit("On a l'accélération. Maintenant, la durée. Il y a plusieurs façons de la trouver. Je t'en montre deux.",
      ecrire("t0", 40, 296, "$a=5\\ \\mathrm{m/s^2}$ ,   $v_A=0$ ,   $AB=2{,}5$ m.   La durée, de deux façons :", couleur="rouge", taille=30, a=0.2, d=2.4))
T.dit("Première façon : la définition de l'accélération. a égale delta v sur delta t. La variation de la vitesse, divisée par la durée. Donc delta t égale delta v sur a.",
      ecrire("u0", 40, 350, "Façon 1 :  $a=\\dfrac{\\Delta v}{\\Delta t}$", couleur="vert", taille=30, a=0.2, d=1.6),
      ecrire("u1", 330, 350, "donc  $\\Delta t=\\dfrac{\\Delta v}{a}$", taille=30, a=0.78, d=1.2))
T.dit("Il me faut la vitesse en bas. J'utilise la relation sans le temps : v B carré moins v A carré égale deux a fois A B. Il part sans vitesse, donc v A est nulle. v B carré égale vingt-cinq, et v B égale cinq mètres par seconde.",
      ecrire("u2", 40, 430, "$v_B^2-v_A^2=2a\\,AB$", taille=30, a=0.25, d=1.4),
      ecrire("u3", 40, 480, "$v_B^2-0=2\\times5\\times2{,}5=25$", taille=30, a=0.62, d=1.6),
      ecrire("u4", 40, 528, "$v_B=5\\ \\mathrm{m/s}$", taille=30, a=0.86, d=0.9))
T.dit("Delta t égale cinq moins zéro, divisé par cinq : une seconde.",
      ecrire("u5", 40, 578, "$\\Delta t=\\dfrac{5-0}{5}=1\\ \\mathrm s$", couleur="rouge", taille=32, a=0.2, d=1.4))
T.dit("Deuxième façon : l'équation horaire. x égale un demi de a t carré, plus v zéro t, plus x zéro. L'origine est en A, et il part sans vitesse : les deux derniers termes sont nuls.",
      poly("sep", [(640, 352), (642, 352), (642, 632), (640, 632)], fond="#7a849c", a=0.0),
      ecrire("w0", 680, 350, "Façon 2 :  l'équation horaire", couleur="vert", taille=30, a=0.05, d=1.2),
      ecrire("w1", 680, 406, "$x=\\frac12at^2+v_0t+x_0$", taille=30, a=0.3, d=1.8),
      ecrire("w2", 680, 456, "$v_0=0$  et  $x_0=0$", taille=30, a=0.75, d=1.2))
T.dit("En bas, x égale A B : deux virgule cinq égale deux virgule cinq t carré. Donc t égale une seconde.",
      ecrire("w3", 680, 506, "$2{,}5=\\frac12\\times5\\times t^2$", taille=30, a=0.25, d=1.6),
      ecrire("w4", 680, 578, "$t=1\\ \\mathrm s$", couleur="rouge", taille=32, a=0.78, d=0.8))
T.dit("Le même résultat. Choisis celle que tu préfères. On vérifie au ralenti, regarde le chronomètre.",
      roule(0, T1, 2.8, a=0.75), apres=1.6)

resume(T, [
    ("Un : si on demande une accélération, une force ou une durée, je prends le T C I.", "Une accélération, une force, une durée : le TCI."),
    ("Deux : la méthode ne change jamais. Système, référentiel, forces, loi, projection.", "Système, référentiel, forces, loi, projection."),
    ("Trois : sur une pente, sinus le long de la pente, cosinus perpendiculairement.", "Pente :  $\\sin\\alpha$ sur $(Ox)$,  $\\cos\\alpha$ sur $(Oy)$."),
    ("Quatre : l'accélération donne ensuite la durée, avec delta v sur delta t, ou avec l'équation horaire.", "Puis la durée :  $a=\\Delta v/\\Delta t$  ou l'équation horaire."),
], "Dans la deuxième vidéo : comment trouver une vitesse, sans passer par la durée. À tout de suite !")
