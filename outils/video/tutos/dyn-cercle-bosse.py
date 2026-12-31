# -*- coding: utf-8 -*-
"""Dynamique, mouvements circulaires (2), en UNE vidéo : quand l'objet peut quitter le cercle. Le dôme à fond, puis le looping.
Mêmes règles que dyn-cercle-creux. Valeurs : outils/verif_dynamique_suite.py."""
from math import acos, cos, pi, sin, sqrt
from prof import *
from tuto import _g

T = TUTO = Cours("dyn-cercle-bosse", "Les mouvements circulaires (2)")
c = lambda d=0.7, **k: regle("s", d, **k)
Pv = r"\textcolor{#bd1f2b}{\vec P}"; Rv = r"\textcolor{#0a7441}{\vec R_N}"
TA = r"\text{sur }\vec\tau:\quad "; NO = r"\text{sur }\vec n:\quad "
OX, OY, R = 905, 520, 300
# après le décollage : une parabole, à l'échelle du dôme (R = 0,9 m)
k, fi, v = R / .9, acos(2 / 3), sqrt(6)
vol = lambda t: (OX + R * sin(fi) + k * v * cos(fi) * t, OY - R * cos(fi) + k * (v * sin(fi) * t + 5 * t * t))
tv = next(t / 1000 for t in range(1, 2000) if vol(t / 1000)[1] > OY - 16)

T.section("Le problème", "Une piste peut pousser. Elle ne peut jamais tirer.")
T.question("À quel endroit l'objet décolle-t-il ?")
T.montre(0.4, cercle("s", ox=OX, oy=OY, th=-180, sens=-1, rs=-1, nR=1, bo=1, obj=1, haut=1, lT=125))
T.dit("Bonjour ! Dans la première vidéo, le fil ou la piste retenait l'objet sur son cercle. Mais regarde celui-ci. Il est posé en haut d'un dôme bien lisse. Une toute petite poussée, ", [c(1.6, th=-180 + 48.2)], "il glisse, il glisse, ",
      [c(0.05, obj=0), _g("mobile", 0, 0.05, id="b", x=vol(0)[0], y=vol(0)[1], forme="balle", r=16, couleur="bleu"), _g("suit", 0, 1.3, id="b", pts=echant(vol, 0, tv), trace="gris", tirets=True)], "et à un moment, il décolle. La question est simple : à quel endroit ?")
T.dit("Pour répondre, il faut une seule idée nouvelle. ", [efface(["b"]), c(0.6, th=-140, obj=1)], "Tant qu'il touche le dôme, le dôme le pousse, ", [c(T=1)], "vers l'extérieur : c'est la réaction. Une piste peut pousser, elle ne peut jamais tirer, il n'y a pas de colle. Donc la réaction est positive, ou nulle. Et au moment précis où il décolle, ",
      [formule("d1", 40, 95, r"\text{contact : }R_N\ge0", taille=34), formule("d2", 40, 155, r"\text{décollage : }R_N=0", taille=34, couleur="rouge")], "elle devient nulle. Notre plan est donc tout trouvé : on calcule la réaction, et on cherche où elle s'annule.", apres=0.9)

T.section("La vitesse", "Comme toujours sur un cercle : théorème de l'énergie cinétique.")
T.question("Étape 1 : quelle est sa vitesse au point M ?")
T.dit([efface(["d1", "d2"], d=0.4), c(T=.12)], "D'abord la vitesse. Énergie cinétique, entre le sommet S et le point M du dôme. ", [ecrire("S", OX - 34, OY - R - 62, "S", couleur="noir", taille=32), c(mM=1, mx=34, my=-14), formule("p1", 40, 95, r"\tfrac12mv^2-0=mg\,h+0", taille=33)], "Au départ, la vitesse est presque nulle. La réaction est perpendiculaire à la piste : elle ne travaille pas. Il reste le poids, m g h.")
T.dit("Et h ? ", [c(vert=1, ray=1, ang=1, hM=1, qM=70, vl=-R), trait("vs", OX, OY, OX, OY - R, couleur="gris", epaisseur=2.5)], "L'angle thêta part de la verticale. Le sommet S est à la hauteur R au-dessus de O, et le point M est à la hauteur R cosinus thêta. ", [c(h=1, hS=1, hx=-34)], "Il est donc descendu de la différence : ", [formule("p2", 40, 155, r"h=R-R\cos\theta=R(1-\cos\theta)", taille=33, couleur="vert")],
      "R, facteur de un moins cosinus thêta. Et la masse se simplifie : ", [formule("p3", 40, 215, r"v^2=2gR(1-\cos\theta)", taille=34)], "v carré égale deux g R, facteur de un moins cosinus thêta.", apres=0.9)

