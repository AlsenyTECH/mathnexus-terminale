# -*- coding: utf-8 -*-
"""Dynamique, étape « outils », vidéo 3 sur 3 : question 4 (chocs, quantité de mouvement), question 5 (TEC avec frottement),
puis le tableau de choix. Valeurs contrôlées par outils/verif_dynamique_outils.py."""
from dynamique import *

T = Tuto("dyn-outils-3", "La boîte à outils (3) : le choc, l'arrêt, et bien choisir", lent=True)
TUTO = T

T.section("L'objectif", "Le dernier outil, puis comment choisir.")
objectif(T, "Où en est-on ?", [
    ("Bonjour ! Dernière vidéo de notre boîte à outils. Tu as le T C I, le T E C, l'énergie mécanique et le principe de l'inertie.",
     "Déjà vus : TCI, TEC, énergie mécanique, inertie.", "vert"),
    ("Il en manque un, pour une situation très spéciale : quand deux objets se heurtent.",
     "Il en manque un : quand deux objets se heurtent.", "bleu"),
    ("Ensuite, on réunira tout dans un tableau. Et tu sauras, devant une question, quel outil prendre.",
     "Puis le plus important : choisir le bon outil.", "rouge"),
])

# ─── Question 4 : le choc ──────────────────────────────────────────────────
T.section("Question 4", "Un choc, c'est une collision entre deux objets.")
page(T, garder=())
T.dit("Notre chariot a descendu la pente. Il roule à cinq mètres par seconde vers un autre chariot, immobile.",
      piste(a=0.0), roule(0, T2 - 0.06, 4.0, a=0.2))
T.dit("Quatrième question : à quelle vitesse roulent-ils après le choc ?",
      ecrire("q", 40, 298, "Question 4.  À quelle vitesse après le choc ?", couleur="rouge", taille=34, a=0.15, d=1.6))
SOL = dict(points=[(800, 540), (1230, 540), (1230, 554), (800, 554)], bord=[(800, 540), (1230, 540)])
T.dit("Quand deux objets se heurtent, on dit qu'il y a un choc. Et pour les chocs, on a besoin d'une nouvelle grandeur : la quantité de mouvement.",
      poly("sol", **SOL), chariot("g1", 870, 540, w=110, h=90, texte="2 kg", a=0.02), chariot("g2", 1130, 540, w=120, h=90, texte="3 kg", couleur="vert", a=0.02),
      fleche("fv", 930, 480, 1040, 480, couleur="violet", a=0.1, epaisseur=5), ecrire("lv", 935, 430, "5 m/s", couleur="violet", taille=28, a=0.12),
      ecrire("l0", 1080, 410, "immobile", couleur="violet", taille=28, a=0.14),
      ecrire("a1", 40, 350, "Choc = collision entre deux objets.", taille=30, a=0.2, d=1.4),
      ecrire("a2", 40, 400, "Nouvelle grandeur : la quantité de mouvement", couleur="vert", taille=30, a=0.75, d=1.8))
T.dit("C'est quoi ? C'est simplement la masse multipliée par la vitesse. On la note p. Elle mesure l'élan d'un objet. Plus il est lourd, plus il va vite, plus il a d'élan.",
      ecrire("a3", 40, 446, "$\\vec p=m\\,\\vec v$", cadre="rouge", taille=34, a=0.2),
      ecrire("a4", 230, 454, "l'élan de l'objet, en kg·m/s", taille=30, a=0.55, d=1.4))
T.dit("Calculons. Le premier chariot : deux fois cinq, dix. Le second est immobile : trois fois zéro, zéro. Au total, avant le choc, dix.",
      ecrire("a5", 40, 524, "$2\\times5=10$   et   $3\\times0=0$", taille=30, a=0.2, d=2.2),
      ecrire("a6", 40, 576, "Total avant le choc :  $10\\ \\mathrm{kg\\cdot m/s}$", couleur="rouge", taille=30, a=0.75, d=1.6))

T.section("Question 4", "La quantité de mouvement se conserve dans tous les chocs.")
page(T)
T.dit("Il existe deux types de chocs. Le choc mou : les deux objets restent accrochés. Et le choc élastique : ils rebondissent, et repartent chacun de leur côté.",
      ecrire("k0", 40, 296, "Deux types de chocs", couleur="rouge", taille=34, a=0.0, d=1.0),
      table("tb", 40, 356, [["", "", ""]] * 3, entetes=["", "choc mou", "choc élastique"], taille=34, a=0.1),
      cellule("tb", 1, 0, texte="après le choc, les objets", a=0.25), cellule("tb", 1, 1, texte="restent accrochés", a=0.35),
      cellule("tb", 1, 2, texte="se séparent", a=0.75))
