# -*- coding: utf-8 -*-
"""Dynamique, chocs et recul, en UNE vidéo : le choc mou à fond, puis élastique, puis recul, puis le problème en trois morceaux.
Valeurs : outils/verif_dynamique_chocs.py."""
from prof import *

T = TUTO = Cours("dyn-choc", "Les chocs et le recul")
B, O_ = "bleu", "orange"
def caisse(i, x, y, w, txt, c=B, h=58): return mobile(i, x, y, "caisse", w=w, h=h, texte=txt, couleur=c)
def glisse(i, x1, x2, y, d=1.2): return suit(i, [[x1, y], [x2, y]], d)
V = r"\vec v_1"; 
OX = r"\text{sur }Ox:\quad "

T.section("Le problème", "On cherche la vitesse juste après le choc.")
T.montre(0.4, trait("s1", 640, 230, 1250, 230, couleur="noir", d=0.3), caisse("a", 720, 230, 120, "20 t"), caisse("b", 1010, 230, 86, "10 t", O_))
T.dit("Bonjour ! Un wagon de vingt tonnes roule à ", [vec("va", 665, 145, 110, 0, "v", "violet", ind="1")], "trois mètres par seconde. Devant lui, un wagon de dix tonnes, immobile. ", [glisse("a", 720, 905, 230, 1.0), efface(["va"], d=0.3)], "Choc ! Ils s'accrochent, ",
      [glisse("a", 905, 1010, 230, 1.1), glisse("b", 1010, 1115, 230, 1.1)], "et ils repartent ensemble. À quelle vitesse ?")
T.dit("On cherche une vitesse. Ton réflexe, c'est l'énergie cinétique. Mais pour l'écrire, il faut le travail des forces pendant le choc. Or ces forces sont énormes, elles durent un instant, et personne ne les connaît. ", [ecrire("d1", 40, 95, "Énergie cinétique : bloquée", couleur="rouge", taille=36)], "Donc cet outil est bloqué. Il nous en faut un autre.")
T.dit("Cet outil, c'est la quantité de mouvement : ", [formule("p0", 40, 165, r"\vec p=m\,\vec v", taille=40, cadre="vert")], "la masse, fois la vitesse. C'est l'élan de l'objet. Pendant le choc, le premier pousse le second, et le second repousse le premier, avec la même force, en sens contraire, pendant le même temps. ",
      [ecrire("d2", 40, 260, "Ce que l'un perd, l'autre le gagne.", couleur="vert", taille=36)], "Donc ce que l'un perd en élan, l'autre le gagne. Et le total ne change pas.", apres=0.9)
T.dit("Attention, il y a une condition. Rien d'extérieur ne doit pousser l'ensemble. Ici, le poids est compensé par les rails. ", [ecrire("d3", 40, 325, "Système {les deux wagons} : pseudo-isolé", taille=33)], "On dit que le système est pseudo-isolé. Cette phrase, tu l'écris toujours sur ta copie.")

T.section("Le choc mou", "Ils restent accrochés : une seule vitesse à trouver.")
T.dit([efface(["d1", "d2", "p0", "d3"], d=0.4), glisse("a", 1010, 760, 230, 0.8), glisse("b", 1115, 1010, 230, 0.8), ecrire("av", 640, 95, "avant", couleur="gris", taille=30), vec("va", 705, 145, 110, 0, "v", "violet", ind="1")], "On écrit donc : l'élan total avant, égale l'élan total après. ",
      [formule("e1", 40, 95, r"m_1\vec v_1+m_2\vec v_2=(m_1+m_2)\,{\vec v}^{\,\prime}", taille=34)], "Avant, chacun a le sien. Après, ", [trait("s2", 640, 420, 1250, 420, couleur="noir"), ecrire("ap", 640, 300, "après", couleur="gris", taille=30), caisse("a2", 860, 420, 120, "20 t"), caisse("b2", 963, 420, 86, "10 t", O_), vec("vp", 850, 335, 80, 0, "v'", "violet")],
      "ils ne font plus qu'un seul objet, de masse m un plus m deux.")
T.dit("Ce sont des vecteurs, donc je projette sur un axe, dans le sens du mouvement : ", [vec("ox", 1080, 480, 150, 0, "x", "gris", w=3, fl=False)], "Le wagon deux est immobile, sa vitesse est nulle. ", [formule("e2", 40, 165, OX + r"m_1v_1+0=(m_1+m_2)\,v'", taille=30)], "Il reste m un v un, égale m un plus m deux, fois v prime. ",
      [formule("e3", 40, 235, r"v'=\dfrac{m_1v_1}{m_1+m_2}", taille=35, cadre="rouge")], "J'isole v prime. Vingt fois trois, soixante, divisé par trente : ", [formule("e4", 40, 360, r"v'=\dfrac{20\times3}{30}=2\ \text{m/s}", taille=33)], "deux mètres par seconde.")
