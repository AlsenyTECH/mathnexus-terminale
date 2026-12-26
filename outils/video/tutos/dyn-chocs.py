# -*- coding: utf-8 -*-
"""Dynamique, étape « chocs ». Valeurs contrôlées par outils/verif_dynamique_chocs.py."""
from cours import *

T = TUTO = Lecon("dyn-chocs", "Chocs et recul")
T.objectif([
    ("Bonjour ! Aujourd'hui, les chocs et le recul. Le but : trouver la vitesse des objets juste après un choc, ou juste après un tir.", "Le but : la vitesse juste après un choc ou un tir."),
    ("Pourquoi ? Parce que dans un problème, un objet en heurte souvent un autre. Et sans la vitesse après le choc, on ne peut pas continuer.", "Pourquoi : sans elle, le problème s'arrête là."),
    ("Comment ? Avec un seul outil, que tu connais déjà : la quantité de mouvement.", "+L'outil : la quantité de mouvement $\\vec p=m\\,\\vec v$"),
    ("Pourquoi pas le T E C ? Parce qu'il faudrait connaître le travail des forces pendant le choc. Et ces forces, on ne les connaît pas.", "~Le TEC est bloqué : on ne connaît pas les forces du choc."),
])
# Regarder les deux chocs
Y1, Y2 = 300, 540
T.section("Regarde", "Deux chocs, deux comportements.")
T.fait(efface(), duree=0.6)
T.dit("Regarde ces deux chocs. En haut, les deux objets restent accrochés : c'est un choc mou.",
      ecrire("m1", 60, 110, "Choc mou : ils restent accrochés", taille=34, a=0.5), sol(60, 1220, Y1, "s1"),
      mobile("a", "caisse", 180, Y1, w=90, h=60, texte="1"), mobile("b", "caisse", 640, Y1, "vert", w=70, h=50, texte="2"))
T.fait(suit("a", echant(lambda t: (180 + 380 * min(t, 1) + 253 * max(0, t - 1), Y1), 0, 2.4), 3.6), suit("b", echant(lambda t: (640 + 253 * max(0, t - 1), Y1), 0, 2.4), 3.6), duree=4.0)
T.dit("En bas, ils se séparent, sans rien perdre : c'est un choc élastique.",
      ecrire("m2", 60, 370, "Choc élastique : ils se séparent", taille=34, a=0.2), sol(60, 1220, Y2, "s2"),
      mobile("c", "balle", 180, Y2 - 34, r=34, texte="1"), mobile("e", "balle", 560, Y2 - 22, "vert", r=22, texte="2"))
T.fait(suit("c", echant(lambda t: (180 + 324 * min(t, 1) + 162 * max(0, t - 1), Y2 - 34), 0, 2.2), 3.6), suit("e", echant(lambda t: (560 + 486 * max(0, t - 1), Y2 - 22), 0, 2.2), 3.6), duree=4.2)
# Méthode
T.page("La méthode, toujours la même", "La méthode est toujours la même. Quatre temps.", section="La méthode", note="Avant = après, pour les deux objets ensemble.")
T.l("Un. Le système : les deux objets ensemble. Pourquoi ensemble ? Parce que les forces du choc deviennent des forces intérieures. Ce que l'un perd, l'autre le gagne.", "1. Système : les deux objets ensemble.", "~    ce que l'un perd, l'autre le gagne")
T.l("Deux. L'axe. Je choisis un sens positif, et je le dessine. Les vitesses auront un signe.", "2. Un axe, avec un sens positif.")
T.l("Trois. La loi. Le poids et la réaction se compensent : le système est pseudo-isolé. La quantité de mouvement avant est égale à la quantité de mouvement après.", "3. Système pseudo-isolé pendant le choc :", "!$m_1\\vec v_1+m_2\\vec v_2=m_1{\\vec v_1}'+m_2{\\vec v_2}'$")
T.l("Quatre. Le type de choc. Il décide du nombre d'équations. Choc mou : une seule vitesse à trouver, une seule équation. Choc élastique : deux vitesses, donc deux équations. On ajoute alors l'énergie cinétique.",
    "4. Choc mou : une inconnue, une équation.", "    Choc élastique : deux inconnues, deux équations", "+    → j'ajoute la conservation de l'énergie cinétique.")
