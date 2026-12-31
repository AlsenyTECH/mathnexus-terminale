# -*- coding: utf-8 -*-
"""Chimie organique, l'oxydation ménagée, en UNE vidéo : l'enquête sur les quatre flacons sert de fil. Ce qui part, défaut ou excès, équilibrer, tests.
Valeurs : outils/verif_chimie_organique.py."""
from prof import *

T = TUTO = Cours("chi-oxydation", "L'oxydation ménagée")
J, OR, VE = "#ffe08a", "#f7b267", "#9ad3ae"   # carbone fonctionnel, dichromate, chrome trois


def flacon(i, x, y, fond="#eef2fd", nom="", d=0.6):
    g = [ligne(i, [[x - 14, y - 78], [x - 14, y - 40], [x - 46, y - 14], [x - 46, y + 62], [x + 46, y + 62], [x + 46, y - 14], [x + 14, y - 40], [x + 14, y - 78], [x - 14, y - 78]], "noir", 4, d, fond=fond, net=True)]
    return g + ([ecrire(i + "n", x - 10, y + 72, nom, couleur="noir", taille=36, d=0.3)] if nom else [])


FX = [250, 500, 750, 1000]
CR = r"\mathrm{Cr_2O_7^{2-}}"

# ─────────────────────────────── 1. L'enquête
T.section("L'enquête", "L'orange devient vert : l'alcool a réagi.")
T.question("Qui est dans chaque flacon ?")
T.montre(0.4, *[g for i, x in enumerate(FX) for g in flacon("f%d" % i, x, 230, nom=str(i + 1))])
T.dit("Bonjour ! On retrouve nos quatre flacons, avec leurs quatre alcools à quatre carbones. On sait les nommer, mais on ne sait toujours pas lequel est dans quel flacon. Alors on mène l'enquête. Dans chacun, je verse une solution orange : ", [*[g for i, x in enumerate(FX) for g in flacon("g%d" % i, x, 230, OR)]], "du dichromate de potassium, en milieu acide. C'est un oxydant. Et j'attends. ",
      [*[g for i, x in enumerate(FX) if i for g in flacon("h%d" % i, x, 230, VE, d=1.2)]], "Trois flacons deviennent verts. Mais le premier, ", [entoure("en", 190, 140, 120, 165, couleur="rose")], "lui, reste orange. Pourquoi ?")
T.dit("Voilà le programme : ", [ecrire("p1", 330, 400, "1. Pourquoi un alcool ne réagit pas", couleur="noir"), ecrire("p2", 330, 450, "2. Ce que deviennent les autres", couleur="noir"), ecrire("p3", 330, 500, "3. Équilibrer l'équation", couleur="noir"), ecrire("p4", 330, 550, "4. Conclure l'enquête, avec les tests", couleur="noir")],
      "comprendre ce qui se passe dans la molécule, écrire l'équation, et mettre un nom sur chaque flacon. C'est exactement ce qu'on te demande au bac.")

# ─────────────────────────────── 2. Ce qui part
T.section("Ce qui part", "Deux H : celui de OH, et un H du carbone fonctionnel.")
T.question("Que perd un alcool quand on l'oxyde ?")
X, Y = 110, 280
c = X + 2 * DX
T.dit([efface(d=0.4), *molecule("m", X, Y, {"a": (0, 0, "CH3"), "b": (1, 0, "CH2"), "c": (2, 0, "C"), "d": (3, 0, "CH3"), "o": (2, 1, "O", "rouge"), "h": (3, 1, "H", "orange"), "g": (2, -1, "H", "orange")}, ["ab", "bc", "cd", "co", "oh", "cg"]), ecrire("nm", 80, 370, "butan-2-ol", couleur="noir", taille=32)], "Prenons le butan deux ol. Je dessine tout, même les hydrogènes. ", [atome("mc", c, Y, "C", "noir", fond=J)], "Voici le carbone fonctionnel. Il porte O H, et il porte aussi un H.")
T.dit("L'oxydant arrive, et il arrache deux H. Le premier, c'est celui du groupe O H : ", [*casse("x", c, Y - DY, c + DX, Y - DY)], "cette liaison casse. Le deuxième, c'est celui du carbone fonctionnel : ", [*casse("y", c, Y, c, Y + DY)], "elle casse aussi. Les deux H s'en vont, ", [efface(["moh", "mcg", "x1", "x2", "y1", "y2"], d=0.3), bouge("mh", 640, 130, d=1.0), bouge("mg", 680, 130, d=1.0), ecrire("s1", 715, 106, "deux H s'en vont", couleur="orange", taille=34)], "et le carbone et l'oxygène, qui ont chacun une main libre, se la donnent. ",
      [efface(["mco"], d=0.2), *liaison("db", c, Y, c, Y - DY, "orange", 4, double=True), colore("mo", "orange"), efface(["nm"], d=0.3), ecrire("nn", 110, 330, "butanone : une cétone", couleur="rose", taille=34)], "Une double liaison C, O : c'est une cétone, la butanone. La chaîne de carbones, elle, n'a pas bougé. ", [ecrire("s2", 640, 190, "La chaîne reste entière :", couleur="noir", taille=34), ecrire("s3", 640, 235, "l'oxydation est ménagée.", couleur="noir", taille=34)], "C'est pour ça qu'on dit : oxydation ménagée.")
