# -*- coding: utf-8 -*-
"""Dynamique, étape « outils », vidéo 2 sur 2 : le trajet d'un chariot, questions 4 et 5 (quantité de mouvement, TEC), puis le tableau de choix.
Mêmes questions, mêmes valeurs que le cours (contrôlées par outils/verif_dynamique_outils.py)."""
import math
from tuto import *

T = Tuto("dyn-outils-2", "Le chariot (2) : le choc et l'arrêt", lent=True)
TUTO = T
T1, T2, T3, T4 = 1.0, 1.639, 3.039, 5.039      # bas de la pente, choc, sol rugueux, arrêt (secondes)
G = ("piste",)
S30, C30 = 0.5, math.sqrt(3) / 2


def question(n, texte, voix):
    T.fait(efface(garder=G), duree=0.6)
    T.dit(voix, ecrire("q", 40, 298, "Question %d.  %s" % (n, texte), couleur="rouge", taille=34, d=1.6))


# ─── Rappel ────────────────────────────────────────────────────────────────
T.section("Rappel", "")
T.dit("Bonjour ! On retrouve notre chariot. Il a descendu la pente, puis il a roulé sur le sol lisse.",
      piste(a=0.0), roule(0, T2 - 0.004, 4.0, a=0.3))
T.dit("Il arrive au point C à cinq mètres par seconde. Devant lui, un chariot de trois kilos, immobile.",
      ecrire("h1", 40, 320, "En C :  2 kg à 5 m/s,  et  3 kg immobile.", taille=34, a=0.2, d=2.0))
T.dit("Il reste deux questions. Et à la fin, on fera le tableau pour choisir le bon outil.")

# ─── Question 4 : choc ─────────────────────────────────────────────────────
T.section("Question 4", "Choc, recul, séparation : on regarde le total des deux objets ensemble.")
question(4, "À quelle vitesse après le choc ?", "Quatrième question : à quelle vitesse roulent-ils après le choc ?")
T.dit("Pendant le choc, le premier chariot pousse le second. Et le second pousse le premier, aussi fort, dans l'autre sens. Ce sont les actions réciproques.",
      poly("sol", [(800, 540), (1230, 540), (1230, 554), (800, 554)], bord=[(800, 540), (1230, 540)]),
      chariot("g1", 960, 540, w=110, h=90, texte="1"), chariot("g2", 1075, 540, w=120, h=90, texte="2", couleur="vert"),
      fleche("f1", 1075, 420, 1195, 420, couleur="vert", a=0.08, epaisseur=5), ecrire("l1", 1130, 368, "$\\vec F_{1/2}$", couleur="vert", taille=32, a=0.13),
      fleche("f2", 960, 420, 840, 420, couleur="bleu", a=0.36, epaisseur=5), ecrire("l2", 850, 368, "$\\vec F_{2/1}$", taille=32, a=0.42),
      ecrire("d1", 40, 350, "$\\vec F_{1/2}=-\\vec F_{2/1}$   (actions réciproques)", taille=32, a=0.72, d=1.8))
T.dit("On ne connaît pas ces forces. Le T C I est donc bloqué. Mais ce que l'un gagne, l'autre le perd.",
      ecrire("d2", 40, 402, "Ce que l'un gagne, l'autre le perd.", couleur="vert", taille=32, a=0.6, d=1.4))
T.dit("Donc, pour les deux chariots ensemble, le total de masse fois vitesse ne change pas. C'est la quantité de mouvement.",
      ecrire("d3", 40, 452, "Quantité de mouvement :  $\\vec p_{\\text{avant}}=\\vec p_{\\text{après}}$", cadre="rouge", taille=30, a=0.3))
T.dit("Avant : deux kilos à cinq mètres par seconde, plus un chariot immobile, zéro. Après : cinq kilos à la vitesse v prime.",
      ecrire("d4", 40, 524, "$2\\times5+0$", taille=34, a=0.1, d=1.0),
      ecrire("d5", 190, 524, "$=(2+3)\\,v'$", taille=34, a=0.75, d=1.2))