T.dit("Dans les deux cas, une grandeur se conserve toujours : la quantité de mouvement totale. La même avant et après.",
      cellule("tb", 2, 0, texte="quantité de mouvement", a=0.4), cellule("tb", 2, 1, texte="se conserve", couleur="vert", fond="vert", a=0.6),
      cellule("tb", 2, 2, texte="se conserve", couleur="vert", fond="vert", a=0.65))
T.dit("L'énergie cinétique, elle, fait la différence. Dans un choc élastique, elle se conserve. Dans un choc mou, elle ne se conserve pas : une partie est perdue en chaleur et en déformation.",
      cellule("tb", 3, 0, texte="énergie cinétique", a=0.05), cellule("tb", 3, 2, texte="se conserve", couleur="vert", fond="vert", a=0.35),
      cellule("tb", 3, 1, texte="ne se conserve pas", couleur="rouge", fond="rouge", a=0.6))
T.dit("Pas d'inquiétude : on étudiera ces deux chocs en détail dans la prochaine étape, chocs et recul. Pour l'instant, retiens l'outil. Un choc ? Je prends la quantité de mouvement.",
      ecrire("k1", 40, 596, "Le détail viendra à l'étape « Chocs et recul ».", couleur="violet", taille=30, a=0.15, d=1.8))

T.section("Question 4", "Avant = après : le total des quantités de mouvement ne change pas.")
question(T, 4, "À quelle vitesse après le choc ?", "Revenons à nos chariots. Après le choc, ils restent accrochés. C'est donc un choc mou.")
T.dit("Pourquoi le total se conserve-t-il ? Le premier pousse le second. Et le second pousse le premier, aussi fort, dans l'autre sens. Ce sont les actions réciproques. L'élan que l'un perd, l'autre le gagne.",
      poly("sol", **SOL), chariot("g1", 960, 540, w=110, h=90, texte="1", a=0.02), chariot("g2", 1075, 540, w=120, h=90, texte="2", couleur="vert", a=0.02),
      fleche("f1", 1075, 420, 1195, 420, couleur="vert", a=0.25, epaisseur=5), ecrire("l1", 1130, 368, "$\\vec F_{1/2}$", couleur="vert", taille=32, a=0.3),
      fleche("f2", 960, 420, 840, 420, couleur="bleu", a=0.42, epaisseur=5), ecrire("l2", 850, 368, "$\\vec F_{2/1}$", taille=32, a=0.47),
      ecrire("d1", 40, 350, "$\\vec F_{1/2}=-\\vec F_{2/1}$   (actions réciproques)", taille=30, a=0.65, d=1.8),
      ecrire("d2", 40, 398, "L'élan que l'un perd, l'autre le gagne.", couleur="vert", taille=30, a=0.82, d=1.4))
T.dit("On écrit donc : quantité de mouvement avant, égale quantité de mouvement après.",
      ecrire("d3", 40, 446, "$\\vec p_{\\text{avant}}=\\vec p_{\\text{après}}$", cadre="rouge", taille=32, a=0.3))
T.dit("Avant, on a trouvé dix. Après, les deux chariots n'en font plus qu'un : deux plus trois, cinq kilos, à la vitesse v prime.",
      ecrire("d4", 40, 522, "$2\\times5+0$", taille=34, a=0.05, d=1.0),
      ecrire("d5", 190, 522, "$=(2+3)\\,v'$", taille=34, a=0.65, d=1.2))
T.dit("Dix égale cinq v prime. Ils repartent à deux mètres par seconde.",
      ecrire("d6", 380, 516, "$v'=2\\ \\mathrm{m/s}$", cadre="rouge", taille=34, a=0.35))
T.dit("Regarde le choc, au ralenti.", roule(T2 - 0.06, T2 + 0.7, 3.2, a=0.6), apres=2.4)
T.dit("Vérifions l'énergie cinétique. Avant, vingt-cinq joules. Après, dix joules. Elle ne s'est pas conservée : c'est bien un choc mou.",
      ecrire("d7", 40, 592, "$E_c$ : 25 J avant, 10 J après. C'est bien un choc mou.", couleur="violet", taille=30, a=0.2, d=2.4))

