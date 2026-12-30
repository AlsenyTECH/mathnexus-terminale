# -*- coding: utf-8 -*-
"""Dynamique, mouvements rectilignes : descendre une pente. Un seul problème, chaque terme questionné avant d'être écrit.
Valeurs : outils/verif_dynamique_suite.py (v = 6 m/s, a = 3 m/s², t = 2 s)."""
from prof import *

T = TUTO = Cours("dyn-rectilignes-1", "Descendre une pente (1) : la vitesse")
s = lambda d=0.7, **k: regle("s", d, **k)
z = lambda d=0.7, **k: regle("z", d, **k)
R = r"\textcolor{#0a7441}{\vec R_N}"; P = r"\textcolor{#bd1f2b}{\vec P}"; F = r"\textcolor{#b15c00}{\vec f}"

# ── Le problème ─────────────────────────────────────────────────────────
T.section("Le problème", "On ne calcule rien tant qu'on n'a pas compris la situation.")
T.montre(0.4, pente("s", x=0))
T.dit("Bonjour ! Imagine une caisse posée en haut d'une rampe, comme quand on décharge un camion. ", "On la lâche, ", [s(2.0, lineaire=True, t=2)], "et elle glisse jusqu'en bas. La question est toute simple : à quelle vitesse arrive-t-elle ?",
      [ecrire("q1", 40, 100, "À quelle vitesse arrive-t-elle en bas ?", couleur="rouge", taille=36)], apres=0.8)
T.dit([s(0.5, t=0)], "Regardons ce qu'on sait. La rampe fait ", [s(ang=1)], "trente degrés avec le sol. Entre le départ A et l'arrivée B, il y a ", [s(lon=1)], "six mètres. La caisse a une masse de ", [s(masse=1)],
      "deux kilos. Et la rampe n'est pas parfaitement lisse : elle frotte, avec une force de ", [ecrire("d4", 40, 170, "frottement :  $f=4$ N", couleur="orange", taille=34)], "quatre newtons. Dernière chose, très importante : au départ, la caisse est ",
      [ecrire("d5", 40, 225, "au départ : immobile", taille=34)], "immobile.")

# ── Le choix de l'outil ─────────────────────────────────────────────────
T.section("Choisir l'outil", "Ce que je cherche et ce que je connais décident de l'outil.")
T.dit("Avant de calculer, on réfléchit. Qu'est-ce que je cherche ? ", [ecrire("c1", 40, 310, "Je cherche : une vitesse", taille=34)], "Une vitesse. Qu'est-ce que je connais ? ", [ecrire("c2", 40, 360, "Je connais : une distance, des forces", taille=34)],
      "Une distance, et des forces. Et le temps ? ", [ecrire("c3", 40, 410, "Le temps : ni donné, ni demandé", couleur="gris", taille=34)], "Personne ne me le donne, et personne ne me le demande.")
T.dit("Or il existe un théorème qui relie justement les vitesses, les forces et la distance, sans jamais parler du temps. C'est le ", [ecrire("c4", 40, 490, "→ le théorème de l'énergie cinétique", couleur="vert", taille=38)], "théorème de l'énergie cinétique.")
T.dit([efface(["q1", "d4", "d5", "c1", "c2", "c3", "c4"])], "Que dit-il, avec des mots ? Quand une force pousse la caisse dans le sens où elle avance, elle lui donne de l'énergie. Quand une force la retient, elle lui en prend. ",
      "Ce qu'une force donne, ou ce qu'elle prend, pendant le trajet, ça s'appelle ", [ecrire("m0", 40, 110, "Travail d'une force : l'énergie qu'elle donne, ou qu'elle prend", taille=29, couleur="violet")], "son travail.")
