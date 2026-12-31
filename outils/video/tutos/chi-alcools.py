# -*- coding: utf-8 -*-
"""Chimie organique, les alcools, en UNE vidéo : quatre flacons, la classe, le nom, l'hydratation à fond, la masse, puis la déshydratation.
Valeurs : outils/verif_chimie_organique.py."""
from prof import *

T = TUTO = Cours("chi-alcools", "Les alcools")
J = "#ffe08a"   # le carbone fonctionnel


def flacon(i, x, y):
    return [ligne(i, [[x - 14, y - 78], [x - 14, y - 40], [x - 46, y - 14], [x - 46, y + 62], [x + 46, y + 62], [x + 46, y - 14], [x + 14, y - 40], [x + 14, y - 78], [x - 14, y - 78]], "noir", 4, 0.7, fond="#eef2fd"),
            ecrire(i + "t", x - 9, y - 12, "?", couleur="rose", taille=46, gras=True, d=0.4)]


F1 = lambda x=70, y=190: molecule("m", x, y, {"a": (0, 0, "CH3"), "b": (1, 0, "CH2"), "c": (2, 0, "CH2"), "d": (3, 0, "CH2"), "o": (4, 0, "OH", "rouge")}, ["ab", "bc", "cd", "do"])
F2 = lambda x=720, y=190: molecule("n", x, y, {"a": (0, 0, "CH3"), "b": (1, 0, "CH2"), "c": (2, 0, "CH"), "d": (3, 0, "CH3"), "o": (2, 1, "OH", "rouge")}, ["ab", "bc", "cd", "co"])
F3 = lambda x=70, y=470: molecule("p", x, y, {"a": (0, 0, "CH3"), "b": (1, 0, "CH"), "c": (2, 0, "CH2"), "o": (3, 0, "OH", "rouge"), "m": (1, 1, "CH3")}, ["ab", "bc", "co", "bm"])
F4 = lambda x=768, y=470: molecule("q", x, y, {"a": (0, 0, "CH3"), "b": (1, 0, "C"), "c": (2, 0, "CH3"), "o": (1, 1, "OH", "rouge"), "m": (1, -1, "CH3")}, ["ab", "bc", "bo", "bm"])
def doigt(i, x, y, t): return atome(i, x, y, t, "noir", fond=J)

# ─────────────────────────────── 1. Les flacons
T.section("Le problème", "Une seule formule brute, quatre alcools différents.")
T.question("Qui sont ces quatre alcools ?")
T.montre(0.4, *flacon("f1", 250, 260), *flacon("f2", 500, 260), *flacon("f3", 750, 260), *flacon("f4", 1000, 260))
T.dit("Bonjour ! Voici quatre flacons sans étiquette. On sait une seule chose : dans les quatre, il y a un alcool, et c'est toujours la même formule brute : ", [formule("fb", 520, 370, r"\mathrm{C_4H_{10}O}", taille=48, cadre="bleu")], "quatre carbones, dix hydrogènes, un oxygène. Pourtant, ce sont quatre liquides différents. ",
      [ecrire("p1", 330, 480, "1. Les reconnaître et les nommer", couleur="noir"), ecrire("p2", 330, 530, "2. Les fabriquer, et calculer une masse", couleur="noir"), ecrire("p3", 330, 580, "3. Revenir en arrière", couleur="noir")], "Aujourd'hui, on apprend à les reconnaître, à les nommer, et à les fabriquer. C'est la base de toute la chimie organique du bac.")

# ─────────────────────────────── 2. La classe
T.section("La classe", "Je compte les carbones attachés au carbone qui porte OH.")
T.question("Primaire, secondaire ou tertiaire ?")
T.dit([efface(d=0.4), *F1()], "Premier alcool : quatre carbones en ligne, et au bout, le groupe O H. C'est ce groupe qui fait l'alcool. Alors je mets le doigt sur le carbone qui le porte. ", [doigt("m1", 70 + 3 * DX, 190, "CH2")], "On l'appelle le carbone fonctionnel. Et je pose une seule question : combien de carbones sont attachés à lui ? ",
      [entoure("e1", 70 + 2 * DX - 34, 166, 68, 48, couleur="rose")], "Ici, un seul. L'alcool est primaire. ", [ecrire("c1", 90, 232, "1 carbone voisin : primaire", couleur="rose", taille=32)], "Attention, je ne compte pas les hydrogènes, et je ne compte pas les carbones plus loin. Seulement les voisins directs.")