T.dit("Et maintenant, le tertiaire. ", [*molecule("q", 760, 460, {"a": (0, 0, "CH3"), "b": (1, 0, "C"), "c": (2, 0, "CH3"), "o": (1, 1, "OH", "rouge"), "m": (1, -1, "CH3")}, ["ab", "bc", "bo", "bm"]), atome("qb", 760 + DX, 460, "C", "noir", fond=J)], "Regarde son carbone fonctionnel : trois carbones, et O H. Où est le H à arracher ? Il n'y en a pas. ", [ecrire("s4", 640, 590, "Aucun H sur ce carbone : pas de réaction", couleur="rose", taille=36)], "Donc il ne réagit pas. Première conclusion : ", [ecrire("s5", 110, 450, "Flacon 1 : l'alcool tertiaire,", couleur="rouge", taille=38), ecrire("s6", 110, 500, "2-méthylpropan-2-ol", couleur="rouge", taille=38)], "le flacon numéro un, resté orange, contient l'alcool tertiaire, le deux méthyl propane deux ol.", apres=1.0)

# ─────────────────────────────── 3. Le primaire
T.section("L'alcool primaire", "En défaut : aldéhyde. En excès : directement l'acide.")
T.question("Alcool primaire : aldéhyde ou acide ?")
T.dit([efface(d=0.4), *molecule("m", 400, 140, {"a": (0, 0, "CH3"), "b": (1, 0, "CH2"), "c": (2, 0, "CH2"), "d": (3, 0, "CH2"), "o": (4, 0, "OH", "rouge")}, ["ab", "bc", "cd", "do"]), atome("md", 400 + 3 * DX, 140, "CH2", "noir", fond=J), ecrire("nm", 520, 172, "butan-1-ol", couleur="noir", taille=32)], "L'alcool primaire, maintenant. Son carbone fonctionnel porte deux H. Il peut donc aller plus loin que les autres. Et ce qui décide, c'est la quantité d'oxydant. ",
      [fleche("f1", 480, 225, 300, 310, couleur="noir"), ecrire("t1", 210, 225, "en défaut", couleur="gris", taille=36), *molecule("u", 90, 450, {"a": (0, 0, "CH3"), "b": (1, 0, "CH2"), "c": (2, 0, "CH2"), "d": (3, 0, "C", "orange"), "o": (3, 1, "O", "orange"), "h": (4, 0, "H")}, ["ab", "bc", "cd", "dh"]), *liaison("uX", 90 + 3 * DX, 450 - 26, 90 + 3 * DX, 450 - DY + 26, "orange", 4, double=True), ecrire("un", 130, 490, "butanal : un aldéhyde", couleur="rose", taille=36)],
      "Si l'oxydant est en défaut, il n'y en a pas assez : l'alcool perd deux H, et on s'arrête à l'aldéhyde. Ici, le butanal.")
T.dit("Si l'oxydant est en excès, ", [fleche("f2", 760, 225, 930, 310, couleur="noir"), ecrire("t2", 880, 235, "en excès", couleur="rouge", taille=38), *molecule("v", 700, 450, {"a": (0, 0, "CH3"), "b": (1, 0, "CH2"), "c": (2, 0, "CH2"), "d": (3, 0, "C", "violet"), "o": (3, 1, "O", "violet"), "h": (4, 0, "OH", "violet")}, ["ab", "bc", "cd", "dh"]), *liaison("vX", 700 + 3 * DX, 450 - 26, 700 + 3 * DX, 450 - DY + 26, "violet", 4, double=True), ecrire("vn", 730, 490, "acide butanoïque : un acide carboxylique", couleur="rose", taille=34)],
      "on écrit directement l'acide carboxylique. Ici, l'acide butanoïque. ", [ecrire("w", 250, 575, "Je cherche dans l'énoncé : « en défaut » ou « en excès » ?", couleur="rouge", taille=40)], "Donc, dans l'énoncé, tu cherches deux mots : en défaut, ou en excès. Et pour le secondaire ? Peu importe : c'est toujours une cétone.", apres=1.0)