T.dit("Dix égale cinq v prime. Ils repartent à deux mètres par seconde.",
      ecrire("d6", 380, 518, "$v'=2\\ \\mathrm{m/s}$", cadre="rouge", taille=34, a=0.35))
T.dit("Regarde le choc, au ralenti.", roule(T2 - 0.12, T2 + 0.7, 3.2, a=0.6), apres=2.4)
T.dit("Et attention au piège : l'énergie cinétique passe de vingt-cinq joules à dix joules. Le choc en fait perdre. Impossible, donc, d'utiliser l'énergie ici.",
      ecrire("d7", 40, 592, "Piège : $E_c$ passe de 25 J à 10 J. Elle ne se conserve pas !", couleur="rouge", taille=30, a=0.3, d=2.2))

# ─── Question 5 : TEC ──────────────────────────────────────────────────────
T.section("Question 5", "Le frottement enlève de l'énergie : son travail est négatif.")
question(5, "Sur quelle distance s'arrêtent-ils ?", "Cinquième question : sur quelle distance s'arrêtent-ils ?")
T.dit("Sur le sol rugueux, une nouvelle force apparaît : le frottement, opposé au mouvement.",
      roule(T2 + 0.7, T3, 1.2, a=0.0),
      poly("sol", [(800, 540), (1230, 540), (1230, 554), (800, 554)], bord=[(800, 540), (1230, 540)], fond="#efb27a"),
      chariot("g1", 960, 540, w=110, h=90), chariot("g2", 1075, 540, w=120, h=90, couleur="vert"),
      fleche("fp", 1018, 492, 1018, 612, couleur="rouge", a=0.1, epaisseur=5), ecrire("lp", 1030, 580, "$\\vec P$", couleur="rouge", taille=34, a=0.15),
      fleche("fr", 1018, 492, 1018, 372, couleur="vert", a=0.1, epaisseur=5), ecrire("lr", 1032, 362, "$\\vec R_N$", couleur="vert", taille=34, a=0.15),
      fleche("ff", 1018, 492, 850, 492, couleur="orange", a=0.65, epaisseur=5), ecrire("lf", 846, 440, "$\\vec f$", couleur="orange", taille=36, a=0.75))
T.dit("L'énergie ne se conserve plus. Mais on demande une distance, pas une durée. On garde l'idée de l'énergie, et on compte ce que le frottement enlève.",
      ecrire("e1", 40, 350, "Une distance, pas de durée : énergie.", taille=32, a=0.5, d=1.6))
T.dit("C'est le théorème de l'énergie cinétique, le T E C : la variation d'énergie cinétique est égale à la somme des travaux.",
      ecrire("e2", 40, 402, "TEC :  $E_c(\\text{fin})-E_c(\\text{début})=\\sum W(\\vec F)$", cadre="rouge", taille=30, a=0.2))
T.dit("Le poids et la réaction sont perpendiculaires au mouvement : leur travail est nul. Le frottement, lui, travaille contre le mouvement : moins f fois la distance.",
      ecrire("e3", 40, 472, "$W(\\vec P)=W(\\vec R_N)=0$", taille=32, a=0.4, d=1.2),
      ecrire("e4", 380, 472, "$W(\\vec f)=-f\\times DE$", couleur="orange", taille=32, a=0.75, d=1.4))
T.dit("À la fin, l'énergie cinétique est nulle. Au début, dix joules. Zéro moins dix égale moins cinq fois D E.",
      ecrire("e5", 40, 528, "$0-10=-5\\times DE$", taille=34, a=0.5, d=1.6))
T.dit("La distance est donc de deux mètres.",
      ecrire("e6", 340, 522, "$DE=2\\ \\mathrm m$", cadre="rouge", taille=34, a=0.3))
T.dit("On vérifie sur la piste. Il freine, et il s'arrête pile au point E.",
      roule(T3, T4, 3.4, a=0.25), apres=1.2)