T.dit("Et l'énergie cinétique, dans tout ça ? Avant, quatre-vingt-dix mille joules. Après, soixante mille. ", [ecrire("e5", 40, 475, "Énergie : 90 000 J  →  60 000 J", couleur="orange", taille=34)], "Un tiers a disparu, en chaleur et en tôle froissée. Retiens bien : dans un choc mou, l'élan se conserve, l'énergie cinétique, non.", apres=1.0)

T.section("Le choc élastique", "Deux vitesses à trouver : il faut deux équations.")
T.dit([efface(["e1", "e2", "e3", "e4", "e5", "a", "b", "a2", "b2", "va", "vp"], d=0.5), caisse("a", 760, 230, 100, "0,3 kg"), caisse("b", 1010, 230, 84, "0,1 kg", O_), vec("va", 705, 145, 110, 0, "v", "violet", ind="1")], "Deuxième situation. Deux chariots de trois cents et cent grammes. Le premier arrive à quatre mètres par seconde. Cette fois, ils ne s'accrochent pas : ",
      [caisse("a2", 800, 420, 100, "0,3 kg"), caisse("b2", 1060, 420, 84, "0,1 kg", O_), vec("v1p", 770, 335, 60, 0, "v'", "violet", ind="1", lx=30), vec("v2p", 1020, 335, 120, 0, "v'", "violet", ind="2", lx=30)], "ils repartent chacun de leur côté. Le choc est dit parfaitement élastique.")
T.dit("Même système, même loi. L'élan se conserve : ", [formule("e1", 40, 95, r"m_1\vec v_1+m_2\vec v_2=m_1\vec v_1'+m_2\vec v_2'".replace("v_1'", "{v}_1^{\\,\\prime}").replace("v_2'", "{v}_2^{\\,\\prime}"), taille=33)], "Je projette : ", [formule("e2", 40, 160, OX + r"m_1v_1+0=m_1v_1'+m_2v_2'", taille=31)], "m un v un, égale m un v un prime, plus m deux v deux prime. Mais là, il y a deux inconnues. Une équation ne suffit pas.")
T.dit("La deuxième équation est cachée dans l'énoncé. Élastique, ça veut dire : comme un ressort parfait, aucune énergie n'est perdue. ", [formule("e3", 40, 225, r"\tfrac12m_1v_1^2=\tfrac12m_1v_1'^2+\tfrac12m_2v_2'^2", taille=33, couleur="orange")], "Donc l'énergie cinétique se conserve aussi.")
T.dit("Pour résoudre, une astuce. Dans chaque équation, je mets le chariot un d'un côté, et le deux de l'autre. ", [formule("e4", 40, 295, r"m_1(v_1-v_1')=m_2v_2'", taille=32), formule("e5", 40, 350, r"m_1(v_1-v_1')(v_1+v_1')=m_2v_2'^2", taille=32, couleur="orange")], "La deuxième contient une différence de deux carrés. Regarde : elles se ressemblent. Je divise l'une par l'autre, tout se simplifie, et il reste ",
      [formule("e6", 40, 415, r"v_1+v_1'=v_2'", taille=35, cadre="rouge")], "v un plus v un prime, égale v deux prime.")
T.dit("Et maintenant, c'est facile. Je remplace v deux prime par quatre plus v un prime dans la première : ", [formule("e7", 40, 495, r"1{,}2=0{,}3\,v_1'+0{,}1\,(4+v_1')", taille=31)], "Je trouve v un prime égale deux, ", [formule("e8", 40, 550, r"v_1'=2\ \text{m/s}\qquad v_2'=6\ \text{m/s}", taille=34, couleur="rouge")], "et v deux prime égale six. Et si un jour tu trouves une vitesse négative ? Pas de panique : l'objet est simplement reparti dans l'autre sens.", apres=1.0)