T.dit("Deuxième alcool : ", [*F2()], "même chaîne, mais O H est descendu d'un cran. ", [doigt("n1", 720 + 2 * DX, 190, "CH")], "Le doigt sur le carbone qui le porte. Ses voisins : ", [entoure("e2", 720 + DX - 34, 166, 68, 48, couleur="rose"), entoure("e3", 720 + 3 * DX - 34, 166, 68, 48, couleur="rose")], "un à gauche, un à droite. Deux carbones : ", [ecrire("c2", 730, 232, "2 carbones voisins : secondaire", couleur="rose", taille=32)], "l'alcool est secondaire.")
T.dit("Troisième. ", [*F3()], "Cette fois, la chaîne a une branche. Est-ce que ça change la classe ? Le doigt sur le bon carbone : ", [doigt("p1", 70 + 2 * DX, 470, "CH2"), entoure("e4", 70 + DX - 34, 446, 68, 48, couleur="rose")], "un seul voisin. ", [ecrire("c3", 90, 512, "1 carbone voisin : primaire", couleur="rose", taille=32)], "Primaire. La branche est sur le carbone d'à côté : elle ne compte pas. C'est le piège classique.")
T.dit("Et le quatrième : ", [*F4()], "ici, le carbone du centre porte O H, ", [doigt("q1", 768 + DX, 470, "C"), entoure("e5", 768 - 34, 446, 68, 48, couleur="rose"), entoure("e6", 768 + 2 * DX - 34, 446, 68, 48, couleur="rose"), entoure("e7", 768 + DX - 34, 530, 68, 48, couleur="rose")], "et trois carbones autour de lui. ", [ecrire("c4", 760, 596, "3 carbones voisins : tertiaire", couleur="rose", taille=32)], "Tertiaire. Et un quatrième voisin ? Impossible : un carbone fait quatre liaisons, et O H en prend déjà une.", apres=1.0)

# ─────────────────────────────── 3. Le nom
T.section("Le nom", "La chaîne la plus longue qui porte OH, numérotée du côté de OH.")
T.question("Comment s'appelle cet alcool ?")
X, Y = 110, 230
T.dit([efface(d=0.4), *molecule("m", X, Y, {"a": (0, 0, "CH3"), "b": (1, 0, "CH2"), "c": (2, 0, "CH"), "d": (3, 0, "CH2"), "o": (4, 0, "OH", "rouge"), "m": (2, 1, "CH3", "violet")}, ["ab", "bc", "cd", "do", "cm"])], "Maintenant, le nom. Je prends un alcool un peu plus grand, à cinq carbones. Trois gestes. Premier geste : je cherche la chaîne la plus longue qui contient le carbone fonctionnel. ",
      [ligne("ch", [[X - 40, Y - 34], [X + 3 * DX + 42, Y - 34], [X + 3 * DX + 42, Y + 34], [X - 40, Y + 34], [X - 40, Y - 34]], "bleu", 3, 1.0, tirets=True), ecrire("n1", 660, 120, "4 carbones : butan", couleur="bleu", taille=38)], "Quatre carbones : ce sera un butane, donc « butan ».")
T.dit("Deuxième geste : je la numérote. De quel côté ? Du côté le plus proche de O H, ", [*[ecrire("k%d" % i, X + (4 - i) * DX - 8, Y + 38, str(i), couleur="rose", taille=36, d=0.3) for i in (1, 2, 3, 4)]], "pour que O H ait le plus petit numéro : un, deux, trois, quatre. O H est donc en position un. ", [ecrire("n2", 660, 180, "OH en position 1 : 1-ol", couleur="rouge", taille=38)], "La terminaison sera : un, ol.")
T.dit("Troisième geste : la branche. C'est un groupe méthyle, ", [ecrire("n3", 660, 240, "la branche, en 2 : 2-méthyl", couleur="violet", taille=38)], "sur le carbone numéro deux. Et je rassemble, dans l'ordre : la branche, la chaîne, la fonction. ", [ecrire("n4", 660, 330, "2-méthylbutan-1-ol", taille=50, cadre="rouge")], "Deux méthyl butan un ol. ",
      [ecrire("l1", 110, 440, "Nos quatre flacons :", couleur="noir", taille=36), table("t", 110, 492, [["butan-1-ol", "butan-2-ol", "2-méthylpropan-1-ol", "2-méthylpropan-2-ol"], ["primaire", "secondaire", "primaire", "tertiaire"]], taille=29)], "Et avec les mêmes gestes, voilà les noms de nos quatre flacons. Mets la vidéo en pause, et vérifie que tu les retrouves.", apres=2.2)

