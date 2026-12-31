# -*- coding: utf-8 -*-
"""Dynamique, mouvements rectilignes, en UNE vidéo : la rampe (vitesse, puis durée), et la même formule pour toutes les autres situations.
Demande d'Alseny (30/12/2026) : ne rien répéter, couvrir tout le sujet. Valeurs : outils/verif_dynamique_suite.py."""
from prof import *
from tuto import _g

T = TUTO = Cours("dyn-mouvements-rectilignes", "Les mouvements rectilignes")
s = lambda d=0.7, **k: regle("s", d, **k)
z = lambda d=0.7, **k: regle("z", d, **k)
R = r"\textcolor{#0a7441}{\vec R_N}"; P = r"\textcolor{#bd1f2b}{\vec P}"; F = r"\textcolor{#b15c00}{\vec f}"

OX = r"\text{sur }Ox:\quad "; OY = r"\text{sur }Oy:\quad "
T.section("Le problème", "Une situation comprise à fond, puis on la transforme.")
T.montre(0.4, pente("s", x=0))
T.dit("Bonjour ! Un mouvement rectiligne, c'est un mouvement en ligne droite. Sur une pente, sur un sol plat, ou en chute libre. On va en comprendre un seul à fond, celui-ci, ", [s(2.0, lineaire=True, t=2)],
      "et tu verras que tous les autres en sortent.")
T.dit([s(0.4, t=0)], "Une caisse de ", [s(masse=1)], "deux kilos part sans vitesse du haut d'une rampe de ", [s(lon=1)], "six mètres, inclinée de ", [s(ang=1)], "trente degrés. La rampe frotte, avec une force de ",
      [ecrire("d1", 40, 100, "frottement :  $f=4$ N", couleur="orange", taille=34)], "quatre newtons. Deux questions : ", [ecrire("d2", 40, 160, "Quelle vitesse en bas ? Combien de temps ?", couleur="rouge", taille=36)],
      "avec quelle vitesse arrive-t-elle en bas, et au bout de combien de temps ?")
T.dit([s(0.7, x=2.6, masse=0, lon=0)], "D'abord, les forces. Qu'est-ce qui attire la caisse ? La Terre : c'est ", [s(P=1)], "le poids, toujours vertical. Qu'est-ce qui la touche ? La rampe. Elle la soutient, perpendiculairement : c'est ",
      [s(R=1)], "la réaction normale. Et elle frotte, ", [s(f=1)], "toujours contre le mouvement.", apres=0.9)

T.section("La vitesse", "Pas de temps dans la question : théorème de l'énergie cinétique.")
T.question("Question 1 : quelle vitesse en bas de la rampe ?")
T.dit("Première question, la vitesse. On connaît une distance, et on ne parle pas de temps. On prend donc le théorème de l'énergie cinétique : ce que la caisse gagne en énergie de mouvement, ",
      [efface(["d1", "d2"], d=0.4), formule("E", 40, 100, r"\tfrac12mv_B^2-\htmlClass{va}{\tfrac12mv_A^2}=\htmlClass{wp}{W(" + P + r")}+\htmlClass{wr}{W(" + R + r")}+\htmlClass{wf}{W(" + F + ")}", taille=33, d=1.6)],
      "c'est le total des travaux des forces. Prenons chaque morceau.")
T.dit([surligne("E", "va")], "Au départ, elle est immobile : ", [barre("b1", "E", "va"), surligne("E", "va", off=True)], "zéro. ", [surligne("E", "wr"), s(P=.12, f=.12, dep=1)],
      "La réaction est perpendiculaire au déplacement : elle n'aide pas, et elle ne freine pas. ", [barre("b2", "E", "wr"), surligne("E", "wr", off=True)], "Son travail est nul. ",
      [surligne("E", "wf"), s(R=.12, f=1)], "Le frottement, lui, est juste à l'opposé du déplacement. Il prend de l'énergie : ", [formule("w4", 40, 200, r"W(" + F + r")=-f\times AB", taille=34), surligne("E", "wf", off=True)], "moins f, fois A B.")
T.dit([surligne("E", "wp"), s(f=.12, P=1, dep=0)], "Reste le poids, qui est de travers. Son travail ne dépend que du départ et de l'arrivée. Alors, au lieu de la rampe, ", [s(1.0, P=0, R=0, f=0, x=0, ch1=1)], "je vais d'abord à l'horizontale : le poids est perpendiculaire, ça ne compte pas. Puis ",
      [s(1.0, ch2=1, hC=1)], "tout droit vers le bas, d'une hauteur h. Là, le poids travaille à plein : ", [formule("p3", 40, 262, r"W(" + P + r")=mg\,h", taille=34), surligne("E", "wp", off=True)], "m g, fois h.")
