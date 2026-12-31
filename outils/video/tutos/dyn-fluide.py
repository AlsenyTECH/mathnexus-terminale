# -*- coding: utf-8 -*-
"""Dynamique, chute dans un fluide, en UNE vidéo : pourquoi la vitesse se stabilise, l'équation, la courbe, la viscosité.
Valeurs : outils/verif_dynamique_suite.py (courbe : v_l = 3 m/s, tau = 0,4 s)."""
from math import exp
from prof import *

T = TUTO = Cours("dyn-fluide", "La chute dans un fluide")
X = 1000
Pv, Av, Fv = r"\textcolor{#bd1f2b}{\vec P}", r"\textcolor{#0a7441}{\vec\Pi}", r"\textcolor{#b15c00}{\vec f}"
def tube(): return [ligne("tu", [[900, 90], [900, 560], [1100, 560], [1100, 90]], "noir", 4, 0.3), ligne("hu", [[902, 130], [902, 558], [1098, 558], [1098, 130], [902, 130]], "#d9b44a", 1, 0.3, fond="rgba(240,205,90,.28)", net=True)]
def forces(y, f): return [vec("P", X, y, 0, 130, "P", "rouge"), vec("A", X - 7, y, 0, -45, "Π", "vert", lx=-28, ly=14)] + ([vec("f", X + 7, y, 0, -f, "f", "orange", lx=26, ly=16)] if f else [])

T.section("Le problème", "Le fluide freine de plus en plus : la vitesse finit par se stabiliser.")
T.question("Pourquoi la vitesse finit-elle par ne plus changer ?")
T.montre(0.4, *tube(), mobile("b", X, 150, "balle", r=17, couleur="bleu"))
T.dit("Bonjour ! Je lâche une bille dans un tube d'huile. ", [suit("b", [[X, 150], [X, 152], [X, 158], [X, 170], [X, 188], [X, 210], [X, 235], [X, 262], [X, 290], [X, 318], [X, 346], [X, 374], [X, 402], [X, 430], [X, 458], [X, 486], [X, 514]], 3.2, )], "Elle démarre, elle accélère, et puis très vite, sa vitesse ne change plus. Pourquoi ? Dans le vide, elle accélérerait sans fin. Regardons les forces.")
T.dit("Il y en a trois. ", [suit("b", [[X, 514], [X, 250]], 0.5), vec("P", X, 250, 0, 130, "P", "rouge")], "Le poids, vers le bas. ", [vec("A", X - 7, 250, 0, -45, "Π", "vert", lx=-28, ly=14)], "La poussée d'Archimède, vers le haut : l'huile soutient un peu la bille. Elle vaut le poids de l'huile déplacée, donc on y met la masse volumique de l'huile, pas celle de la bille. ",
      [vec("f", X + 7, 250, 0, -50, "f", "orange", lx=26, ly=16)], "Et le frottement de l'huile, vers le haut, contre le mouvement. ", [formule("f1", 40, 95, Pv + r":\ mg", taille=33), formule("f2", 40, 150, Av + r":\ \rho_f\,V\,g", taille=33), formule("f3", 40, 205, Fv + r":\ k\,v", taille=33, couleur="orange"), ecrire("f3t", 220, 207, "il grandit avec la vitesse", couleur="orange", taille=30)], "Et voilà la nouveauté : il grandit avec la vitesse. Plus elle va vite, plus elle est freinée.")
T.dit("Maintenant tu peux raconter l'histoire. Au départ, la vitesse est nulle : ", [efface(["f"], d=0.3)], "pas de frottement, elle accélère. Ensuite, elle va plus vite : ", [vec("f", X + 7, 250, 0, -45, "f", "orange", lx=26, ly=16)], "le frottement grandit, elle accélère de moins en moins. ", [efface(["f"], d=0.2), vec("g", X + 7, 250, 0, -85, "f", "orange", lx=26, ly=16)],
      "Et à un moment, il a tellement grandi que les forces se compensent. Plus d'accélération : la vitesse ne change plus. C'est la vitesse limite.", apres=0.9)

T.section("L'équation", "TCI, projection sur la verticale, puis je divise par m.")
T.question("Quelle est l'équation différentielle ? La vitesse limite ?")
T.dit("Mettons cela en équation. Théorème du centre d'inertie : ", [efface(["f1", "f2", "f3", "f3t"], d=0.4), formule("a1", 40, 95, Pv + "+" + Av + "+" + Fv + r"=m\,\vec a", taille=36)], "les trois forces, égale m a. L'axe : vertical, vers le bas, dans le sens du mouvement. ", [vec("z", 1180, 200, 0, 220, "z", "gris", w=3, fl=False)], "Je projette : ",
      [formule("a2", 40, 160, r"mg-\rho_fVg-k\,v=m\,\dfrac{dv}{dt}", taille=34)], "plus m g, moins la poussée, moins k v, égale m fois a. Et j'écris a comme la dérivée de la vitesse, parce qu'ici, elle change tout le temps.")
T.dit("Je divise par m, et je mets les v du même côté : ", [formule("a3", 40, 260, r"\dfrac{dv}{dt}+\dfrac{k}{m}\,v=g\left(1-\dfrac{\rho_f}{\rho}\right)", taille=34, cadre="rouge")], "dérivée de v, plus k sur m fois v, égale une constante. C'est une équation différentielle. Au bac, on ne te demande pas de la résoudre. On te demande de la trouver, et de reconnaître deux nombres. ",
      [formule("a4", 40, 375, r"\dfrac{dv}{dt}+\dfrac{v}{\tau}=C\qquad \tau=\dfrac mk", taille=33)], "Le premier, tau, c'est m sur k : un temps, en secondes. Le second, C, c'est l'accélération au tout début, quand v vaut zéro.")