# ─────────────────────────────── 4. L'hydratation
T.section("Fabriquer un alcool", "Alcène + eau : une addition. Rien ne part.")
T.question("Où se fixent H et OH ?")
X, Y = 110, 210
xc, xd, xh, xo = X + 2 * DX, X + 3 * DX, 640, 640 + DX
T.dit([efface(d=0.4), *molecule("m", X, Y, {"a": (0, 0, "CH3"), "b": (1, 0, "CH2"), "c": (2, 0, "CH", "vert"), "d": (3, 0, "CH2", "vert")}, ["ab", "bc", "cd="]), ecrire("nm", 200, 250, "but-1-ène", couleur="vert", taille=32)], "Comment fabriquer un alcool ? On part d'un alcène : une molécule qui a une double liaison entre deux carbones. Voici le but un ène. ",
      [ecrire("pl", 505, 184, "+", couleur="noir", taille=46), *liaison("ho", xh, Y, xo, Y), atome("h", xh, Y, "H", "orange"), atome("o", xo, Y, "OH", "rouge"), ecrire("ne", 650, 250, "eau", couleur="bleu", taille=32)], "Et on ajoute de l'eau. L'eau, je l'écris H, puis O H : tu vas voir pourquoi.")
T.dit("Qu'est-ce qui casse ? Deux choses. Dans l'alcène, une des deux liaisons s'ouvre : ", [efface(["mcdb"], d=0.6)], "chaque carbone a maintenant une main libre. Et dans l'eau, ", [*casse("x", xh, Y, xo, Y)], "la liaison entre H et O H casse. ", [ecrire("s1", 860, 150, "Ce qui casse :", couleur="orange", taille=34), ecrire("s2", 860, 195, "une liaison de C=C, et H–OH", couleur="noir", taille=32)], "Maintenant, H prend une main, O H prend l'autre. Rien ne part : ", [ecrire("s3", 860, 255, "Ce qui part : rien", couleur="orange", taille=34), ecrire("s4", 860, 300, "C'est une addition.", couleur="noir", taille=32)], "c'est une addition.")
T.dit("Oui, mais qui va où ? Il y a deux possibilités. La règle, c'est que H va là où il y a déjà le plus de H. ", [ecrire("r1", 110, 330, "H va sur le carbone qui a déjà le plus de H.", taille=38, cadre="vert")], "Regarde : ce carbone-ci en a deux, ", [entoure("z1", xd - 36, Y - 26, 72, 52, couleur="orange")], "celui-là, un seul. Donc H va au bout, ",
      [efface(["ho", "x1", "x2", "z1", "pl", "ne"], d=0.3), bouge("h", xd, Y - DY, d=0.9)], "et O H sur l'autre. ", [bouge("o", xc, Y - DY, d=0.9)], "Les nouvelles liaisons se forment. ", [*liaison("l1", xc, Y - DY + 24, xc, Y - 24, "bleu", 6), *liaison("l2", xd, Y - DY + 24, xd, Y - 24, "bleu", 6), colore("mc", "noir"), colore("md", "noir"), efface(["mcd"], d=0.1), *liaison("mcd2", xc, Y, xd, Y, d=0.1), efface(["nm"], d=0.3), ecrire("nn", 200, 250, "butan-2-ol : majoritaire", couleur="rose", taille=34)], "O H est sur le carbone numéro deux : c'est le butan deux ol. Un alcool secondaire. On dit qu'il est majoritaire.")
T.dit("Et l'autre possibilité ? Elle existe aussi, mais en petite quantité : ", [*molecule("w", X, 500, {"a": (0, 0, "CH3"), "b": (1, 0, "CH2"), "c": (2, 0, "CH2"), "d": (3, 0, "CH2"), "o": (4, 0, "OH", "rouge")}, ["ab", "bc", "cd", "do"]), ecrire("wn", 200, 535, "butan-1-ol : minoritaire", couleur="gris", taille=32)], "c'est le butan un ol, minoritaire. Retiens : on obtient surtout l'alcool de la classe la plus élevée. ",
      "Dernière chose : à froid, il ne se passe presque rien, car la double liaison ne s'ouvre pas toute seule. ", [ecrire("q1", 640, 460, "Lente : catalyseur (acide sulfurique dilué) et chauffage", couleur="noir", taille=31), ecrire("q2", 640, 510, "Limitée : l'alcool peut reperdre son eau", couleur="noir", taille=31)], "On ajoute donc un peu d'acide sulfurique, le catalyseur, et on chauffe. Et la réaction est limitée : une partie de l'alcool redonne l'alcène.")