T.dit("Et h, on ne nous l'a pas donnée. Mais il y a ", [s(0.7, ch1=0, ch2=0, hC=0, tri=1, caisse=.25, ang2=1)], "un triangle rectangle. h est ", [s(hH=1)], "en face de l'angle alpha, et A B est ", [s(hyp=1, lon=1, lon2=1)],
      "l'hypoténuse. Opposé sur hypoténuse, c'est le sinus. Donc h, c'est ", [formule("h2", 330, 262, r"\text{avec }\ h=AB\,\sin\alpha", couleur="vert", taille=32)], "A B, fois sinus alpha.")
T.dit([s(0.6, tri=0, hH=0, hyp=0, caisse=1, x=6)], "On rassemble. ", [formule("r1", 40, 340, r"\tfrac12mv_B^2=mg\,AB\,\sin\alpha-f\,AB", taille=34)], "Ce que la caisse a gagné, c'est ce que le poids a donné, moins ce que le frottement a pris. Je multiplie par deux, je divise par m, et ",
      [formule("r5", 40, 410, r"v_B^2=2\,AB\left(g\sin\alpha-\dfrac fm\right)", taille=35, cadre="rouge")], "je mets deux A B devant.")
T.dit("Maintenant seulement, les nombres. Deux fois six, douze. Dix fois un demi, cinq, moins quatre sur deux, deux : il reste trois. ", [formule("n1", 40, 552, r"v_B^2=12\times(5-2)=36\qquad \textcolor{#bd1f2b}{v_B=6\ \text{m/s}}", taille=33)],
      "Douze fois trois, trente-six. La vitesse en bas est de six mètres par seconde.", apres=0.9)

T.section("Le temps", "Le temps apparaît : il faut l'accélération, donc le théorème du centre d'inertie.")
T.question("Question 2 : en combien de temps ? D'abord, l'accélération")
T.dit([efface(["E", "b1", "b2", "w4", "p3", "h2", "r1", "r5", "n1"])], "Deuxième question, le temps. Les forces, on les a déjà. Ce qui manque, c'est l'accélération : ce que la vitesse gagne chaque seconde. Et ça, c'est le théorème du centre d'inertie. ",
      [formule("a2", 40, 100, P + "+" + R + "+" + F + r"=m\,\vec a", taille=36)], "La somme des forces égale m, fois a.")
T.dit("Ce sont des flèches, dans ", [efface(["s"], d=0.4), zoom("z", ang=30, P=1, R=1, f=1)], "trois directions. Alors on regarde ce que chacune vaut le long de la rampe, sur ", [z(ax=1)], "O x, dans le sens du mouvement, et perpendiculairement, sur ", [z(ay=1)], "O y. ",
      "La réaction est toute sur O y. Le frottement est tout sur O x, à contresens. Seul le poids est sur les deux : il faut ", [z(R=.12, f=.12, dX=1, dY=1, cX=1, cY=1, prol=1)], "le couper en deux.")
T.dit("Où est alpha, ici ? ", [z(0.3, cX=0, cY=0, dX=0, dY=0), z(1.3, ang=0)], "Je couche la rampe : le poids et l'axe O y sont alignés. Je la relève de ", [z(2.0, ang=30, alpha=1)], "trente degrés : l'axe tourne avec elle, le poids reste vertical. L'écart entre les deux, c'est alpha. ",
      "Le côté qui touche l'angle, c'est ", [z(dY=1, cY=1, nY=1)], "le cosinus. Le côté en face, le long de la rampe, c'est ", [z(dX=1, cX=1, nX=1)], "le sinus.")
T.dit("On projette donc cette égalité, force par force, dans le même ordre. Sur O x : ", [formule("l1", 40, 165, OX + r"mg\sin\alpha+0-f=ma", taille=33)], "le poids donne m g sinus alpha, la réaction donne zéro, le frottement donne moins f. Et sur O y : ",
      [formule("l4", 40, 222, OY + r"-mg\cos\alpha+R_N+0=0", taille=33, couleur="vert")], "le poids donne moins m g cosinus alpha, la réaction donne R N, le frottement zéro. Et le total est nul, car la caisse ne décolle pas de la rampe.")
T.dit("La première ligne donne l'accélération. Je divise par m : ", [formule("l2", 40, 292, r"a=g\sin\alpha-\dfrac fm", taille=35, cadre="rouge")], "a égale g sinus alpha, moins f sur m. Cinq moins deux, ", [formule("l3", 385, 312, r"=3\ \text{m/s}^2", couleur="rouge", taille=33)],
      "trois mètres par seconde au carré.", apres=0.9)