# ─── Question 5 : TEC avec frottement ──────────────────────────────────────
T.section("Question 5", "Le TEC, terme par terme. Le travail du frottement est négatif.")
question(T, 5, "Sur quelle distance s'arrêtent-ils ?", "Cinquième question : sur quelle distance s'arrêtent-ils ?")
T.dit("Sur le sol rugueux, une nouvelle force apparaît : le frottement, opposé au mouvement.",
      roule(T2 + 0.7, T3, 1.2, a=0.0),
      poly("sol", fond="#efb27a", **SOL), chariot("g1", 960, 540, w=110, h=90), chariot("g2", 1075, 540, w=120, h=90, couleur="vert"),
      fleche("fp", 1018, 492, 1018, 612, couleur="rouge", a=0.1, epaisseur=5), ecrire("lp", 1030, 580, "$\\vec P$", couleur="rouge", taille=34, a=0.15),
      fleche("fr", 1018, 492, 1018, 372, couleur="vert", a=0.1, epaisseur=5), ecrire("lr", 1032, 362, "$\\vec R_N$", couleur="vert", taille=34, a=0.15),
      fleche("ff", 1018, 492, 850, 492, couleur="orange", a=0.65, epaisseur=5), ecrire("lf", 846, 440, "$\\vec f$", couleur="orange", taille=36, a=0.75))
T.dit("On demande une distance, sans durée. Tu connais déjà l'outil : le T E C, comme sur la pente. Mais cette fois, avec trois forces.",
      ecrire("e2", 40, 344, "$E_c(E)-E_c(D)=W(\\vec P)+W(\\vec R_N)+W(\\vec f)$", cadre="rouge", taille=30, a=0.55))
T.dit("Terme par terme. En E, ils sont arrêtés : E c est nulle. En D, un demi fois cinq fois deux au carré : dix joules.",
      ecrire("e3", 40, 410, "$E_c(E)=0$  (arrêt)", taille=28, a=0.25, d=1.2),
      ecrire("e4", 330, 410, "$E_c(D)=\\frac12\\times5\\times2^2=10$ J", taille=28, a=0.62, d=1.8))
T.dit("Le poids et la réaction sont perpendiculaires au déplacement : leur travail est nul. Le frottement, lui, est opposé au déplacement. Son travail est négatif : moins f fois D E.",
      ecrire("e5", 40, 460, "$W(\\vec P)=W(\\vec R_N)=0$", couleur="vert", taille=28, a=0.35, d=1.2),
      ecrire("e6", 330, 460, "$W(\\vec f)=-f\\times DE$", couleur="orange", taille=28, a=0.8, d=1.4))
T.dit("On remplace. Zéro moins dix égale moins cinq fois D E. La distance est de deux mètres.",
      ecrire("e7", 40, 516, "$0-10=-5\\times DE$", taille=32, a=0.2, d=1.6),
      ecrire("e8", 340, 508, "$DE=2\\ \\mathrm m$", cadre="rouge", taille=32, a=0.75))
T.dit("Là aussi, il y a une autre façon : le T C I. L'accélération vaut moins f sur m, moins un. Puis la relation sans le temps redonne deux mètres.",
      ecrire("e9", 40, 588, "Autre façon, le TCI :  $a=-\\dfrac fm=-1$,  puis  $0-2^2=2a\\times DE$", couleur="violet", taille=28, a=0.25, d=2.8))
T.dit("On vérifie sur la piste. Il freine, et il s'arrête pile au point E.",
      roule(T3, T4, 3.4, a=0.25), apres=1.2)

# ─── Le bilan ──────────────────────────────────────────────────────────────
T.section("Le bilan", "Ne regarde pas l'objet. Regarde ce que la question demande.")
page(T, garder=())
LIG = [["repos, ou vitesse constante en ligne droite", "Principe de l'inertie"],
       ["une accélération, une force, une durée", "TCI"],
       ["une vitesse ou une distance, sans durée", "TEC"],
       ["une vitesse ou une hauteur, sans frottement", "Énergie mécanique"],
       ["un choc, un recul, une séparation", "Quantité de mouvement"]]
T.dit("Tu as maintenant les cinq outils. C'était toujours le même chariot. Ce qui a changé, c'est la question. Alors, devant un exercice, pose-toi celle-ci : que me demande-t-on, et quel outil je prends ?",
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

resume(T, [
    ("Un : dans tous les chocs, la quantité de mouvement se conserve. C'est la masse fois la vitesse.", "Choc : $\\vec p=m\\vec v$ se conserve, toujours."),
    ("Deux : l'énergie cinétique se conserve dans un choc élastique, mais pas dans un choc mou.", "$E_c$ se conserve : choc élastique oui, choc mou non."),
    ("Trois : le travail du frottement est négatif.", "Frottement :  $W(\\vec f)=-f\\times$ distance."),
    ("Quatre : je choisis l'outil d'après la question, pas d'après l'objet.", "Je choisis l'outil d'après la question, pas d'après l'objet."),
], "Ta boîte à outils est prête. Fais maintenant l'exercice guidé. Ensuite, on l'utilisera chapitre par chapitre, en commençant par les chocs. À bientôt !")
