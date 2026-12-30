# -*- coding: utf-8 -*-
"""Dynamique, mouvements rectilignes, en UNE vidéo : la rampe (vitesse, puis durée), et la même formule pour toutes les autres situations.
Demande d'Alseny (30/12/2026) : ne rien répéter, couvrir tout le sujet. Valeurs : outils/verif_dynamique_suite.py."""
from prof import *
from tuto import _g

T = TUTO = Cours("dyn-mouvements-rectilignes", "Les mouvements rectilignes")
s = lambda d=0.7, **k: regle("s", d, **k)
z = lambda d=0.7, **k: regle("z", d, **k)
R = r"\textcolor{#0a7441}{\vec R_N}"; P = r"\textcolor{#bd1f2b}{\vec P}"; F = r"\textcolor{#b15c00}{\vec f}"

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
T.dit([efface(["E", "b1", "b2", "w4", "p3", "h2", "r1", "r5", "n1"])], "Deuxième question, le temps. Les forces, on les a déjà. Ce qui manque, c'est l'accélération : ce que la vitesse gagne chaque seconde. Et ça, c'est le théorème du centre d'inertie. ",
      [formule("a2", 40, 100, P + "+" + R + "+" + F + r"=m\,\vec a", taille=36)], "La somme des forces égale m, fois a.")
T.dit("Ce sont des flèches, dans ", [efface(["s"], d=0.4), zoom("z", ang=30, P=1, R=1, f=1)], "trois directions. Alors on regarde ce que chacune vaut le long de la rampe, sur ", [z(ax=1)], "O x, dans le sens du mouvement, et perpendiculairement, sur ", [z(ay=1)], "O y. ",
      "La réaction est toute sur O y. Le frottement est tout sur O x, à contresens. Seul le poids est sur les deux : il faut ", [z(R=.12, f=.12, dX=1, dY=1, cX=1, cY=1, prol=1)], "le couper en deux.")
T.dit("Où est alpha, ici ? ", [z(0.3, cX=0, cY=0, dX=0, dY=0), z(1.3, ang=0)], "Je couche la rampe : le poids et l'axe O y sont alignés. Je la relève de ", [z(2.0, ang=30, alpha=1)], "trente degrés : l'axe tourne avec elle, le poids reste vertical. L'écart entre les deux, c'est alpha. ",
      "Le côté qui touche l'angle, c'est ", [z(dY=1, cY=1, nY=1)], "le cosinus. Le côté en face, le long de la rampe, c'est ", [z(dX=1, cX=1, nX=1)], "le sinus.")
T.dit("Sur O x, on lit donc : ", [formule("l1", 40, 190, r"\text{sur }Ox:\quad mg\sin\alpha-f=ma", taille=33)], "m g sinus alpha, moins f, égale m a. Et sur O y, la caisse ne décolle pas, donc rien ne reste : ", [formule("l4", 40, 245, r"\text{sur }Oy:\quad R_N-mg\cos\alpha=0", taille=33, couleur="vert")],
      "R N égale m g cosinus alpha. Je divise la première par m : ", [formule("l2", 40, 320, r"a=g\sin\alpha-\dfrac fm", taille=37, cadre="rouge")], "a égale g sinus alpha, moins f sur m. C'est la parenthèse de tout à l'heure ! ",
      "Cinq moins deux, ", [formule("l3", 410, 344, r"=3\ \text{m/s}^2", couleur="rouge", taille=35)], "trois.")
T.dit("Chaque seconde, elle gagne trois mètres par seconde. Partie de zéro, elle arrive à six. Il lui a donc fallu ", [formule("t1", 40, 450, r"v_B=a\,t\quad\Rightarrow\quad t=\dfrac63=2\ \text{s}", taille=36)], "deux secondes.", apres=1.0)

T.section("Vers le haut", "Le frottement est toujours contre le mouvement.")
T.dit("Garde bien cette formule : elle va tout nous donner. ", [efface(["a2", "l1", "l4", "l3", "t1", "l2"], d=0.5), formule("G", 40, 88, r"\text{descendre : }\quad a=\htmlClass{gs}{g\sin\alpha}-\dfrac fm", taille=31)],
      "Première transformation : ", [z(0.6, cX=1, cY=0, dX=0, dY=0, nY=0, nX=0, alpha=0, prol=0, ay=.3, R=.2, f=1, v=1, vs=-1)], "je lance la caisse vers le haut. Le poids ne change pas. Mais le frottement ? Il est toujours contre le mouvement, donc ", [z(1.0, fs=-1)],
      "il se retourne, vers le bas de la pente. Et mon axe ? Toujours dans le sens du mouvement : ", [z(1.0, axs=-1, nX=1)], "je le tourne vers le haut. Du coup, le poids et le frottement sont tous les deux à contresens de l'axe : ", [formule("G1", 40, 178, r"\text{monter : }\quad a=-\left(g\sin\alpha+\dfrac fm\right)", taille=31, couleur="orange")], "deux signes moins. Les deux freinent ensemble.")
T.dit("Elle ralentit, elle s'arrête. Et après ? Si m g sinus alpha est plus grand que le frottement, elle redescend, ", [z(1.0, fs=1, vs=1, axs=1)], "l'axe et le frottement se retournent encore, et on retrouve la première formule. Donc deux trajets, deux accélérations : c'est là que beaucoup se trompent.", apres=0.9)

