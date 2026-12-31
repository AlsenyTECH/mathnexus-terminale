# -*- coding: utf-8 -*-
"""Dynamique, solides reliés, en UNE vidéo : la table et la masse suspendue à fond, puis plan incliné, fil qui casse, remorque.
Valeurs : outils/verif_dynamique_suite.py."""
from math import cos, pi, sin
from prof import *

T = TUTO = Cours("dyn-poulie", "Les solides reliés")
P1, P2, R, TT = r"\textcolor{#bd1f2b}{\vec P_1}", r"\textcolor{#bd1f2b}{\vec P_2}", r"\textcolor{#0a7441}{\vec R_N}", r"\textcolor{#6c3483}{\vec T}"
YT = 250
A0, D0 = 790, 380
def table_(): return [ligne("tb", [[660, YT], [1050, YT]], "noir", 5, 0.3), ligne("pd", [[700, YT], [700, 520]], "noir", 4, 0.3), disque("po", 1060, YT - 12, 22, "noir", 0.3, fond="#fff")]
def un(x=A0): return mobile("a", x, YT - 3, "caisse", w=100, h=62, texte="3 kg", couleur="bleu", ancre=[1060, YT - 34], fy=31)
def deux(y=D0): return mobile("b", 1082, y, "caisse", w=76, h=60, texte="2 kg", couleur="orange", ancre=[1082, YT - 12], fy=60)

T.section("Le problème", "Deux objets, un fil : ils avancent ensemble.")
T.question("Quelle est l'accélération ? Quelle est la tension du fil ?")
T.montre(0.4, *table_(), un(), deux())
T.dit("Bonjour ! Une caisse de trois kilos est posée sur une table bien lisse. Un fil passe sur une poulie, et retient une masse de deux kilos. Je lâche : ", [suit("a", [[A0, YT - 3], [A0 + 90, YT - 3]], 1.1), suit("b", [[1082, D0], [1082, D0 + 90]], 1.1)], "tout se met à bouger. Quelle est l'accélération ? Et quelle est la tension du fil ?")
T.dit("Quand il y a deux objets, une seule question compte : quel système je choisis ? ", [suit("a", [[A0 + 90, YT - 3], [A0, YT - 3]], 0.6), suit("b", [[1082, D0 + 90], [1082, D0]], 0.6), ecrire("d1", 40, 95, "Un objet à la fois, un TCI par objet", couleur="rouge", taille=36)], "La réponse est simple : un objet à la fois. J'écris le théorème pour le premier, puis pour le second.")
T.dit("Et le fil, que nous dit-il ? Il ne s'allonge pas. Si la caisse avance d'un centimètre, la masse descend d'un centimètre. ", [ecrire("d2", 40, 165, "Fil inextensible : même accélération $a$", couleur="vert", taille=33)], "Donc elles ont la même accélération. Et comme le fil et la poulie ne pèsent rien, ", [ecrire("d3", 40, 220, "Fil et poulie sans masse : même tension $T$", couleur="vert", taille=33)], "le fil tire aussi fort des deux côtés. Écris ces deux phrases sur ta copie : elles valent des points.", apres=0.9)

T.section("Premier objet : la caisse", "TCI, puis projection dans le sens de son mouvement.")
T.question("Quelle est l'accélération ? Quelle est la tension du fil ?")
T.dit([efface(["d1", "d2", "d3"], d=0.4)], "La caisse d'abord. Trois forces : ", [vec("p1", A0, YT - 34, 0, 120, "P", "rouge", ind="1")], "son poids, ", [vec("r1", A0, YT - 34, 0, -110, "R", "vert", ind="N", lx=30)], "la réaction de la table, ", [vec("t1", A0, YT - 34, 130, 0, "T", "violet", ly=-14, lx=10)], "et le fil qui la tire. Théorème du centre d'inertie : ",
      [formule("a1", 40, 95, P1 + "+" + R + "+" + TT + r"=m_1\vec a", taille=35)], "la somme des trois égale m un a. Je projette sur le sens du mouvement : ", [formule("a2", 40, 155, r"0+0+T=m_1\,a", taille=34)], "zéro, zéro, T. Et sur la verticale : ", [formule("a3", 40, 210, r"-m_1g+R_N+0=0", taille=32, couleur="vert")], "la table porte la caisse, rien de plus.")