T.section("Deux formules utiles", "Elles relient l'accélération à la vitesse, au temps et à la distance.")
T.question("Question 2 : en combien de temps ?")
T.dit([efface(["z", "a2", "l1", "l4", "l2", "l3"], d=0.5), pente("s", x=6, lon=1), formule("l5", 40, 335, r"a=3\ \text{m/s}^2", couleur="rouge", taille=33)], "On a l'accélération, on veut le temps. Il nous faut un lien entre les deux. Et là, il y a deux formules à connaître, quand l'accélération est constante. La première : l'accélération, c'est ce que la vitesse gagne, divisé par le temps qu'il a fallu. ",
      [formule("u1", 40, 95, r"a=\dfrac{\Delta v}{\Delta t}", taille=34, cadre="vert"), ecrire("u1t", 240, 118, "avec le temps", couleur="vert", taille=30)], "Delta v, sur delta t.")
T.dit("La deuxième sert quand on ne parle pas de temps, mais d'une distance d : ", [formule("u2", 40, 208, r"a=\dfrac{\Delta(v^2)}{2\,d}", taille=34, cadre="vert"), ecrire("u2t", 285, 230, "avec la distance", couleur="vert", taille=30)],
      "a égale delta de v carré, sur deux fois la distance. Attention : c'est v carré à l'arrivée, moins v carré au départ. D'où vient-elle ? Du théorème de l'énergie cinétique : ", [formule("u3", 480, 160, r"\tfrac12m\,\Delta(v^2)=ma\times d", taille=28)],
      "la somme des forces, c'est m a, et son travail, c'est m a fois d. La masse s'en va, et il reste la formule.")
T.dit([efface(["u3"])], "Ici, on veut le temps, donc la première. La vitesse passe de zéro à six, avec une accélération de trois : ", [formule("t1", 40, 405, r"\Delta t=\dfrac{\Delta v}{a}=\dfrac{6-0}{3}=2\ \text{s}", taille=33, couleur="rouge")],
      "six sur trois, deux secondes. Et la deuxième confirme : ", [formule("t2", 40, 510, r"a=\dfrac{36-0}{2\times6}=3\ \text{m/s}^2", taille=30)], "trente-six, sur deux fois six, on retrouve bien trois.", apres=1.0)

T.section("Vers le haut", "Nouveau schéma, même routine : TCI, projection sur Ox, projection sur Oy.")
T.question("Lancée vers le haut : quelle accélération ?")
T.dit([efface(["s", "l5", "t1", "t2", "u1", "u1t", "u2", "u2t"], d=0.5)], "Maintenant, je change la situation : ", [zoom("z", ang=30, P=1, R=1, f=1, ax=1, ay=1, v=1, vs=-1)], "je lance la caisse vers le haut. Qu'est-ce qui change sur le schéma ? Le poids et la réaction, rien. Le frottement, lui, est toujours contre le mouvement : ",
      [z(1.0, fs=-1)], "il se retourne. Et mon axe suit toujours le mouvement : ", [z(1.0, axs=-1)], "je le tourne vers le haut.")
T.dit("Et la méthode ? Exactement la même. Théorème du centre d'inertie : ", [formule("a2", 40, 100, P + "+" + R + "+" + F + r"=m\,\vec a", taille=36)], "la somme des forces égale m a. Puis je projette. Sur O x, le poids tire vers le bas de la pente, ", [z(0.7, R=.12, f=.12, dX=1, dY=1, cX=1, cY=1, nX=1, nY=1)], "donc à contresens de l'axe : ",
      [formule("l1", 40, 172, OX + r"-mg\sin\alpha+0-f=ma", taille=33)], "moins m g sinus alpha. La réaction, zéro. Le frottement aussi est à contresens, ", [z(0.5, f=1)], "moins f.")
T.dit("Sur O y, rien n'a changé : ", [formule("l4", 40, 232, OY + r"-mg\cos\alpha+R_N+0=0", taille=33, couleur="vert")], "la caisse reste sur la rampe. Je divise la première ligne par m : ", [formule("l2", 40, 310, r"a=-\left(g\sin\alpha+\dfrac fm\right)", taille=35, cadre="rouge")],
      "deux signes moins. Le poids et le frottement freinent tous les deux, et la caisse ralentit.")
T.dit("Quand elle s'arrête, si m g sinus alpha est plus grand que le frottement, elle redescend. ", [z(1.0, fs=1, vs=1, axs=1)], "L'axe et le frottement se retournent, et on retrouve la toute première situation. Donc à l'aller et au retour, ce n'est pas la même accélération : c'est le piège classique.", apres=0.9)

