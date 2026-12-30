# -*- coding: utf-8 -*-
"""Dynamique, mouvements rectilignes : descendre une pente. Un seul problème, chaque terme questionné avant d'être écrit.
Valeurs : outils/verif_dynamique_suite.py (v = 6 m/s, a = 3 m/s², t = 2 s)."""
from prof import *

T = TUTO = Cours("dyn-rectilignes-2", "Descendre une pente (2) : la durée")
s = lambda d=0.7, **k: regle("s", d, **k)
z = lambda d=0.7, **k: regle("z", d, **k)
R = r"\textcolor{#0a7441}{\vec R_N}"; P = r"\textcolor{#bd1f2b}{\vec P}"; F = r"\textcolor{#b15c00}{\vec f}"

T.section("La question", "Le temps apparaît : il faut changer d'outil.")
T.montre(0.4, pente("s", x=0, ang=1))
T.dit("On retrouve notre caisse en haut de la rampe. Rappelle-toi : la rampe fait trente degrés et mesure ", [s(lon=1)], "six mètres, la caisse a une masse de ", [s(masse=1)], "deux kilos, et le frottement vaut ", [ecrire("d1", 40, 100, "frottement :  $f=4$ N", couleur="orange", taille=34)], "quatre newtons. ",
      "Dans la première vidéo, on a trouvé qu'elle arrive en bas à ", [ecrire("d2", 40, 155, "vitesse en bas :  $v_B=6$ m/s", taille=34)], "six mètres par seconde.")
T.dit("Nouvelle question : ", [ecrire("q2", 40, 240, "Combien de temps dure la descente ?", couleur="rouge", taille=36)], "combien de temps dure la descente ? Cette fois, c'est le temps que je cherche. Et le théorème de l'énergie cinétique n'en parle jamais. Il faut donc changer d'outil.")
T.section("Choisir l'outil", "Vitesse et temps : c'est l'accélération qui fait le lien.")
T.dit([efface(["d1", "d2"]), s(masse=0)], "Qu'est-ce qui relie la vitesse et le temps ? C'est ", [ecrire("a1", 40, 320, "accélération : ce que la vitesse gagne chaque seconde", taille=30, couleur="violet")], "l'accélération : ce que la vitesse gagne à chaque seconde. Et qui donne cette accélération à la caisse ? Les forces. C'est ce que dit le théorème du centre d'inertie : ",
      [formule("a2", 40, 380, P + "+" + R + "+" + F + r"=m\,\vec a", taille=36)], "la somme des forces est égale à la masse, fois l'accélération.")
T.dit("Mais attention à cette ligne. Ce sont des vecteurs, des flèches, et elles ont ", [efface(["s"], d=0.4), zoom("z", ang=30, P=1, R=1, f=1)], "trois directions différentes. On n'a pas le droit d'additionner leurs valeurs comme de simples nombres. ",
      "Alors on va regarder ce que chaque flèche vaut dans deux directions bien choisies. C'est ça, projeter.")
T.section("Projeter les forces", "Projeter : regarder ce que vaut chaque flèche dans une direction.")
T.dit("Quelles directions ? La caisse se déplace le long de la rampe. Donc je prends un premier axe, ", [z(ax=1)], "O x, le long de la rampe, dans le sens du mouvement. Et un deuxième, ", [z(ay=1)], "O y, perpendiculaire.")
T.dit("Je fais un petit tableau, ", [efface(["a1", "q2"]), formule("a2b", 40, 100, P + "+" + R + "+" + F + r"=m\,\vec a", taille=36), efface(["a2"], d=0.2), table("t", 40, 190, [["$" + R + "$", "", ""], ["$" + F + "$", "", ""], ["$" + P + "$", "", ""], ["$m\\,\\vec a$", "", ""]], entetes=["", "sur l'axe Ox", "sur l'axe Oy"], taille=32, entete_ligne=True)],
      "et je commence par les plus faciles. La réaction est toute entière sur l'axe O y : ", [cellule("t", 1, 1, "$0$")], "rien sur O x, ", [cellule("t", 1, 2, "$+R_N$")], "plus R N sur O y. Le frottement est tout entier sur O x, mais à contresens : ",
      [cellule("t", 2, 1, "$-f$")], "moins f. Et sur O y, ", [cellule("t", 2, 2, "$0$")], "rien.")
T.dit("Le poids, lui, est de travers. Il est un peu sur les deux axes. Pour le couper en deux, je pars de sa pointe, et je trace ", [z(R=.12, f=.12, dX=1, dY=1, prol=1)], "les perpendiculaires aux deux axes. ", [z(cX=1, cY=1)],
      "Voilà ses deux morceaux : l'un le long de la rampe, l'autre qui appuie dessus.")
T.dit("Maintenant, combien valent-ils ? Il me faut un angle dans ce dessin. Où est alpha ? Regarde bien. ", [z(0.4, cX=0, cY=0, dX=0, dY=0), z(1.8, ang=0)], "Je couche la rampe à plat. Le poids, et l'axe O y qu'on prolonge vers le bas, sont exactement sur la même ligne. L'angle entre eux est nul. ",
      "Maintenant je relève la rampe, ", [z(2.6, ang=30, alpha=1)], "de trente degrés. L'axe tourne avec elle, de trente degrés. Mais le poids, lui, reste vertical. Donc l'écart entre les deux, c'est exactement alpha.", apres=0.8)