T.section("Second objet : la masse", "Son axe à elle descend.")
T.question("Quelle est l'accélération ? Quelle est la tension du fil ?")
T.dit("La masse, maintenant. Deux forces : ", [efface(["p1", "r1", "t1"], d=0.3), vec("p2", 1082, D0 - 28, 0, 130, "P", "rouge", ind="2"), vec("t2", 1082, D0 - 28, 0, -95, "T", "violet", lx=28, ly=26)], "son poids vers le bas, et le fil qui la retient, vers le haut. ", [formule("b1", 40, 285, P2 + "+" + TT + r"=m_2\vec a", taille=35)], "Poids plus tension égale m deux a. Elle descend, donc je prends un axe vers le bas : ",
      [formule("b2", 40, 345, r"m_2g-T=m_2\,a", taille=34)], "plus m deux g, moins T, égale m deux a. Le piège, c'est d'écrire T égale m deux g. Ce serait vrai si elle ne bougeait pas. Mais elle descend : c'est donc que le poids gagne.")
T.dit("Deux équations, deux inconnues, a et T. Regarde : dans l'une, plus T. Dans l'autre, moins T. ", [formule("c1", 40, 415, r"m_2g=(m_1+m_2)\,a", taille=34)], "Je les ajoute, et T disparaît. ", [formule("c2", 40, 480, r"a=\dfrac{m_2\,g}{m_1+m_2}=\dfrac{20}{5}=4\ \text{m/s}^2", taille=33, cadre="rouge")], "Il reste a égale m deux g, sur la masse totale. Vingt sur cinq, quatre. ",
      [formule("c3", 40, 590, r"T=m_1a=3\times4=12\ \text{N}", taille=33, couleur="rouge")], "Et T égale trois fois quatre, douze newtons. C'est moins que vingt, comme prévu.", apres=1.0)

T.section("Nouveau schéma : le plan incliné", "D'abord : dans quel sens ça part ?")
T.question("Plan incliné : dans quel sens ? Quelle accélération ?")
u = (cos(pi / 6), -sin(pi / 6)); BX, BY = 690, 500; TX, TY = BX + 400 * u[0], BY + 400 * u[1]
cx = lambda s: (BX + s * u[0], BY + s * u[1])
n = (-sin(pi / 6), -cos(pi / 6))
def bloc(s):
    c = cx(s); q = [(-46, 0), (46, 0), (46, 58), (-46, 58)]
    return [[c[0] + k * u[0] + h * n[0], c[1] + k * u[1] + h * n[1]] for k, h in q + q[:1]]
G = (cx(190)[0] + 29 * n[0], cx(190)[1] + 29 * n[1])
PX, PY = TX + 26, TY - 14
T.dit([efface(d=0.5), ligne("pl", [[BX, BY], [TX, TY], [TX, BY], [BX, BY]], "noir", 4, 0.5, fond="#e7e9ee", net=True), disque("po", PX, PY, 20, "noir", fond="#fff"), ligne("bl", bloc(190), "bleu", 3, 0.4, fond="#dfe6fb", net=True), ligne("f1", [[G[0] + 46 * u[0], G[1] + 46 * u[1]], [PX - 10, PY - 18]], "noir", 2.5, 0.3), mobile("b", PX + 20, 440, "caisse", w=70, h=58, texte="2 kg", couleur="orange", ancre=[PX + 20, PY], fy=58)],
      "On change de situation. Le premier solide est sur un plan incliné de trente degrés, et le plan frotte, avec quatre newtons. Les deux masses font deux kilos. Avant tout calcul : dans quel sens ça part ? ", [formule("s1", 40, 95, r"m_2g=20\ \text{N}\quad\text{contre}\quad m_1g\sin\alpha=10\ \text{N}", taille=30)],
      "D'un côté, vingt newtons. De l'autre, m un g sinus alpha, dix. L'écart dépasse le frottement : la masse descend, le solide monte.")
T.dit("Donc le frottement est vers le bas de la pente. Premier objet : ", [vec("P", *G, 0, 120, "P", "rouge", ind="1"), vec("R", *G, 100 * n[0], 100 * n[1], "R", "vert", ind="N", lx=-26), vec("t", *G, 95 * u[0], 95 * u[1], "T", "violet", ly=-20, lx=-8), vec("f", *G, -85 * u[0], -85 * u[1], "f", "orange", lx=-22)], "poids, réaction, tension, frottement. ", [formule("a1", 40, 160, P1 + "+" + R + "+" + TT + r"+\textcolor{#b15c00}{\vec f}=m_1\vec a", taille=33)],
      "Je projette le long de la pente, vers le haut : ", [formule("a2", 40, 220, r"-m_1g\sin\alpha+0+T-f=m_1a", taille=32)], "moins m un g sinus alpha, zéro, plus T, moins f. Second objet, vers le bas : ", [formule("b2", 40, 280, r"m_2g-T=m_2a", taille=32)], "m deux g moins T. J'ajoute : ", [formule("c1", 40, 345, r"a=\dfrac{m_2g-m_1g\sin\alpha-f}{m_1+m_2}", taille=33, cadre="rouge")], "T disparaît, et a égale m deux g, moins m un g sinus alpha, moins f, sur la masse totale. Avec les nombres : ", [formule("c1b", 40, 460, r"a=\dfrac{20-10-4}{4}=1{,}5\ \text{m/s}^2", taille=32)], "six sur quatre, un virgule cinq.", apres=0.9)