# ─────────────────────────────── 4. Équilibrer
T.section("Équilibrer", "Autant d'électrons cédés que d'électrons captés.")
T.question("Comment équilibrer l'équation ?")
T.dit([efface(d=0.4), ecrire("a0", 40, 90, "L'alcool cède :", couleur="noir", taille=32), formule("a1", 40, 130, r"\mathrm{C_4H_{10}O\longrightarrow C_4H_8O+2\,H^++2\,e^-}", taille=36)], "On équilibre l'oxydation du butan deux ol. Deux demi-équations. D'abord l'alcool. Il perd deux H. Mais un H, c'est un H plus, et un électron. Donc deux H plus, et deux électrons. ",
      [ecrire("b0", 40, 205, "L'oxydant capte :", couleur="noir", taille=32), formule("b1", 40, 245, CR + r"\longrightarrow\mathrm{2\,Cr^{3+}}", taille=36)], "Ensuite l'oxydant. L'ion dichromate, orange, devient l'ion chrome trois plus, vert. Il y a deux chromes à gauche, donc deux à droite.")
T.dit("Les oxygènes, je les équilibre avec de l'eau : ", [efface(["b1"], d=0.2), formule("b2", 40, 245, CR + r"\longrightarrow\mathrm{2\,Cr^{3+}+7\,H_2O}", taille=36)], "sept oxygènes, donc sept molécules d'eau. Les hydrogènes, avec des H plus : ", [efface(["b2"], d=0.2), formule("b3", 40, 245, CR + r"{}+\mathrm{14\,H^+\longrightarrow2\,Cr^{3+}+7\,H_2O}", taille=36)], "quatorze. Et les charges, avec des électrons. À gauche, moins deux plus quatorze : douze. À droite, deux fois trois : six. Il faut donc six électrons à gauche. ",
      [efface(["b3"], d=0.2), formule("b4", 40, 245, CR + r"{}+\mathrm{14\,H^++6\,e^-\longrightarrow2\,Cr^{3+}+7\,H_2O}", taille=36)], "Retiens l'ordre : le chrome, l'oxygène, l'hydrogène, les charges.")
T.dit("L'alcool cède deux électrons, le dichromate en veut six. Combien d'alcools faut-il ? Trois. ", [formule("m1", 890, 130, r"(\times3)", taille=38, couleur="rouge"), formule("m2", 890, 245, r"(\times1)", taille=38, couleur="rouge"), trait("tr", 40, 320, 1000, 320, couleur="noir")], "Je multiplie la première ligne par trois, et j'ajoute. Les électrons disparaissent. ", "Attention aux H plus : quatorze à gauche, trois fois deux, six, à droite. Il en reste huit à gauche. ",
      [formule("r1", 40, 350, r"\mathrm{3\,C_4H_{10}O}+" + CR + r"{}+\mathrm{8\,H^+\longrightarrow3\,C_4H_8O+2\,Cr^{3+}+7\,H_2O}", taille=36, cadre="rouge")], "Et voilà l'équation : trois alcools, un dichromate, huit H plus, donnent trois cétones, deux chromes, et sept molécules d'eau.")
T.dit("Et si l'alcool primaire devient un acide, qu'est-ce qui change ? Une seule ligne. ", [ecrire("e0", 40, 460, "Primaire, oxydant en excès :", couleur="violet", taille=34), formule("e1", 40, 505, r"\mathrm{C_4H_{10}O+H_2O\longrightarrow C_4H_8O_2+4\,H^++4\,e^-}", taille=34)], "L'acide a un oxygène de plus. Il vient de l'eau. Et cette fois, l'alcool cède quatre électrons, pas deux. ", [formule("e2", 40, 575, r"\mathrm{3\,C_4H_{10}O}+2\," + CR + r"{}+\mathrm{16\,H^+\longrightarrow3\,C_4H_8O_2+4\,Cr^{3+}+11\,H_2O}", taille=34, couleur="violet")], "Quatre d'un côté, six de l'autre : trois alcools pour deux dichromates. Mets en pause, et vérifie l'équation toi-même.", apres=2.0)