T.dit("Et le théorème dit simplement ceci : ", [ecrire("m1", 40, 190, "l'énergie gagnée par la caisse", taille=32), ecrire("m2", 440, 190, "= le total des travaux", taille=32)], "l'énergie de mouvement que la caisse a gagnée, c'est le total de tous ces travaux. ",
      "En symboles, l'énergie de mouvement, c'est ", [formule("e1", 40, 250, r"\tfrac12\,m\,v_B^2-\htmlClass{va}{\tfrac12\,m\,v_A^2}", taille=33)], "un demi de m v carré. Celle de l'arrivée, moins celle du départ : c'est ce qu'elle a gagné. ",
      "Et de l'autre côté, on ", [formule("e2", 345, 252, r"=\ \text{somme des travaux}", taille=30)], "additionne les travaux.")

# ── Les forces ──────────────────────────────────────────────────────────
T.section("Les forces", "Qu'est-ce qui attire la caisse ? Qu'est-ce qui la touche ?")
T.dit("Pour faire ce total, il me faut la liste des forces. Je me pose toujours deux questions. ", [s(0.8, x=2.6, masse=0, lon=0, ang=1)], "Qu'est-ce qui attire la caisse, et qu'est-ce qui la touche ?")
T.dit("Ce qui l'attire, c'est la Terre. C'est le ", [s(P=1)], "poids. Attention : il est vertical, droit vers le bas, même si la rampe est penchée.")
T.dit("Ce qui la touche, c'est la rampe. Et la rampe fait deux choses. D'abord, elle empêche la caisse de s'enfoncer : elle la pousse, ", [s(R=1)], "perpendiculairement à sa surface. C'est la réaction normale. ",
      "Ensuite, elle frotte. Le frottement est ", [s(f=1)], "le long de la rampe, et toujours contre le mouvement. La caisse descend, donc lui, il est dirigé vers le haut de la rampe.")
T.dit("Il y a trois forces, donc il y aura ", [efface(["m0", "m1", "m2", "e1", "e2"], d=0.4), formule("E", 40, 100, r"\tfrac12mv_B^2-\htmlClass{va}{\tfrac12mv_A^2}=\htmlClass{wp}{W(" + P + r")}+\htmlClass{wr}{W(" + R + r")}+\htmlClass{wf}{W(" + F + ")}", taille=33, d=1.6)],
      "trois travaux dans le total. Cette ligne, beaucoup d'élèves l'écrivent, puis remplacent tout de suite par des nombres. Nous, on va prendre chaque morceau, et se demander ce qu'il vaut, et pourquoi.", apres=0.8)

# ── Chaque terme ────────────────────────────────────────────────────────
T.section("Morceau 1 : le départ", "Immobile : la vitesse est nulle, donc le terme disparaît.")
T.dit("Premier morceau : ", [surligne("E", "va")], "l'énergie au départ. On a dit que la caisse était immobile en A. Sa vitesse est nulle, donc un demi de m, fois zéro au carré : ", [barre("b1", "E", "va"), surligne("E", "va", off=True)], "ça fait zéro. Ce terme disparaît.")
T.section("Morceau 2 : la réaction", "Une force perpendiculaire au déplacement ne travaille pas.")
T.dit("Deuxième morceau : ", [surligne("E", "wr"), s(P=.12, f=.12)], "le travail de la réaction. Comment calcule-t-on un travail ? C'est ", [formule("w1", 40, 210, r"\text{travail}=\text{force}\times\text{distance}\times\cos(\text{angle})", taille=29)],
      "la force, fois la distance, fois le cosinus de l'angle entre la force et le déplacement. ")
T.dit("La caisse avance ", [s(dep=1)], "le long de la rampe. La réaction, elle, est perpendiculaire à la rampe. L'angle fait donc ", [formule("w2", 40, 280, r"\cos90^\circ=0", couleur="vert", taille=31)], "quatre-vingt-dix degrés, et son cosinus vaut zéro. ",
      "Et ça se comprend sans calcul : elle pousse sur le côté. Elle n'aide pas la caisse à avancer, et elle ne la freine pas non plus. Donc ", [barre("b2", "E", "wr"), surligne("E", "wr", off=True)], "son travail est nul.")