T.section("Sur un sol plat", "α = 0 : le sinus vaut zéro, il ne reste que le frottement.")
T.dit("Deuxième transformation : ", [z(1.6, ang=0, ax=1, ay=.3, cX=0, nX=0, v=1)], "je couche la rampe. Sol plat, alpha vaut zéro, sinus alpha aussi. ", [barre("b3", "G", "gs")], "Le poids ne tire plus vers l'avant. Il reste ", [formule("G2", 40, 268, r"\text{sol plat : }\quad a=-\dfrac fm", taille=31, couleur="violet")],
      "moins f sur m : la caisse freine.")
xs = lambda t: (110 + 100 * (6 * t - t * t), 600)
T.dit("Reprenons notre caisse. ", [efface(["z"], d=0.4), trait("sol", 60, 601, 1240, 601, couleur="noir", epaisseur=4), _g("mobile", 0, 0.4, id="m", x=110, y=600, forme="caisse", w=74, h=48, couleur="bleu")],
      "Elle arrive en bas à six mètres par seconde, et elle continue sur du plat, avec le même frottement. Quatre sur deux : elle perd ", [formule("q1", 400, 279, r"=-2\ \text{m/s}^2", taille=31, couleur="violet")], "deux mètres par seconde, chaque seconde. ",
      [_g("suit", 0, 3.0, id="m", pts=echant(xs, 0, 3))], "Donc elle s'arrête en trois secondes. ", "Et la distance ? Pas de temps dans la question, énergie cinétique : tout ce qu'elle avait, le frottement l'a pris.",
      [formule("q2", 640, 420, r"0-\tfrac12mv^2=-f\,d\ \Rightarrow\ d=\dfrac{36}{4}=9\ \text{m}", taille=32)], " On trouve neuf mètres.", apres=0.9)

T.section("On tire avec une corde", "Une force de travers : on la coupe en deux, comme le poids.")
T.dit("Et si on tire la caisse avec une corde ? ", [efface(["sol", "m", "q1", "q2", "b3"], d=0.4), zoom("z", ang=0, P=1, R=1, f=1, ax=.6, ay=.6, F=1)], "La corde est de travers. On sait quoi faire : on la coupe en deux. ", [z(Fd=1)], "Un morceau vers l'avant, avec le cosinus. Un morceau vers le haut, avec le sinus. ",
      "Vers l'avant : ", [formule("G3", 40, 358, r"\text{corde : }\quad a=\dfrac{F\cos\theta-f}{m}", taille=31, couleur="bleu")], "F cosinus thêta, moins f, sur m. Et vers le haut, la corde soulève un peu la caisse : le sol a moins à porter. Donc la réaction ",
      [formule("G3b", 110, 446, r"R_N=mg-F\sin\theta\quad(\text{et pas }mg)", taille=28, couleur="vert")], "n'est plus égale à m g.", apres=0.9)

T.section("La chute libre", "α = 90° : le sinus vaut 1, et plus rien ne touche l'objet.")
T.dit("Dernière transformation. ", [z(0.5, F=0, Fd=0, ay=0, R=0, f=0), z(0.1, v=0)], "Je redresse la rampe, ", [z(2.2, ang=90, ax=1)], "de plus en plus, jusqu'à la verticale. Le sinus vaut un. Et la caisse ne touche plus rien : ", [z(0.6, sol=0)],
      "plus de réaction, plus de frottement. Il ne reste que le poids. C'est ça, une chute libre, et ", [formule("G4", 40, 510, r"\text{chute libre : }\quad a=g", taille=33, couleur="rouge", cadre="rouge")], "a égale g. La masse a disparu : lourd ou léger, tout tombe pareil.")
yb = lambda t: (1000, 560 - 115 * (2 * t - t * t / 1.0) * 3.2)
T.dit("Et si je lance une balle vers le haut ? ", [efface(["z"], d=0.4), trait("so2", 860, 575, 1150, 575, couleur="noir", epaisseur=4), _g("mobile", 0, 0.3, id="ba", x=1000, y=560, forme="balle", r=15, couleur="rouge")],
      [_g("suit", 0, 2.8, id="ba", pts=echant(yb, 0, 2), trace="gris", tirets=True)], "Elle monte, elle s'arrête, elle retombe. Mais la force, elle, n'a jamais changé : toujours le poids, vers le bas. Donc une seule accélération, du début à la fin. Même au sommet, où la vitesse est nulle, l'accélération vaut encore g.", apres=1.0)

T.section("À retenir", "On ne retient pas cinq formules : on en retrouve cinq avec la même méthode.")
T.dit([efface(["so2", "ba"], d=0.4)], "Regarde ce tableau : ", "cinq situations, et une seule méthode. Je cherche les forces. Je mets l'axe dans le sens du mouvement. Je coupe en deux ce qui est de travers. ",
      [ecrire("k1", 720, 190, "1.  Les forces", taille=36), ecrire("k2", 720, 250, "2.  L'axe, dans le sens du mouvement", taille=36), ecrire("k3", 720, 310, "3.  Couper ce qui est de travers", taille=36)],
      "Et pour finir : s'il y a du temps dans la question, ", [ecrire("k4", 720, 400, "Du temps ?  → accélération", couleur="vert", taille=36)], "je passe par l'accélération. Sinon, ", [ecrire("k5", 720, 460, "Pas de temps ?  → énergie cinétique", couleur="vert", taille=36)], "par l'énergie cinétique. ",
      "À toi de jouer avec le skieur : une pente, puis du plat. À bientôt !")