T.section("La réaction", "Le centre est en bas : n est vers le bas, comme le poids.")
T.question("Étape 2 : quelle est la réaction du dôme ?")
T.dit("La force ensuite. Théorème du centre d'inertie : ", [efface(["vs"]), c(h=0, hM=0, ang=0, mM=0, P=1, T=1), formule("a1", 40, 285, Pv + "+" + Rv + r"=m\,\vec a", taille=36)], "le poids, plus la réaction, égale m a. Les axes, maintenant. ", [c(ax=1)], "Tau suit le mouvement. Et n ? Toujours vers le centre. ", [c(ay=1)], "Mais le centre, ici, il est en bas, sous le dôme. Donc n est vers le bas. C'est toute la différence avec le creux.")
T.dit("Je coupe le poids en deux. ", [c(ang=1, dT=1, cN=1, cT=1, nN=1, nT=1, nTx=48, nTy=-18, qM=40, nNx=-72, nNy=8, T=.12)], "L'angle entre le poids et le rayon, c'est encore thêta : le rayon fait thêta avec la verticale, et le poids est vertical. Donc m g cosinus thêta le long du rayon, m g sinus thêta le long de la tangente.")
T.dit("Je projette. Sur tau : ", [formule("l1", 40, 350, TA + r"mg\sin\theta+0=m\,a_\tau", taille=33)], "plus m g sinus thêta, plus zéro : il accélère. Sur n : ", [formule("l2", 40, 405, NO + r"mg\cos\theta-R_N=m\,\dfrac{v^2}{R}", taille=33, couleur="vert"), c(T=1)],
      "cette fois, c'est le poids qui va vers le centre, donc plus m g cosinus thêta. Et la réaction pousse vers l'extérieur, donc moins R N. Dans le creux, c'était exactement l'inverse.")
T.dit("J'isole la réaction, et je remplace v carré. ", [formule("r1", 40, 497, r"R_N=mg\cos\theta-2mg(1-\cos\theta)", taille=30), formule("r2", 40, 553, r"R_N=mg\,(3\cos\theta-2)", taille=35, cadre="rouge")], "On trouve m g, facteur de trois cosinus thêta moins deux. Au sommet, le cosinus vaut un, et la réaction vaut m g. Puis plus il descend, plus elle diminue.", apres=0.9)

T.section("Le décollage", "La réaction nulle donne l'angle.")
T.question("Étape 3 : pour quel angle décolle-t-il ? À quelle vitesse ?")
T.dit([efface(["p1", "p2", "a1", "l1", "l2", "r1"], d=0.5), c(cN=0, cT=0, nN=0, nT=0, dT=0, ax=0, ay=0)], "Et voilà la réponse. Il décolle quand la réaction s'annule : ", [formule("n1", 40, 95, r"3\cos\theta-2=0\ \Rightarrow\ \cos\theta=\dfrac23", taille=34)], "trois cosinus thêta moins deux égale zéro. Donc cosinus thêta égale deux tiers. ", [c(1.2, th=-180 + 48.2, T=0), formule("n2", 580, 112, r"\theta\approx48^\circ", taille=36, couleur="rouge")],
      "L'angle est de quarante-huit degrés. Et regarde ce qui manque : ni la masse, ni le rayon. Une bille ou un gros bloc, sur un petit ou un grand dôme, tous décollent au même angle.")
T.dit("Sa vitesse à ce moment-là, on l'a déjà. Pour un dôme de quatre-vingt-dix centimètres : ", [formule("n3", 40, 290, r"v^2=2gR\left(1-\tfrac23\right)=\tfrac23\,gR=6", taille=32), formule("n4", 40, 350, r"v=\sqrt{\tfrac23\,gR}\approx2{,}4\ \text{m/s}", taille=34, couleur="rouge")], "deux g R, fois un tiers, donc deux tiers de g R. Avec les nombres, ça fait six. Environ deux virgule quatre mètres par seconde. ",
      [c(0.05, obj=0, P=0), _g("mobile", 0, 0.05, id="b", x=vol(0)[0], y=vol(0)[1], forme="balle", r=16, couleur="bleu"), _g("suit", 0, 1.5, id="b", pts=echant(vol, 0, tv), trace="gris", tirets=True)], "Ensuite, il n'y a plus que le poids : c'est un projectile.", apres=1.0)