T.section("Morceau 3 : le frottement", "Le signe moins : le frottement prend de l'énergie.")
T.dit([efface(["w2"])], "Troisième morceau : ", [surligne("E", "wf"), s(R=.12, f=1)], "le frottement. Lui, il est exactement à l'opposé du déplacement. L'angle est de cent quatre-vingts degrés, et le cosinus ", [formule("w3", 40, 280, r"\cos180^\circ=-1", couleur="orange", taille=31)], "vaut moins un. ",
      "Son travail, c'est donc ", [formule("w4", 40, 350, r"W(" + F + r")=-f\times AB", taille=34), surligne("E", "wf", off=True)], "moins f, fois la longueur A B. Le signe moins raconte quelque chose : le frottement prend de l'énergie à la caisse.")
T.section("Morceau 4 : le poids", "On remplace la rampe par un trajet horizontal, puis un trajet vertical.")
T.dit("Reste le plus intéressant : ", [efface(["w1", "w3"]), surligne("E", "wp"), s(f=.12, P=1, dep=0)], "le poids. Il n'est ni le long de la rampe, ni perpendiculaire. Alors comment faire ? On a une astuce. Le poids est toujours le même, partout. Alors son travail ne dépend pas du chemin : seulement du départ, et de l'arrivée.")
T.dit([s(0.6, P=0, R=0, f=0, x=0)], "Donc, au lieu de descendre par la rampe, imagine que la caisse aille ", [s(1.2, ch1=1)], "d'abord tout droit à l'horizontale, de A jusqu'à C, et ensuite ", [s(1.0, ch2=1)], "tout droit vers le bas, de C jusqu'à B.")
T.dit("Sur le trajet horizontal, le poids est perpendiculaire au déplacement. Et on vient de le voir : dans ce cas, ", [formule("p1", 40, 210, r"\text{de A à C : }\ 0", taille=30)], "le travail est nul. ",
      "Sur le trajet vertical, au contraire, le poids tire exactement dans le bon sens. Son travail, c'est ", [formule("p2", 40, 262, r"\text{de C à B : }\ mg\times h", taille=30), s(hC=1)], "sa valeur, m g, fois la hauteur descendue, h.")
T.dit("Voilà d'où vient la formule que tout le monde récite : ", [formule("p3", 40, 420, r"W(" + P + r")=mg\,h", taille=34), surligne("E", "wp", off=True)], "le travail du poids est égal à m g h. Avec un signe plus, parce que la caisse descend : le poids l'aide.", apres=0.8)

# ── La hauteur ──────────────────────────────────────────────────────────
T.section("D'où vient h ?", "L'énoncé donne une longueur et un angle : on cherche un triangle rectangle.")
T.dit([efface(["p1", "p2"]), s(0.6, ch1=0, ch2=0, hC=0)], "Mais il y a un problème. Cette hauteur h, l'énoncé ne la donne pas ! Il donne la longueur de la rampe, et un angle. Quand on a une longueur et un angle, on cherche un triangle rectangle. ",
      "Le voici : ", [s(tri=1, caisse=.25)], "A, H, B, avec l'angle droit en H.")
T.dit("Je me place à l'angle ", [s(ang2=1)], "alpha, en B. La hauteur h, elle est ", [s(hH=1)], "juste en face de moi : c'est le côté opposé. Et la rampe A B, c'est ", [s(hyp=1, lon=1, lon2=1)], "l'hypoténuse, le plus grand côté. ",
      "Côté opposé et hypoténuse : ça, c'est ", [formule("h1", 40, 210, r"\sin\alpha=\dfrac{\text{opposé}}{\text{hypoténuse}}=\dfrac{h}{AB}", taille=30)], "le sinus. Sinus alpha égale h sur A B. ",
      "Donc h, c'est ", [formule("h2", 40, 300, r"h=AB\,\sin\alpha", couleur="vert", taille=34)], "A B, fois sinus alpha.")
T.dit("Et le travail du poids devient ", [efface(["p3"], d=0.3), formule("p4", 40, 420, r"W(" + P + r")=mg\,AB\,\sin\alpha", taille=34)], "m g, A B, sinus alpha.", apres=0.8)