T.dit("Et la vitesse limite ? Elle ne change plus, donc sa dérivée est nulle. ", [formule("a5", 40, 480, r"\dfrac{dv}{dt}=0\ \Rightarrow\ \dfrac{v_\ell}{\tau}=C\ \Rightarrow\ v_\ell=C\,\tau", taille=33, couleur="rouge")], "Il reste v limite sur tau égale C. La vitesse limite, c'est C fois tau.", apres=0.9)

GX, GY = 690, 520
pt = lambda t: (GX + 230 * t, GY - 110 * 3 * (1 - exp(-t / .4)))
T.section("La courbe", "L'asymptote donne la vitesse limite, la tangente à l'origine donne τ.")
T.question("Sur la courbe : où lire la vitesse limite et τ ?")
T.dit([efface(d=0.5), vec("ax", GX - 15, GY, 560, 0, "t", "gris", w=3, fl=False, lx=4, ly=32), vec("ay", GX, GY + 15, 0, -430, "v", "gris", w=3, fl=False, lx=-22, ly=18), ligne("c", echant(pt, 0, 2.2), "bleu", 5, 1.8)], "Souvent, on te donne la courbe. Elle monte vite, puis elle devient plate. ", [ligne("as", [[GX, GY - 330], [GX + 520, GY - 330]], "rouge", 3, tirets=True), ecrire("t3", GX - 32, GY - 352, "3", couleur="rouge", taille=32)],
      "Le niveau où elle devient plate, c'est la vitesse limite : ", [formule("n1", 40, 95, r"v_\ell=3\ \text{m/s}", taille=35, couleur="rouge")], "trois mètres par seconde. ")
T.dit("Et tau ? Je trace la tangente au départ de la courbe. ", [ligne("ta", [[GX, GY], [GX + 230 * .46, GY - 330 * 1.15]], "vert", 4), ligne("pr", [[GX + 92, GY - 330], [GX + 92, GY]], "vert", 3, tirets=True), ecrire("t4", GX + 74, GY + 8, "0,4", couleur="vert", taille=30)], "Elle coupe la ligne du haut à une certaine date. Cette date, c'est tau : ", [formule("n2", 40, 160, r"\tau=0{,}4\ \text{s}", taille=35, couleur="vert")], "zéro virgule quatre seconde. ",
      "Le piège, c'est de lire tau là où la courbe devient plate. Elle ne l'est qu'après ", [formule("n3", 40, 225, r"5\,\tau=2\ \text{s}\ :\ \text{vitesse limite atteinte}", taille=31)], "cinq fois tau. Et l'accélération de départ, c'est la pente de cette tangente : ", [formule("n4", 40, 285, r"C=\dfrac{v_\ell}{\tau}=\dfrac{3}{0{,}4}=7{,}5\ \text{m/s}^2", taille=32)], "sept virgule cinq.", apres=1.0)

T.section("Mesurer une viscosité", "À vitesse constante, les forces se compensent.")
T.question("Quelle est la viscosité η de l'huile ?")
T.dit([efface(d=0.5)] + tube() + [mobile("b", X, 300, "balle", r=17, couleur="bleu")] + forces(300, 85), "À quoi ça sert ? À mesurer si une huile est épaisse. On dit : sa viscosité, êta. Pour une petite bille de rayon r, le frottement vaut ", [formule("v0", 40, 95, r"f=6\pi\,\eta\,r\,v", taille=35, cadre="vert")], "six pi êta r v. On chronomètre la bille entre deux traits, une fois la vitesse limite atteinte. ",
      "Vitesse constante, ligne droite : principe de l'inertie. ", [formule("v1", 40, 185, Pv + "+" + Av + "+" + Fv + r"=\vec 0", taille=36)], "La somme des forces est nulle. Je projette : ", [formule("v2", 40, 245, r"\rho Vg-\rho_fVg-6\pi\eta r\,v_\ell=0", taille=33)], "le poids, moins la poussée, moins le frottement.")
T.dit("Le volume de la bille, c'est quatre tiers de pi r au cube. Je simplifie, et j'isole êta : ", [formule("v3", 40, 315, r"\eta=\dfrac{2\,r^2g\,(\rho-\rho_f)}{9\,v_\ell}", taille=35, cadre="rouge")], "voilà la viscosité. Attention au rayon : il est au carré. Si tu oublies de convertir les millimètres en mètres, ou si tu prends le diamètre, tout est faux.", apres=1.0)

T.section("À retenir", "Au début : TCI. À la fin : principe de l'inertie.")
T.dit([efface(d=0.5)], "On résume. ", [table("t", 40, 105, [["L'équation différentielle", "TCI, avec $a=\\frac{dv}{dt}$, puis je divise par $m$"], ["La vitesse limite", "$\\frac{dv}{dt}=0$, ou forces compensées"], ["Le temps $\\tau$", "la tangente à l'origine coupe l'asymptote"], ["La viscosité", "à la vitesse limite, j'isole $\\eta$"]], entetes=["On me demande", "Je fais"], taille=31)],
      "L'équation : théorème du centre d'inertie, avec a égale dérivée de v. La vitesse limite : la dérivée est nulle, les forces se compensent. Tau : la tangente au départ. ", [ecrire("k", 40, 430, "Interdit : $v=at+v_0$. L'accélération change tout le temps.", couleur="rouge", taille=34)], "Et surtout, pas de v égale a t plus v zéro : ici, l'accélération change tout le temps. À bientôt !")