# ─────────────────────────────── 5. Les tests
T.section("Les tests", "DNPH : aldéhyde ou cétone. Schiff : aldéhyde seulement.")
T.question("Comment reconnaître le produit obtenu ?")
T.dit([efface(d=0.4)], "Retour à l'enquête. Trois flacons sont verts. Il faut reconnaître ce qu'ils contiennent maintenant. Pour ça, on a des tests. ", [table("t", 90, 110, [["DNPH", "précipité jaune", "précipité jaune", "rien"], ["Schiff", "rose violacé", "rien", "rien"], ["Fehling, à chaud", "rouge brique", "rien", "rien"], ["papier pH", "—", "—", "rouge"]], entetes=["Test", "Aldéhyde", "Cétone", "Acide"], taille=33)],
      "La D N P H donne un précipité jaune avec la double liaison C, O, d'un aldéhyde ou d'une cétone. ", [cellule("t", 1, 1, fond="jaune"), cellule("t", 1, 2, fond="jaune")], "Elle ne fait pas la différence entre les deux ! Pour trancher, on prend le réactif de Schiff, ou la liqueur de Fehling : ", [cellule("t", 2, 1, fond="rouge"), cellule("t", 3, 1, fond="rouge")], "ils ne répondent qu'à l'aldéhyde. Et l'acide carboxylique ? Rien à tout ça, mais il rougit le papier P H.")
T.question("Qui est dans chaque flacon ?")
T.dit([*[g for x, n, f in ((800, "2", VE), (950, "3", VE), (1100, "4", VE)) for g in flacon("k" + n, x, 430, f, n)], ecrire("z0", 90, 350, "Oxydant en excès", couleur="noir", taille=34)], "Dans notre expérience, l'oxydant était en excès. Donc pas d'aldéhyde possible. Flacon deux : précipité jaune avec la D N P H. ", [ecrire("z1", 90, 400, "2 : cétone, donc secondaire : butan-2-ol", couleur="rouge", taille=36)], "C'est une cétone, donc l'alcool était secondaire : le butan deux ol. ",
      "Flacons trois et quatre : rien avec la D N P H, papier P H rouge. ", [ecrire("z2", 90, 455, "3 et 4 : acides, donc primaires", couleur="rouge", taille=36)], "Deux acides, donc les deux alcools primaires. Mais lequel est lequel ? L'oxydation ne peut plus nous aider.")
T.dit("Alors on se sert de l'étape précédente. On déshydrate l'alcool : on obtient un alcène. Puis on hydrate cet alcène. ", [ecrire("z3", 90, 515, "alcool → alcène → nouvel alcool", couleur="noir", taille=34)], "Avec le flacon trois, le nouvel alcool ne s'oxyde pas. Il est donc tertiaire ! ", [ecrire("z4", 90, 565, "3 : 2-méthylpropan-1-ol", couleur="rouge", taille=36), ecrire("z5", 470, 565, "4 : butan-1-ol", couleur="rouge", taille=36)], "La chaîne était ramifiée : c'est le deux méthyl propane un ol. Et le dernier, le flacon quatre, c'est le butan un ol. Enquête terminée.", apres=1.2)

# ─────────────────────────────── 6. À retenir
T.section("À retenir", "Je lis : quelle classe ? en défaut ou en excès ? quels tests ?")
T.question("")
T.dit([efface(d=0.4)], "On résume. ", [table("t", 60, 110, [["primaire", "aldéhyde", "acide carboxylique", "2, ou 4 pour l'acide"], ["secondaire", "cétone", "cétone", "2"], ["tertiaire", "rien", "rien", "—"]], entetes=["Alcool", "Oxydant en défaut", "Oxydant en excès", "Électrons cédés"], taille=33)],
      "Primaire : aldéhyde en défaut, acide en excès. Secondaire : cétone. Tertiaire : rien, parce qu'il n'a pas de H à perdre. ", [ecrire("l1", 60, 340, "Orange → vert : l'alcool a réagi.", couleur="noir", taille=36), ecrire("l2", 60, 395, "DNPH positive, Schiff négatif : cétone. Les deux positifs : aldéhyde.", couleur="noir", taille=36)], "La couleur te dit si l'alcool a réagi. Les tests te disent ce qu'il est devenu. ",
      [ecrire("l3", 60, 450, "Équation : chrome, oxygène, hydrogène, charges, puis les électrons.", couleur="noir", taille=36)], "Et pour l'équation, je compte toujours les électrons. À toi de mener l'enquête, à bientôt !")