T.section("Sur un sol plat", "Nouveau schéma, même routine : TCI, Ox, Oy.")
T.question("Sol plat : quelle accélération ? Où et quand s'arrête-t-elle ?")
T.dit([efface(["a2", "l1", "l4", "l2"], d=0.5)], "Deuxième changement : ", [z(1.6, ang=0, ax=1, ay=1, cX=0, cY=0, dX=0, dY=0, nX=0, nY=0, R=1, f=1, v=1)], "je couche la rampe. La caisse avance sur un sol plat, et elle freine. Quelles forces ? Les trois mêmes : ", [formule("a2", 40, 100, P + "+" + R + "+" + F + r"=m\,\vec a", taille=36)],
      "le poids, la réaction, le frottement. Même théorème du centre d'inertie.")
T.dit("Je projette. Regarde le schéma : cette fois, le poids est tout droit sur O y. Il n'y a plus rien à couper. Donc sur O x : ", [formule("l1", 40, 172, OX + r"0+0-f=ma", taille=33)], "le poids donne zéro, la réaction zéro, le frottement moins f. Et sur O y : ",
      [formule("l4", 40, 232, OY + r"-mg+R_N+0=0", taille=33, couleur="vert")], "moins m g, plus R N, égale zéro. Il reste ", [formule("l2", 40, 305, r"a=-\dfrac fm", taille=35, cadre="rouge")], "a égale moins f sur m.")
xs = lambda t: (110 + 100 * (6 * t - t * t), 640)
T.dit("Prenons notre caisse, arrivée en bas à six mètres par seconde. ", [z(0.4, v=0), trait("sol", 60, 641, 1240, 641, couleur="noir", epaisseur=4), _g("mobile", 0, 0.4, id="m", x=110, y=640, forme="caisse", w=66, h=42, couleur="bleu")],
      "Moins quatre sur deux : ", [formule("l3", 260, 325, r"=-2\ \text{m/s}^2", couleur="rouge", taille=33)], "elle perd deux mètres par seconde, chaque seconde. ", [_g("suit", 0, 3.0, id="m", pts=echant(xs, 0, 3))], "Et elle s'arrête. En combien de temps ? Il y a du temps, première formule : ",
      [formule("t1", 40, 420, r"\Delta t=\dfrac{\Delta v}{a}=\dfrac{0-6}{-2}=3\ \text{s}", taille=32)], "trois secondes. Sur quelle distance ? Deuxième formule : ", [formule("t2", 40, 512, r"d=\dfrac{\Delta(v^2)}{2\,a}=\dfrac{0-36}{2\times(-2)}=9\ \text{m}", taille=32)], "neuf mètres.", apres=0.9)

T.section("On tire avec une corde", "Nouveau schéma, une force de plus dans le TCI.")
T.question("Avec une corde : quelle accélération ? Quelle réaction ?")
T.dit([efface(["sol", "m", "t1", "t2", "a2", "l1", "l4", "l2", "l3"], d=0.4)], "Troisième changement : ", [z(0.8, F=1)], "on tire la caisse avec une corde. Il y a une force de plus, donc un terme de plus dans le théorème du centre d'inertie : ", [formule("a2", 40, 100, P + "+" + R + "+" + F + r"+\textcolor{#0b3d91}{\vec F}=m\,\vec a", taille=36)],
      "poids, réaction, frottement, et la force de la corde. Elle est de travers. On sait quoi faire : ", [z(Fd=1)], "on la coupe en deux. Vers l'avant, F cosinus thêta. Vers le haut, F sinus thêta.")
T.dit("Je projette dans l'ordre. Sur O x : ", [formule("l1", 40, 172, OX + r"0+0-f+F\cos\theta=ma", taille=33)], "zéro, zéro, moins f, plus F cosinus thêta. Sur O y : ", [formule("l4", 40, 232, OY + r"-mg+R_N+0+F\sin\theta=0", taille=33, couleur="vert")],
      "moins m g, plus R N, zéro, plus F sinus thêta. La première donne l'accélération : ", [formule("l2", 40, 305, r"a=\dfrac{F\cos\theta-f}{m}", taille=35, cadre="rouge")], "F cosinus thêta moins f, sur m. La deuxième donne la réaction : ",
      [formule("l3", 40, 425, r"R_N=mg-F\sin\theta", taille=33, couleur="vert")], "elle est plus petite que m g, parce que la corde soulève un peu la caisse.", apres=0.9)