# Choc mou
T.page("Le choc mou", "Premier cas : le choc mou. Un wagon de vingt tonnes roule à trois mètres par seconde. Il s'accroche à un wagon de dix tonnes, immobile.", fig="chocs-mou", w=560, fx=690, section="Le choc mou", note="Après un choc mou, il n'y a plus qu'un seul objet.")
T.l("Le système : les deux wagons. Après le choc, ils n'en font plus qu'un, de masse m un plus m deux.", "Après : un seul objet, $m_1+m_2$")
T.l("Je projette sur l'axe. Avant : m un v un, plus zéro, car le deuxième est immobile. Après : m un plus m deux, fois v prime.", "$m_1v_1+0=(m_1+m_2)\\,v'$")
T.l("v prime égale vingt fois trois, divisé par trente. Deux mètres par seconde.", "$v'=\\dfrac{20\\times3}{30}$", "!$v'=2\\ \\mathrm{m/s}$")
T.l("Et l'énergie cinétique ? Avant, quatre-vingt-dix mille joules. Après, soixante mille. Trente mille joules sont perdus, en chaleur et en déformation.", "$E_c$ : 90 000 J avant, 60 000 J après.", "~30 000 J perdus : c'est normal, le choc est mou.")
T.l("Le piège : écrire que l'énergie cinétique se conserve dans un choc mou. C'est faux, toujours.", "*Piège : écrire que $E_c$ se conserve dans un choc mou.")
# Choc élastique
T.page("Le choc élastique", "Deuxième cas : le choc élastique. Une boule de trois cents grammes, à quatre mètres par seconde, heurte une boule de cent grammes, immobile.", fig="chocs-elastique", w=560, fx=690, section="Le choc élastique", note="Deux inconnues, deux équations.")
T.l("Deux vitesses à trouver, donc deux équations. La quantité de mouvement se conserve.", "$m_1(v_1-v_1')=m_2v_2'$      (1)")
T.l("L'énergie cinétique aussi. On simplifie par un demi.", "$m_1(v_1^2-v_1'^2)=m_2v_2'^2$      (2)")
T.l("L'astuce : on divise la deuxième équation par la première. On a le droit, car la boule deux est partie : v deux prime n'est pas nulle. Il reste une relation toute simple.", "+(2) ÷ (1), car $v_2'\\neq0$ :", "!$v_1+v_1'=v_2'$")
T.l("On remplace dans la première équation. On obtient les deux formules.", "$v_1'=\\dfrac{m_1-m_2}{m_1+m_2}\\,v_1$", "$v_2'=\\dfrac{2m_1}{m_1+m_2}\\,v_1$")
T.l("Ici : v un prime égale deux mètres par seconde. Et v deux prime égale six mètres par seconde. La plus légère part plus vite.", "!$v_1'=2\\ \\mathrm{m/s}$     $v_2'=6\\ \\mathrm{m/s}$")
# Recul
T.page("Le recul d'une arme", "Troisième cas : le recul. C'est l'inverse d'un choc mou : un seul objet se sépare en deux.", fig="chocs-recul", w=560, fx=690, section="Le recul", note="Le total est nul avant, donc nul après.")
T.l("Un fusil de quatre kilos tire une balle de dix grammes à huit cents mètres par seconde. Avant le tir, tout est immobile. Le total est nul.", "Avant : $\\vec p=\\vec0$")
T.l("Après le tir, il doit rester nul. Donc le fusil part dans l'autre sens.", "$\\vec0=m_1{\\vec v_1}'+m_2{\\vec v_2}'$")
T.l("Attention aux unités : dix grammes, c'est zéro virgule zéro un kilo. On trouve moins deux mètres par seconde. Le signe moins dit que le fusil recule.", "$0=4\\,v_1'+0{,}01\\times800$", "!$v_1'=-2\\ \\mathrm{m/s}$  : il recule")
# Pendule
T.page("Avant, pendant, après", "Dernier cas, le plus important pour le bac : le choc au milieu d'une histoire. Une balle s'enfonce dans un bloc suspendu, et l'ensemble monte.", fig="chocs-pendule", w=640, fx=610, hmax=300, section="Le problème complet", note="On coupe l'histoire en morceaux. Chaque morceau a son outil.")
T.l("La règle : on coupe l'histoire en morceaux.", "On coupe en morceaux.")
T.l("Pendant le choc : la quantité de mouvement. La balle de vingt grammes arrive à deux cents mètres par seconde. L'ensemble pèse deux kilos. Il part à deux mètres par seconde.", "+Pendant : quantité de mouvement", "$V=\\dfrac{0{,}02\\times200}{2}=2$ m/s")
T.l("Après le choc : le T E C. La vitesse deux mètres par seconde devient la vitesse de départ. L'ensemble monte de vingt centimètres.", "+Après : TEC, avec $V$ au départ", "$h=\\dfrac{V^2}{2g}=0{,}2$ m")
T.l("Le piège : écrire un seul T E C du début à la fin, par-dessus le choc. On trouverait vingt mètres : cent fois trop. L'énergie perdue dans le choc serait oubliée.", "*Piège : un TEC par-dessus le choc donnerait 20 m !")
T.atoi("À toi. Un patineur de soixante kilos lance un sac de six kilos à cinq mètres par seconde. Il était immobile. À quelle vitesse recule-t-il ?", "Le total est nul avant, donc nul après. Soixante v égale moins six fois cinq. Il recule à zéro virgule cinq mètre par seconde.", "+Patineur : $60\\,v=-6\\times5$,   $v=-0{,}5$ m/s", ecrit="Un patineur immobile (60 kg) lance un sac de 6 kg à 5 m/s. À quelle vitesse recule-t-il ?")
T.resume([
    ("Un : je prends les deux objets ensemble. La quantité de mouvement avant est égale à celle après.", "Les deux objets ensemble : $\\vec p_{\\text{avant}}=\\vec p_{\\text{après}}$"),
    ("Deux : choc mou, une seule vitesse, et l'énergie cinétique diminue.", "Choc mou : une seule vitesse, $E_c$ diminue."),
    ("Trois : choc élastique, l'énergie cinétique se conserve aussi.", "Choc élastique : $E_c$ se conserve aussi."),
    ("Quatre : recul, le total est nul avant et après.", "Recul : total nul avant, nul après."),
    ("Cinq : dans un problème long, T E C avant, quantité de mouvement pendant, T E C après.", "TEC avant, quantité de mouvement pendant, TEC après."),
], "Passe maintenant aux fiches, puis à l'exercice guidé. À bientôt !")