T.section("Le recul", "Rien ne bouge avant : le total est nul, et il le reste.")
T.dit([efface(["e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8", "a", "b", "a2", "b2", "va", "v1p", "v2p"], d=0.5), caisse("a", 900, 230, 150, "fusil", B, 40), caisse("b", 990, 222, 30, "", O_, 14)], "Troisième situation, l'inverse d'un choc mou : un objet se sépare en deux. Un fusil de quatre kilos tire une balle de dix grammes, à huit cents mètres par seconde. ",
      [caisse("a2", 860, 420, 150, "fusil", B, 40), caisse("b2", 1090, 412, 30, "", O_, 14), vec("v2p", 1110, 405, 110, 0, "v'", "violet", ind="2", ly=-14), vec("v1p", 780, 400, -60, 0, "v'", "violet", ind="1", lx=-26)], "Pourquoi le fusil recule-t-il ?")
T.dit("Avant le tir, tout est immobile : l'élan total est nul. Il reste nul après. ", [formule("e1", 40, 95, r"\vec 0=m_1\vec{v}_1^{\,\prime}+m_2\vec{v}_2^{\,\prime}", taille=36)], "Si la balle prend de l'élan vers l'avant, le fusil doit en prendre autant vers l'arrière. Je projette, dans le sens de la balle : ", [formule("e2", 40, 170, OX + r"0=4\,v_1'+0{,}01\times800", taille=33)],
      "zéro égale quatre v un prime, plus huit. Attention aux grammes : dix grammes, c'est zéro virgule zéro un kilo. ", [formule("e3", 40, 240, r"v_1'=-2\ \text{m/s}", taille=36, cadre="rouge")], "Moins deux mètres par seconde. Le signe moins, c'est le recul.", apres=1.0)

T.section("Dans un problème de bac", "Trois morceaux : avant, pendant, après.")
T.dit([efface(["e1", "e2", "e3", "a", "b", "a2", "b2", "v1p", "v2p", "s1", "s2", "av", "ap", "ox"], d=0.5), ligne("fil", [[980, 110], [980, 400]], "noir", 3), ligne("pl", [[900, 110], [1060, 110]], "noir", 5), caisse("bl", 980, 460, 90, "M"), mobile("ba", 720, 430, "balle", r=8, couleur="rouge"), vec("vb", 735, 430, 90, 0, "v", "violet")],
      "Au bac, le choc arrive au milieu d'une histoire. Une balle s'enfonce dans un bloc suspendu, et l'ensemble monte. De quelle hauteur ? ", "Le piège, c'est d'écrire l'énergie cinétique du début à la fin, par-dessus le choc. On oublierait toute l'énergie perdue.")
T.dit("Alors on coupe. Pendant le choc : ", [suit("ba", [[720, 430], [945, 430]], 0.5), efface(["vb"], d=0.2), ecrire("k1", 40, 95, "Pendant : quantité de mouvement", couleur="vert", taille=34), formule("k2", 60, 145, r"m\,v=(M+m)\,V\ \Rightarrow\ V=2\ \text{m/s}", taille=32)], "quantité de mouvement. L'ensemble part à deux mètres par seconde. Après le choc : ",
      [ecrire("k3", 40, 235, "Après : énergie cinétique", couleur="vert", taille=34), formule("k4", 60, 285, r"0-\tfrac12(M+m)V^2=-(M+m)\,g\,h", taille=32), formule("k5", 60, 340, r"h=\dfrac{V^2}{2g}=0{,}2\ \text{m}", taille=34, couleur="rouge")], "énergie cinétique, jusqu'à l'arrêt. On trouve vingt centimètres. La vitesse à la fin d'un morceau, c'est la vitesse au début du suivant.", apres=1.0)

T.section("À retenir", "Élan avant = élan après. Élastique : énergie cinétique aussi.")
T.dit([efface(["k1", "k2", "k3", "k4", "k5", "fil", "pl", "bl", "ba"], d=0.5)], "On résume. Juste avant, juste après : quantité de mouvement, toujours, avec les deux objets ensemble. ", [table("t", 40, 110, [["Choc mou", "ils restent accrochés", "1 inconnue", "quantité de mouvement"], ["Choc élastique", "ils se séparent", "2 inconnues", "quantité de mouvement + énergie cinétique"], ["Recul", "un objet se coupe en deux", "1 inconnue", "quantité de mouvement (total nul)"]], entetes=["", "L'image", "Je cherche", "J'écris"], taille=31)],
      "Mou : une seule inconnue, une seule équation. Élastique : deux inconnues, donc j'ajoute l'énergie cinétique. Recul : le total est nul. ", [ecrire("f1", 40, 420, "Je projette, et je garde les signes.", couleur="rouge", taille=38)], "Et dans tous les cas, je projette sur un axe et je garde les signes. À toi de jouer, à bientôt !")