T.section("Le fil casse", "Plus de fil, plus de T : on refait un TCI. La vitesse, elle, ne change pas d'un coup.")
T.question("Le fil casse : quelle distance parcourt-il encore ?")
T.dit("Et si le fil casse, deux secondes après le départ ? ", [efface(["t", "f1", "b", "s1", "a1", "a2", "b2", "c1", "c1b"], d=0.4)], "Plus de tension. Mais attention : le solide ne s'arrête pas ! À ce moment-là, il a une vitesse : ", [formule("s1", 40, 95, r"v=a\,t=1{,}5\times2=3\ \text{m/s}", taille=32)], "trois mètres par seconde. Il continue donc de monter. Nouveau théorème, sans T : ",
      [formule("a1", 40, 160, P1 + "+" + R + r"+\textcolor{#b15c00}{\vec f}=m_1\vec a", taille=34), formule("a2", 40, 220, r"-m_1g\sin\alpha+0-f=m_1a'", taille=32)], "moins m un g sinus alpha, moins f. ", [formule("c1", 40, 280, r"a'=-\left(g\sin\alpha+\dfrac{f}{m_1}\right)=-7\ \text{m/s}^2", taille=33, couleur="rouge")], "Je divise par la masse : a prime égale moins, g sinus alpha plus f sur m un. Moins sept : il est freiné, il s'arrête un peu plus haut, ",
      [formule("c2", 40, 390, r"d=\dfrac{\Delta(v^2)}{2a'}=\dfrac{0-v^2}{2a'}=\dfrac{-9}{-14}\approx0{,}64\ \text{m}", taille=32)], "après soixante-quatre centimètres, puis il redescend.", apres=1.0)

T.section("La remorque", "Même idée : je choisis l'objet qui m'arrange.")
T.question("Quelle force dans l'attache ? Quelle force motrice ?")
T.dit([efface(d=0.5), trait("sol", 640, 400, 1250, 400, couleur="noir"), mobile("r", 780, 400, "caisse", w=120, h=70, texte="500 kg", couleur="orange", taille=22), mobile("v", 1040, 400, "caisse", w=170, h=90, texte="1000 kg", couleur="bleu", taille=22), ligne("ba", [[840, 370], [955, 370]], "noir", 5), vec("t", 840, 340, 95, 0, "T", "violet", lx=10, ly=-12), vec("f", 720, 385, -70, 0, "f", "orange", ind="2", lx=-16, ly=-14)],
      "Dernière situation : une voiture tire une remorque, avec une accélération d'un mètre par seconde au carré. Quelle force dans l'attache ? Je prends la remorque toute seule : ", [formule("a1", 40, 95, r"T-f_2=m_2a\ \Rightarrow\ T=m_2a+f_2", taille=32, couleur="violet"), formule("a1b", 40, 150, r"T=500+150=650\ \text{N}", taille=32)], "T moins le frottement égale m deux a. Donc T égale m deux a plus f deux : six cent cinquante newtons. Et pour la force du moteur ? Je prends les deux ensemble : ",
      [formule("a2", 40, 230, r"F-f_1-f_2=(m_1+m_2)\,a", taille=32), formule("a2b", 40, 285, r"F=(m_1+m_2)\,a+f_1+f_2", taille=32, couleur="violet"), formule("a3", 40, 340, r"F=1500+450=1950\ \text{N}", taille=32, couleur="rouge")], "l'attache est alors à l'intérieur, elle ne compte plus.", apres=1.0)

T.section("À retenir", "Un objet, un TCI. Puis j'ajoute.")
T.dit([efface(d=0.5)], "On résume. ", [ecrire("k1", 40, 100, "1. Le sens du mouvement", taille=36)], "Je cherche d'abord dans quel sens ça part. ", [ecrire("k2", 40, 160, "2. Un TCI par objet, avec un axe dans le sens de son mouvement", taille=36)], "J'écris un théorème par objet, avec un axe dans le sens de son mouvement. ", [ecrire("k3", 40, 220, "3. J'ajoute les équations : $T$ disparaît, je trouve $a$", taille=36)], "J'ajoute : T disparaît, et je trouve a. ",
      [ecrire("k4", 40, 280, "4. Je reviens à un seul objet pour trouver $T$", taille=36)], "Puis je reviens à un seul objet pour trouver T. ", [ecrire("k5", 40, 370, "Le fil casse ou se détend : T = 0, et je recommence.", couleur="rouge", taille=36)], "Et si le fil casse, T vaut zéro, et je recommence. À toi de jouer, à bientôt !")