T.dit([efface(d=0.4), *molecule("s", 160, 220, {"a": (0, 0, "CH3"), "b": (1, 0, "CH", "vert"), "c": (2, 0, "CH", "vert"), "d": (3, 0, "CH3")}, ["ab", "bc=", "cd"]), ecrire("sn", 260, 260, "but-2-ène", couleur="vert", taille=32)], "Et si la double liaison est au milieu ? Voici le but deux ène. Il est symétrique : à gauche ou à droite, c'est pareil. ", [fleche("sf", 520, 220, 640, 220, couleur="noir"), *molecule("t", 720, 220, {"a": (0, 0, "CH3"), "b": (1, 0, "CH2"), "c": (2, 0, "CH"), "d": (3, 0, "CH3"), "o": (2, 1, "OH", "rouge")}, ["ab", "bc", "cd", "co"]), ecrire("tn", 800, 260, "butan-2-ol, et rien d'autre", couleur="rose", taille=34)], "Donc on obtient un seul alcool. ",
      [ecrire("b1", 160, 380, "Au bac : « on obtient un seul alcool »", couleur="noir", taille=40), ecrire("b2", 160, 440, "donc l'alcène est symétrique.", couleur="rouge", taille=42)], "Au bac, quand tu lis « l'hydratation donne un seul alcool », l'énoncé te souffle que l'alcène est symétrique.", apres=1.0)

# ─────────────────────────────── 5. La masse
T.section("La masse obtenue", "On passe toujours par les moles.")
T.question("Quelle masse m' de butan-2-ol obtient-on ?")
T.dit([efface(d=0.4), formule("e0", 40, 100, r"\underset{m,\ M}{\mathrm{C_4H_8}}+\mathrm{H_2O}\longrightarrow\underset{m',\ M'}{\mathrm{C_4H_{10}O}}", taille=38)], "Combien d'alcool obtient-on ? L'équation dit : une mole d'alcène donne une mole d'alcool. Des moles, pas des grammes ! Donc premier pas, je passe de la masse aux moles : ", [formule("e1", 40, 210, r"n=\dfrac{m}{M}", taille=38)], "n égale petit m sur grand M, avec la masse molaire de l'alcène.")
T.dit("Si tout réagissait, j'aurais n moles d'alcool. Mais la réaction est limitée. Je n'en récupère qu'une partie, et cette partie, c'est le rendement, êta. ", [formule("e2", 40, 320, r"n'=\eta\times n", taille=38)], "Donc n prime égale êta fois n. Il reste à revenir en grammes, ", [formule("e3", 40, 395, r"m'=n'\times M'", taille=38)], "avec, cette fois, la masse molaire de l'alcool. Je remplace, et j'ai toute la formule : ", [formule("e4", 40, 480, r"m'=\eta\times\dfrac{m}{M}\times M'", taille=42, cadre="rouge")], "êta, fois petit m sur grand M, fois M prime de l'alcool.")
T.dit("Les nombres, seulement maintenant. Quatorze grammes de butène, un rendement de quatre-vingts pour cent, ", [table("d", 700, 215, [["$m$", "14 g"], ["$M$ (alcène)", "56 g/mol"], ["$M'$ (alcool)", "74 g/mol"], ["$\\eta$", "80 %"]], taille=30)], "et les deux masses molaires. Quatorze sur cinquante-six, ça fait zéro virgule vingt-cinq. ", [formule("e5", 700, 440, r"m'=0{,}8\times\dfrac{14}{56}\times74", taille=36), formule("e6", 700, 540, r"m'=14{,}8\ \mathrm{g}", taille=40, couleur="rouge")],
      "Fois zéro virgule huit, fois soixante-quatorze : quatorze virgule huit grammes. Et ne fais jamais quatorze fois zéro virgule huit : l'alcool a gagné une molécule d'eau, il n'a plus la même masse molaire.", apres=1.0)