# ─── Le bilan ──────────────────────────────────────────────────────────────
T.section("Le bilan", "Ne regarde pas l'objet. Regarde ce que la question demande.")
T.fait(efface(), duree=0.6)
LIG = [["repos, ou vitesse constante en ligne droite", "Principe de l'inertie"],
       ["une accélération, une force, une durée", "TCI"],
       ["une vitesse ou une distance, sans durée", "TEC"],
       ["une vitesse ou une hauteur, sans frottement", "Énergie mécanique"],
       ["un choc, un recul, une séparation", "Quantité de mouvement"]]
T.dit("C'était toujours le même chariot. Ce qui a changé, c'est la question. Voici comment choisir.",
      ecrire("z0", 40, 90, "Que me demande-t-on, et quel outil je prends ?", couleur="rouge", taille=38, a=0.2, d=1.8),
      table("tb", 40, 160, [["", ""]] * 5, entetes=["La question parle de…", "Je prends"], taille=38, a=0.8))
for i, v in enumerate(["Vitesse constante en ligne droite, ou repos : principe de l'inertie.",
                       "Une accélération, une force, une durée : théorème du centre d'inertie.",
                       "Une vitesse ou une distance, sans durée : théorème de l'énergie cinétique.",
                       "Une vitesse ou une hauteur, sans frottement : énergie mécanique.",
                       "Un choc, un recul, une séparation : quantité de mouvement."]):
    T.dit(v, cellule("tb", i + 1, 0, texte=LIG[i][0], a=0.0), cellule("tb", i + 1, 1, texte=LIG[i][1], couleur="rouge", fond="jaune", a=0.6))

# ─── À toi ─────────────────────────────────────────────────────────────────
T.section("À toi", "Cherche d'abord ce que la question demande.")
T.dit("À toi, maintenant. Je pose une question, et tu choisis l'outil.")
T.dit("Un parachutiste descend tout droit, à vitesse constante. Quelle est la force de l'air ?")
T.pause("Un parachutiste descend tout droit, à vitesse constante. Quelle est la force de l'air ?", 5)
T.dit("Vitesse constante : principe de l'inertie. La force de l'air est égale au poids.", cellule("tb", 1, 1, fond="vert", a=0.1))
T.dit("Une voiture démarre. En combien de temps atteint-elle vingt mètres par seconde ?")
T.pause("Une voiture démarre. En combien de temps atteint-elle 20 m/s ?", 5)
T.dit("Une durée : c'est le T C I.", cellule("tb", 2, 1, fond="vert", a=0.1))
T.dit("Une voiture freine. Sur quelle distance s'arrête-t-elle ?")
T.pause("Une voiture freine. Sur quelle distance s'arrête-t-elle ?", 5)
T.dit("Une distance, sans durée, avec du frottement : c'est le T E C.", cellule("tb", 3, 1, fond="vert", a=0.1))

# ─── En résumé ─────────────────────────────────────────────────────────────
T.section("En résumé", "Ce qu'il faut retenir de cette vidéo.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons.", ecrire("rz0", 40, 95, "Ce qu'il faut retenir", couleur="rouge", taille=38, d=1.0))
T.dit("Un : je choisis l'outil d'après la question, pas d'après l'objet.",
      ecrire("rz1", 60, 175, "1. Je choisis l'outil d'après la question, pas d'après l'objet.", taille=34, d=2.0))
T.dit("Deux : dans un choc, c'est la quantité de mouvement qui se conserve.",
      ecrire("rz2", 60, 255, '2. Dans un choc : la quantité de mouvement se conserve.', taille=34, d=2.0))
T.dit('Trois : une distance ou une vitesse, sans durée. Je prends le T E C.',
      ecrire("rz3", 60, 335, '3. Une distance ou une vitesse, sans durée : le TEC.', taille=34, d=2.0))
T.dit("Quatre : l'énergie ne donne jamais la durée.",
      ecrire("rz4", 60, 415, "4. L'énergie ne donne jamais la durée.", taille=34, d=2.0))
T.dit("Revois la vidéo autant de fois que tu veux, puis fais l'exercice guidé, sans regarder. À bientôt !")