T.dit("Et on retrouve ", [z(tri=1, dY=1, cY=1)], "un triangle rectangle, dont le poids est l'hypoténuse. Le côté qui touche l'angle, c'est le cosinus : ", [z(nY=1), cellule("t", 3, 2, "$-mg\\cos\\alpha$")], "m g cosinus alpha. Avec un signe moins dans le tableau, parce qu'il va à l'envers de O y. ",
      "Le côté en face de l'angle, c'est le sinus : ", [z(tri=0, dX=1, cX=1, nX=1), cellule("t", 3, 1, "$+mg\\sin\\alpha$")], "m g sinus alpha, dans le sens de O x, donc plus.")
T.dit("Une petite vérification, pour ne jamais confondre sinus et cosinus : si la rampe était à plat, alpha vaudrait zéro. Sinus de zéro, zéro : plus rien ne tirerait la caisse vers l'avant. Et c'est vrai : sur un sol plat, une caisse ne part pas toute seule.")
T.dit("Dernière ligne du tableau, l'accélération. La caisse accélère le long de la rampe : ", [cellule("t", 4, 1, "$ma$")], "m a sur O x. Mais elle ne décolle pas, et elle ne s'enfonce pas : ", [cellule("t", 4, 2, "$0$")], "zéro sur O y.", apres=0.8)
T.section("Lire le tableau", "Ox donne l'accélération ; Oy donne la réaction.")
T.dit("Il suffit maintenant de lire une colonne à la fois. ", [cellule("t", i, 1, fond="jaune") for i in (1, 2, 3, 4)], "La première donne : ", [formule("l1", 40, 440, r"mg\sin\alpha-f=ma", taille=33)], "m g sinus alpha, moins f, égale m a. Je divise tout par m : ",
      [formule("l2", 40, 500, r"a=g\sin\alpha-\dfrac fm", taille=33)], "a égale g sinus alpha, moins f sur m. Cinq moins deux : ", [formule("l3", 330, 512, r"=5-2=3\ \text{m/s}^2", couleur="rouge", taille=33)], "trois. ",
      "Ça veut dire que chaque seconde, la caisse gagne trois mètres par seconde.")
T.dit("La deuxième colonne donnerait ", [formule("l4", 40, 592, r"\text{(et sur Oy : }R_N=mg\cos\alpha\text{)}", taille=27, couleur="vert")], "la réaction : R N égale m g cosinus alpha. On n'en a pas besoin ici, mais on te la demandera souvent.")
T.section("La durée", "Départ immobile, plus 3 m/s chaque seconde.")
T.dit([efface("tout"), pente("s", x=0, ang=1, lon=1)], "On y est presque. La caisse part de zéro. Elle gagne ", [formule("u1", 40, 110, r"a=3\ \text{m/s}^2", taille=34)], "trois mètres par seconde à chaque seconde, et on sait qu'elle arrive avec une vitesse de ", [formule("u2", 40, 170, r"v_B=6\ \text{m/s}", taille=34)], "six. ",
      "Combien de secondes faut-il ? Partie de zéro, sa vitesse est ", [formule("u3", 40, 250, r"v=a\times t", taille=36)], "l'accélération fois le temps. Donc le temps, c'est ", [formule("u4", 40, 315, r"t=\dfrac{v_B}{a}=\dfrac63=2\ \text{s}", couleur="rouge", taille=36, cadre="rouge")], "six divisé par trois : deux secondes.")
T.dit("Vérifions sur le film. ", [s(0.4, vit=1, lon=0, ang=0)], "Attention, on lâche.", apres=0.2)
T.montre(3.2, s(2.0, lineaire=True, t=2))
T.dit("Deux secondes, six mètres par seconde : tout concorde.")
T.dit("Et regarde ce détail. Dans la première vidéo, dans la formule de la vitesse, il y avait une parenthèse : g sinus alpha, moins f sur m. ", [formule("u5", 40, 430, r"v_B^2=2\,AB\,(\underbrace{g\sin\alpha-\tfrac fm}_{\textstyle a})", taille=34)],
      "C'était l'accélération ! Les deux théorèmes racontent la même histoire : l'un avec la distance, l'autre avec le temps.", apres=0.8)

# ── La démarche ─────────────────────────────────────────────────────────
T.section("La démarche", "Ce n'est pas la formule qu'on retient, c'est la façon de la trouver.")
T.dit([efface("tout")], "Qu'est-ce qu'il faut garder de tout ça ? Pas les formules : la façon de les trouver. ", [ecrire("k1", 60, 130, "1.  Qu'est-ce que je cherche ? Est-ce qu'on parle du temps ?", taille=36)], "Un, je me demande ce que je cherche, et si le temps est dans l'histoire. C'est ça qui choisit l'outil. ",
      [ecrire("k2", 60, 230, "2.  Qu'est-ce qui attire l'objet ? Qu'est-ce qui le touche ?", taille=36)], "Deux, je cherche ce qui attire l'objet et ce qui le touche : ce sont mes forces. ", [ecrire("k3", 60, 330, "3.  Pour chaque terme : pourquoi vaut-il cela ?", taille=36)], "Et trois, pour chaque terme, je me demande pourquoi il vaut ça, avant de mettre des nombres.")
T.dit("À toi maintenant. On relance la même caisse, mais cette fois ", [ecrire("k4", 60, 460, "Et si on la lance vers le haut : quelle force change de sens ?", couleur="rouge", taille=36)], "vers le haut de la rampe. Une seule force change de sens. Laquelle ? Trouve-la, refais le tableau, et on en reparle dans l'exercice. À bientôt !")