T.section("La chute libre", "Nouveau schéma, une seule force dans le TCI.")
T.question("Chute libre : quelle accélération ?")
T.dit([efface(["a2", "l1", "l4", "l2", "l3"], d=0.4)], "Dernier changement. ", [z(0.5, F=0, Fd=0, ay=0, R=0, f=0)], "Je redresse la rampe ", [z(2.2, ang=90, ax=1)], "jusqu'à la verticale. La caisse ne touche plus rien : ", [z(0.6, sol=0)], "plus de réaction, plus de frottement. C'est une chute libre. Théorème du centre d'inertie, avec une seule force : ",
      [formule("a2", 40, 100, P + r"=m\,\vec a", taille=36)], "le poids égale m a.")
T.dit("Je projette sur l'axe, qui descend, comme le poids : ", [formule("l1", 40, 172, OX + r"mg=ma", taille=33)], "m g égale m a. La masse s'en va des deux côtés : ", [formule("l2", 40, 245, r"a=g", taille=36, cadre="rouge")], "a égale g. Lourd ou léger, tout tombe pareil.")
yb = lambda t: (1000, 560 - 368 * (2 * t - t * t))
T.dit("Et si je lance une balle vers le haut ? ", [efface(["z"], d=0.4), trait("so2", 860, 575, 1150, 575, couleur="noir", epaisseur=4), fleche("axb", 900, 560, 900, 200, couleur="gris"), ecrire("axz", 868, 200, "z", couleur="gris", taille=32), _g("mobile", 0, 0.3, id="ba", x=1000, y=560, forme="balle", r=15, couleur="rouge")],
      [_g("suit", 0, 2.8, id="ba", pts=echant(yb, 0, 2), trace="gris", tirets=True)], "Elle monte, puis elle retombe. La seule force, c'est toujours le poids. Mais cette fois mon axe monte, et le poids descend : ", [formule("t1", 40, 360, r"\text{axe vers le haut :}\quad -mg=ma\ \Rightarrow\ a=-g", taille=32)],
      "moins m g égale m a, donc a égale moins g. Et c'est vrai tout le temps : à la montée, à la descente, et même au sommet.", apres=1.0)

T.section("À retenir", "Une seule routine pour tous les mouvements rectilignes.")
def rang(k, y, nom, ox, a, coul): return [ecrire(k + "n", 40, y + 8, nom, couleur=coul, taille=32), formule(k + "o", 290, y, ox, taille=29, couleur=coul), formule(k + "a", 760, y, a, taille=29, couleur=coul)]
T.dit([efface(["so2", "ba", "axb", "axz", "a2", "l1", "l2", "t1"], d=0.4)], "On rassemble tout, et regarde bien : c'est à chaque fois la même ligne, le théorème du centre d'inertie projeté sur O x. ",
      rang("r1", 90, "descendre", r"mg\sin\alpha-f=ma", r"a=g\sin\alpha-\tfrac fm", "bleu"), "Je descends. ", rang("r2", 156, "monter", r"-mg\sin\alpha-f=ma", r"a=-\left(g\sin\alpha+\tfrac fm\right)", "orange"), "Je monte. ",
      rang("r3", 226, "sol plat", r"-f=ma", r"a=-\tfrac fm", "violet"), "Je freine sur du plat. ", rang("r4", 290, "corde", r"F\cos\theta-f=ma", r"a=\tfrac{F\cos\theta-f}{m}", "bleu"), "Je tire avec une corde. ", rang("r5", 350, "chute libre", r"mg=ma", r"a=g", "rouge"), "Je tombe.")
T.dit("N'apprends pas ces cinq résultats. Apprends la routine : ", [ecrire("k1", 40, 425, "1. Les forces  →  2. Le TCI  →  3. Projeter sur Ox, puis sur Oy  →  4. Tirer a", taille=33)], "je cherche les forces, j'écris le théorème, je projette sur O x puis sur O y, et j'en tire a. Ensuite, s'il me faut un temps, ",
      [formule("k4", 40, 505, r"a=\dfrac{\Delta v}{\Delta t}", taille=34, cadre="vert"), ecrire("k5", 240, 525, "avec le temps", couleur="vert", taille=30)], "delta v sur delta t. S'il me faut une vitesse ou une distance, ", [formule("k6", 560, 505, r"a=\dfrac{\Delta(v^2)}{2\,d}", taille=34, cadre="vert"), ecrire("k7", 810, 525, "avec la distance", couleur="vert", taille=30)],
      "delta de v carré sur deux d. À toi de jouer avec le skieur : une pente, puis du plat. À bientôt !")