# ── On rassemble ────────────────────────────────────────────────────────
T.section("On rassemble", "À gauche ce que la caisse a gagné ; à droite ce que les forces ont donné ou pris.")
T.dit([efface(["h1", "h2"]), s(0.6, tri=0, hH=0, hyp=0, caisse=1, x=6)], "Maintenant, on remet chaque morceau à sa place. À gauche, il reste ", [formule("r1", 40, 205, r"\tfrac12mv_B^2=", taille=34)], "un demi de m v B carré : ce que la caisse a gagné. À droite, ",
      [formule("r2", 192, 205, r"\ mg\,AB\,\sin\alpha", taille=34)], "ce que le poids lui a donné, ", [formule("r3", 446, 205, r"-\ f\,AB", taille=34), efface(["w4", "p4"])], "moins ce que le frottement lui a pris. Tu vois, l'équation raconte une histoire.")
T.dit("On veut v B toute seule. Pour enlever le un demi, je multiplie tout par deux. Pour enlever le m, je divise tout par m. ", [formule("r4", 40, 268, r"v_B^2=2g\,AB\,\sin\alpha-\dfrac{2\,f\,AB}{m}", taille=34)],
      "Dans le terme du poids, la masse s'en va, elle était en haut et en bas. Dans celui du frottement, elle reste en dessous. Et comme deux A B est dans les deux termes, ", [formule("r5", 40, 372, r"v_B^2=2\,AB\left(g\sin\alpha-\htmlClass{fm}{\dfrac fm}\right)", taille=36, cadre="rouge")], "je le mets devant.")
T.dit("C'est seulement maintenant que je mets les nombres. ", [formule("n1", 40, 512, r"v_B^2=2\times6\times\left(10\times0{,}5-\tfrac42\right)", taille=31)], "Deux fois six, douze. Dans la parenthèse, dix fois un demi, cinq, moins quatre sur deux, c'est-à-dire deux : il reste trois. ",
      "Douze fois trois, ", [formule("n2", 516, 514, r"=36", taille=31)], "trente-six. Et la vitesse est la racine : ", [formule("n3", 40, 582, r"v_B=6\ \text{m/s}", couleur="rouge", taille=36)], "six mètres par seconde.")
T.dit("Est-ce que c'est raisonnable ? Refaisons le calcul sans frottement : on trouverait presque huit mètres par seconde. Avec le frottement, on a trouvé six. C'est moins, et c'est bien ce qu'on attendait.", apres=0.8)
T.pause("Une caisse deux fois plus lourde, avec le même frottement de 4 N : arrive-t-elle plus vite, moins vite, ou pareil ?", 9)
T.dit("Regarde la formule. La masse n'est qu'à un seul endroit : ", [surligne("r5", "fm")], "sous le frottement. Si elle est plus grande, f sur m devient plus petit : le frottement compte moins. Donc la caisse lourde arrive plus vite. Une formule, ça se lit : ce n'est pas seulement fait pour y mettre des nombres.", apres=1.0)

T.section("La suite", "La vitesse : fait. Et la durée ?")
T.dit([efface("tout")], "Avant de se quitter, regarde le chemin qu'on a suivi. ", [ecrire("k1", 60, 120, "1.  Qu'est-ce que je cherche ? Est-ce qu'on parle du temps ?", taille=36)], "On s'est demandé ce qu'on cherchait, et si le temps était dans l'histoire : ça nous a donné l'outil. ",
      [ecrire("k2", 60, 215, "2.  Qu'est-ce qui attire l'objet ? Qu'est-ce qui le touche ?", taille=36)], "On a cherché ce qui attire la caisse et ce qui la touche : ça nous a donné les forces. ",
      [ecrire("k3", 60, 310, "3.  Pour chaque terme : pourquoi vaut-il cela ?", taille=36)], "Et pour chaque terme, on s'est demandé pourquoi, avant de mettre des nombres.")
T.dit("Il reste une question à laquelle on ne sait pas encore répondre : ", [ecrire("k4", 60, 440, "Vidéo suivante : combien de temps dure la descente ?", couleur="rouge", taille=36)], "combien de temps dure cette descente ? Ce sera la prochaine vidéo. Mais avant, prends une feuille, et refais ce calcul tout seul. À tout de suite !")