LX, LY, LR = 1015, 395, 150
Y0, YA, X0 = LY + LR + 16, LY + LR + 16 - 2.5 * LR, LX - LR - 170
bez = lambda t: [(1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * d + t ** 3 * e for a, b, d, e in [(X0, X0 + 70, X0 + 90, LX - LR * .7), (YA, YA, Y0, Y0)]]
def elan(t):
    q = (t ** 1.6) * 1.2
    if q <= 1: x, y = bez(q); return (x + 8, y - 16)
    return (LX - LR * .7 + (LR * .7) * (q - 1) / .2, Y0 - 16)

T.section("Nouveau schéma : le looping", "Au sommet, la piste est au-dessus. Même routine.")
T.question("De quelle hauteur h partir pour faire le tour complet ?")
T.dit([efface(["p3", "r2", "n1", "n2", "n3", "n4", "b", "s", "S"], d=0.5), cercle("l", ox=LX, oy=LY, R=LR, th=0, obj=0, ra=1, pi=1, p1=0, p2=-360, nR=1, vl=0, lP=120, lT=70), _g("mobile", 0, 0.4, id="q", x=X0 - 20, y=YA - 16, forme="balle", r=16, couleur="bleu")],
      "On change de situation. Un solide part de A, sans vitesse, ", [_g("suit", 0, 1.3, id="q", pts=[[X0 - 20, YA - 16]] + echant(elan, 0, 1))], "il prend de l'élan, ", [efface(["q"], d=0.05), regle("l", 0.05, obj=1), regle("l", 1.7, lineaire=True, th=-360)], "et il fait le tour complet. À condition de partir d'assez haut. La question : de quelle hauteur, au minimum ?")
T.dit("Où est-ce qu'il risque de tomber ? ", [regle("l", 0.8, th=-180), ecrire("S", LX - 8, LY - LR - 70, "S", couleur="noir", taille=32), ecrire("A", X0 - 60, YA - 48, "A", couleur="noir", taille=32)], "Au sommet S : c'est là qu'il est le plus lent. Donc on étudie le sommet. La vitesse d'abord. ", [fleche("h1", X0 - 44, (YA + Y0) / 2, X0 - 44, Y0, couleur="vert"), fleche("h2", X0 - 44, (YA + Y0) / 2, X0 - 44, YA + 4, couleur="vert"), formule("hh", X0 - 80, (YA + Y0) / 2 - 22, "h", couleur="vert", taille=34)],
      "Il part de la hauteur h. ", [fleche("k1", LX + LR + 36, LY, LX + LR + 36, Y0, couleur="vert"), fleche("k2", LX + LR + 36, LY, LX + LR + 36, LY - LR - 16, couleur="vert"), formule("kk", LX + LR + 46, LY - 22, "2R", couleur="vert", taille=30)], "Il arrive à la hauteur deux R, le diamètre. ",
      [formule("p1", 40, 95, r"\tfrac12mv_S^2-0=mg(h-2R)+0", taille=31), formule("p2", 40, 150, r"v_S^2=2g(h-2R)", taille=33)], "Il est donc descendu de h moins deux R, et v S carré égale deux g, facteur de h moins deux R.")
T.dit("La force. Quelles forces, au sommet ? ", [regle("l", P=1, Px=-30)], "Le poids, vers le bas. Et la piste ? Elle est au-dessus de lui, et elle ne peut que pousser : ", [regle("l", T=1, Tx=-34)], "donc elle pousse vers le bas, elle aussi. Théorème du centre d'inertie : ", [formule("a1", 40, 215, Pv + "+" + Rv + r"=m\,\vec a", taille=36)], "poids plus réaction égale m a.")
T.dit("Au sommet, tau est horizontal : ", [formule("l1", 40, 282, TA + r"0+0=m\,a_\tau", taille=33)], "zéro, plus zéro. Et n va vers le centre, donc vers le bas, comme les deux forces : ", [formule("l2", 40, 337, NO + r"mg+R_N=m\,\dfrac{v_S^2}{R}", taille=33, couleur="vert")], "plus m g, plus R N, égale m v S carré sur R. J'isole : ", [formule("r1", 40, 430, r"R_N=m\left(\dfrac{v_S^2}{R}-g\right)", taille=33)], "R N égale m, facteur de v S carré sur R, moins g.")
T.dit("Et maintenant, la condition : il touche la piste, donc R N est positive ou nulle. ", [formule("c1", 40, 527, r"R_N\ge0\ \Rightarrow\ v_S^2\ge gR", taille=33, couleur="rouge")], "Il faut que v S carré soit au moins égal à g R. Voilà le grand piège du looping : une vitesse nulle au sommet ne suffit pas. Il doit encore aller assez vite pour rester collé.")
T.dit("On remplace v S carré. ", [efface(["p1", "a1", "l1", "l2", "r1", "c1"], d=0.4), formule("c1b", 40, 95, r"v_S^2\ge gR", taille=33, couleur="rouge"), formule("c2", 40, 215, r"2g(h-2R)\ge gR", taille=33), formule("c3", 40, 280, r"h-2R\ge\dfrac R2", taille=33), formule("c4", 40, 375, r"h\ge\dfrac52R", taille=37, cadre="rouge")], "Deux g, facteur de h moins deux R, plus grand que g R. Je divise par deux g : h moins deux R, plus grand que R sur deux. Donc h doit être au moins égale à cinq demis de R. ",
      "Pas deux R : deux R et demi. Pour un looping de quarante centimètres de rayon, il faut partir d'au moins ", [formule("c5", 255, 398, r"=1\ \text{m}", taille=33)], "un mètre.")
T.dit("Et si c'est une boule au bout d'un fil, qui fait un tour complet ? ", "C'est le même calcul. Le fil, lui, peut tirer, mais il ne peut pas pousser. La condition devient : la tension est positive ou nulle. Et au sommet, on retrouve v S carré plus grand que g L.", apres=1.0)

T.section("À retenir", "n est toujours vers le centre. C'est lui qui fixe les signes.")
T.dit([efface(["p2", "c1b", "c2", "c3", "c4", "c5", "l", "S", "A", "h1", "h2", "hh", "k1", "k2", "kk"], d=0.5)], "On rassemble. La projection sur n, vers le centre, dans les trois cas. ",
      [ecrire("t1", 40, 100, "Dans un creux", taille=33), formule("t1o", 330, 92, r"-mg\cos\theta+R_N=m\,\tfrac{v^2}{R}", taille=33)], "Dans un creux : le poids moins, la réaction plus. ", [ecrire("t2", 40, 170, "Sur une bosse", couleur="orange", taille=33), formule("t2o", 330, 162, r"mg\cos\theta-R_N=m\,\tfrac{v^2}{R}", taille=33, couleur="orange")], "Sur une bosse : c'est l'inverse. ",
      [ecrire("t3", 40, 240, "En haut du looping", couleur="violet", taille=33), formule("t3o", 330, 232, r"mg+R_N=m\,\tfrac{v^2}{R}", taille=33, couleur="violet")], "En haut du looping : plus, et plus. N'apprends pas ces signes : regarde où est le centre, et tu les retrouves.")
T.dit("Et la question « est-ce qu'il décolle ? » se traite toujours pareil. ", [ecrire("k1", 40, 340, "1. La vitesse : énergie cinétique", couleur="rouge", taille=35), ecrire("k2", 40, 395, "2. La réaction : TCI sur n", couleur="rouge", taille=35), ecrire("k3", 40, 450, "3. La condition : elle doit rester positive ou nulle", couleur="rouge", taille=35)], "La vitesse par l'énergie. La réaction par le théorème du centre d'inertie. Puis la condition : ", [formule("k4", 700, 340, r"\text{il décolle : }R_N=0", taille=33, couleur="vert"), formule("k5", 700, 400, r"\text{il fait le tour : }R_N\ge0\text{ en }S", taille=33, couleur="vert")],
      "il décolle quand elle s'annule, il fait le tour si elle reste positive au sommet. À toi de jouer, avec le wagonnet. À bientôt !")