# ─────────────────────────────── 6. La déshydratation
T.section("Revenir en arrière", "OH part avec un H du carbone voisin.")
T.question("Déshydratation : quel alcène obtient-on ?")
X, Y = 150, 260
b, c = X + DX, X + 2 * DX
T.dit([efface(d=0.4), *molecule("m", X, Y, {"a": (0, 0, "CH3"), "b": (1, 0, "CH"), "c": (2, 0, "CH"), "d": (3, 0, "CH3"), "h": (1, 1, "H", "orange"), "o": (2, 1, "OH", "rouge")}, ["ab", "bc", "cd", "bh", "co"]), ecrire("nm", 250, 300, "butan-2-ol", couleur="noir", taille=32)], "Et si on veut faire le chemin inverse ? On prend l'alcool, et on lui enlève de l'eau. C'est la déshydratation. O H part : ", [*casse("x", c, Y - DY, c, Y)], "cette liaison casse. Mais O H tout seul, ce n'est pas de l'eau. Il lui faut un H. Il le prend sur un carbone voisin : ", [*casse("y", b, Y - DY, b, Y)], "cette liaison casse aussi. ")
T.dit("L'eau s'en va, ", [efface(["mbh", "mco", "x1", "x2", "y1", "y2"], d=0.3), bouge("mh", 640, 130, d=1.1), bouge("mo", 692, 130, d=1.1), ecrire("ea", 740, 106, "l'eau s'en va", couleur="bleu", taille=34)], "et les deux carbones, qui ont chacun une main libre, se la donnent : ", [efface(["mbc"], d=0.2), *liaison("db", b, Y, c, Y, "vert", 4, double=True), colore("mb", "vert"), colore("mc", "vert"), efface(["nm"], d=0.3), ecrire("nn", 250, 300, "but-2-ène", couleur="vert", taille=34)], "voilà la double liaison. On a fabriqué du but deux ène. ",
      [ecrire("s1", 640, 200, "Ce qui casse : C–OH, et C–H sur le carbone voisin", couleur="noir", taille=31), ecrire("s2", 640, 245, "Ce qui part : une molécule d'eau", couleur="noir", taille=31), ecrire("s3", 640, 290, "Conditions : alumine, 350 °C", couleur="noir", taille=31), formule("eq", 640, 345, r"\mathrm{C_4H_{10}O\longrightarrow C_4H_8+H_2O}", taille=32)], "On fait passer l'alcool en vapeur sur de l'alumine, à trois cent cinquante degrés.")
T.dit("Mais le carbone fonctionnel avait un autre voisin, le C H trois du bout. H pouvait aussi partir de là. ", [*molecule("w", X, 450, {"a": (0, 0, "CH3"), "b": (1, 0, "CH2"), "c": (2, 0, "CH", "vert"), "d": (3, 0, "CH2", "vert")}, ["ab", "bc", "cd="]), ecrire("wn", 230, 490, "but-1-ène : minoritaire", couleur="gris", taille=32)], "On obtient donc aussi un peu de but un ène. Lequel est majoritaire ? ", [ecrire("nr", 390, 300, ": majoritaire", couleur="rose", taille=34), ecrire("r1", 640, 450, "Majoritaire : la double liaison", couleur="rose", taille=36), ecrire("r2", 640, 495, "qui porte le moins de H.", couleur="rose", taille=36)], "Celui dont la double liaison porte le moins de H : le but deux ène.", apres=1.0)

# ─────────────────────────────── 7. À retenir
T.section("À retenir", "Hydratation : l'eau s'ajoute. Déshydratation : l'eau s'en va.")
T.question("")
T.dit([efface(d=0.4)], "On résume. ", [table("t", 60, 110, [["Quelle classe ?", "je compte les carbones attachés au carbone qui porte OH"], ["Quel nom ?", "la chaîne la plus longue, numérotée du côté de OH"], ["Hydratation", "H va où il y a déjà le plus de H ; un seul alcool si l'alcène est symétrique"], ["Déshydratation", "OH part avec un H du carbone voisin ; alumine, 350 °C"], ["Quelle masse ?", "$m'=\\eta\\times\\frac{m}{M}\\times M'$"]], entetes=["La question", "Ce que je fais"], taille=29)],
      "La classe : je compte les carbones voisins. Le nom : la chaîne la plus longue, numérotée du côté de O H. L'hydratation ajoute l'eau, la déshydratation l'enlève. Et pour une masse, je passe par les moles. ",
      [ecrire("z", 60, 500, "Prochaine étape : l'oxydation dira qui est dans chaque flacon.", couleur="rouge", taille=38)], "Il reste un mystère : lequel de nos quatre alcools est dans quel flacon ? C'est l'oxydation qui va nous le dire, dans la prochaine étape. À toi de jouer, à bientôt !")
