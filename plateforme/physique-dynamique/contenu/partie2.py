"""Partie 2 · Chocs et recul, puis mouvements rectilignes.

Calculs contrôlés par outils/verif_dynamique_chocs.py. Sources d'inspiration : cours de Wahab Diop (chocs, recul), sa série TS 2024/2025
sur la dynamique, fascicule du lycée de Bambey Sérère, étapes d1 et d2 de physique-p2-dynamique ; énoncés réécrits.
"""
from moteur.blocs import a_retenir, etape, examen, exercice, qcm, retenir, video

from _fiches import copie, en_plus, variante, volet, cas, guide, guide_court, modele, p
from _figures import figure

CORPS = {}

CORPS["chocs"] = etape(
    qcm("entree", [
        (r"La quantité de mouvement d'un solide de \(3\ \mathrm{kg}\) qui roule à \(4\ms\) vaut :",
         [r"\(24\ \mathrm J\)", r"\(12\kgms\)", r"\(7\kgms\)"], 1,
         r"\(p=mv=3\times4\). \(24\ \mathrm J\), c'est son énergie cinétique."),
        (r"Un objet va dans le sens contraire de l'axe \((Ox)\), à \(2\ms\). Sur cet axe, sa vitesse se note :",
         [r"\(-2\ms\)", r"\(2\ms\)", r"\(0\)"], 0,
         r"Le signe dit le sens. La valeur de la vitesse, elle, reste \(2\ms\)."),
        (r"Pendant le choc de deux chariots, la force de 1 sur 2 et la force de 2 sur 1 :",
         [r"sont égales si les masses sont égales", r"sont dans le même sens", r"ont la même valeur et des sens contraires"], 2,
         r"Ce sont les actions réciproques. C'est vrai pour toutes les masses."),
    ]),

    # 1. Comprendre
    r"""<h4>Deux wagons qui s'accrochent</h4>
<p>Un wagon roule vers un autre, immobile. Ils s'accrochent. <strong>À quelle vitesse repartent-ils ?</strong></p>
<p>Le TEC est bloqué : personne ne connaît les forces du choc. Mais ce que l'un perd en élan, l'autre le gagne. C'est l'idée de toute l'étape.</p>
"""
    + video("dyn-choc.mp4", 'Choc mou, choc élastique, recul : la quantité de mouvement', "8 min 12")
    + retenir(corps=r"<p>Le système est <strong>isolé</strong> s'il ne subit aucune force extérieure, <strong>pseudo-isolé</strong> "
              r"si elles se compensent. Alors sa quantité de mouvement totale se conserve :</p>"
              r"\[m_1\vec v_1+m_2\vec v_2=m_1\vec v_1\,'+m_2\vec v_2\,'\]"
              r"<p>Sans prime : juste avant. Avec prime : juste après.</p>",
              label="L'outil de l'étape")
    + modele("Le choc mou", figure("chocs-mou",
                 alt="Avant : le wagon de 20 tonnes arrive à 3 mètres par seconde sur le wagon de 10 tonnes immobile. "
                     "Après : ils roulent attelés à la vitesse v prime.",
                 legende="Deux wagons qui s'attellent sur une voie horizontale."), r"La vitesse commune \(v'\) des deux objets accrochés.", r"La quantité de mouvement, seule. Après le choc, il n'y a plus qu'un objet de masse \(m_1+m_2\).", r"\[v'=\frac{m_1v_1+m_2v_2}{m_1+m_2}\]<p>\(v_1\) et \(v_2\) sont comptées avec leur signe sur l'axe.</p>", r"Écrire que l'énergie cinétique se conserve : elle diminue toujours dans un choc mou. Ou oublier le signe "
          r"moins quand les deux objets arrivent face à face.", r"""<p>Système {deux wagons}, pseudo-isolé : poids et réactions des rails se compensent.</p>
<p>\(m_1\vec v_1+m_2\vec v_2=(m_1+m_2)\,\vec v\,'\), avec \(\vec v_2=\vec 0\) car le wagon 2 est immobile.</p>
<p>Sur \((Ox)\) : \(m_1v_1=(m_1+m_2)\,v'\), donc <u>\(v'=\dfrac{m_1v_1}{m_1+m_2}\)</u>.</p>
<p>Application numérique : \(v'=\dfrac{20\times3}{30}\), <u>\(v'=2\ms\)</u>. (Les masses peuvent rester en
tonnes : l'unité se simplifie dans la fraction.)</p>
<p><strong>Énergie</strong>, avec les masses en kg cette fois. Avant : \(\frac12m_1v_1^2=\frac12\times20\,000\times3^2=90\,000\ \mathrm J\). Après :
\(\frac12(m_1+m_2)v'^2=\frac12\times30\,000\times2^2=60\,000\ \mathrm J\). <u>\(30\,000\ \mathrm J\) sont perdus</u> en chaleur et en déformation.</p>
<p><strong>Et s'ils arrivaient face à face</strong>, à \(3\ms\) chacun ? Alors \(v_2=-3\ms\), et
\(v'=\dfrac{m_1v_1+m_2v_2}{m_1+m_2}\)</p>
<p>\(=\dfrac{20\times3-10\times3}{30}=1\ms\) : l'ensemble part dans le sens du plus lourd.</p>"""),

    # 2. Les cas voisins
    p(r"<strong>Les cas voisins.</strong> Même système, même loi. Demande-toi seulement : <strong>combien d'inconnues ?</strong> Une seule : la quantité de mouvement suffit. Deux : il faut une seconde équation. <strong>Et combien de directions ?</strong> Si les objets ne restent pas sur une ligne, on projette sur deux axes.")
    + cas("Le choc élastique", figure("chocs-elastique",
                   alt="Avant : la boule 1 arrive à 4 mètres par seconde sur la boule 2 immobile. Après : les deux boules "
                       "roulent séparément, vers la droite.",
                   legende=r"\(m_1=0{,}3\ \mathrm{kg}\) et \(m_2=0{,}1\ \mathrm{kg}\). La boule 2 est immobile au départ."), r"Les deux vitesses \(v_1'\) et \(v_2'\).", r"La quantité de mouvement <strong>et</strong> l'énergie cinétique.", r"<p>Si l'objet 2 est immobile avant le choc :</p>"
            r"\[v_1'=\frac{m_1-m_2}{m_1+m_2}\,v_1\qquad v_2'=\frac{2m_1}{m_1+m_2}\,v_1\]"
            r"<p>\(m_1\gt m_2\) : l'objet 1 continue. \(m_1=m_2\) : il s'arrête et l'objet 2 part avec la vitesse \(v_1\). "
            r"\(m_1\lt m_2\) : il rebondit.</p>", r"Utiliser ces deux formules quand l'objet 2 roule déjà. Elles ne marchent que s'il est immobile. Dans l'autre cas, on "
            r"repart des deux conservations (volet ci-dessous).", r"""<p>Système {deux boules}, pseudo-isolé. Choc élastique, donc les deux grandeurs se conservent.</p>
<p>Sur \((Ox)\) : \(m_1v_1=m_1v_1'+m_2v_2'\). \((1)\)</p>
<p>Énergie cinétique : \(\frac12m_1v_1^2=\frac12m_1v_1'^2+\frac12m_2v_2'^2\). \((2)\)</p>
<p>\((1)\) et \((2)\) donnent \(v_1+v_1'=v_2'\) (démonstration dans le volet). On remplace dans \((1)\) :</p>
<p><u>\(v_1'=\dfrac{m_1-m_2}{m_1+m_2}\,v_1\)</u> et <u>\(v_2'=\dfrac{2m_1}{m_1+m_2}\,v_1\)</u>.</p>
<p>Application numérique : \(v_1'=\dfrac{0{,}2}{0{,}4}\times4\), <u>\(v_1'=2\ms\)</u>. \(v_2'=\dfrac{0{,}6}{0{,}4}\times4\), <u>\(v_2'=6\ms\)</u>.</p>
<p><strong>Vérification.</strong> Quantité de mouvement : \(0{,}6+0{,}6=1{,}2\kgms\). Énergie : avant \(2{,}4\ \mathrm J\), après
\(0{,}6+1{,}8=2{,}4\ \mathrm J\). Tout est conservé.</p>""", volet("Démonstration des deux formules (à savoir refaire)",
                  r"<p>On met l'objet 1 d'un côté, l'objet 2 de l'autre.</p>"
                  r"<p>Quantité de mouvement : \(m_1(v_1-v_1')=m_2v_2'\). \((1)\)</p>"
                  r"<p>Énergie (on simplifie les \(\frac12\)) : \(m_1(v_1^2-v_1'^2)=m_2v_2'^2\), "
                  r"soit \(m_1(v_1-v_1')(v_1+v_1')=m_2v_2'^2\). \((2)\)</p>"
                  r"<p>On divise \((2)\) par \((1)\). On en a le droit : l'objet 2 a été heurté, donc \(v_2'\neq0\). Il reste "
                  r"\(v_1+v_1'=v_2'\). \((3)\)</p>"
                  r"<p>On remplace \(v_2'\) dans \((1)\) : \(m_1v_1-m_1v_1'=m_2v_1+m_2v_1'\), donc "
                  r"\((m_1-m_2)\,v_1=(m_1+m_2)\,v_1'\). C'est la première formule.</p>"
                  r"<p>Avec \((3)\) : \(v_2'=v_1\left(1+\dfrac{m_1-m_2}{m_1+m_2}\right)=\dfrac{2m_1}{m_1+m_2}\,v_1\).</p>")
            + volet("Et si l'objet 2 roule déjà ?",
                    r"<p>Même démarche. Les deux conservations donnent \(v_1+v_1'=v_2+v_2'\), avec les signes.</p>"
                    r"<p>Exemple : \(m_1=0{,}2\ \mathrm{kg}\), \(v_1=3\ms\) ; \(m_2=0{,}4\ \mathrm{kg}\) arrive en face, "
                    r"\(v_2=-1{,}5\ms\).</p>"
                    r"<p>Quantité de mouvement : \(0{,}2\times3-0{,}4\times1{,}5=0\), donc \(0{,}2\,v_1'+0{,}4\,v_2'=0\) et "
                    r"\(v_1'=-2v_2'\).</p>"
                    r"<p>Deuxième relation : \(3+v_1'=-1{,}5+v_2'\), donc \(4{,}5=3v_2'\).</p>"
                    r"<p>\(v_2'=1{,}5\ms\) et \(v_1'=-3\ms\) : chacun repart d'où il vient.</p>"))
    + cas("Le choc à deux dimensions : le billard", figure("chocs-billard",
                   alt="La boule blanche arrive sur l'axe Ox avec la vitesse v1 et heurte une boule immobile. Après, elle part vers le haut avec l'angle alpha, "
                       "et l'autre boule part vers le bas avec l'angle bêta.",
                   legende=r"La boule 1 ne touche pas la boule 2 en plein milieu : chacune part de son côté. En rose, ce que l'on cherche."),
            r"Les vitesses \(v_1'\) et \(v_2'\), et les angles \(\alpha\) et \(\beta\) avec la direction de départ.",
            r"La quantité de mouvement, projetée sur <strong>deux axes</strong>. Si le choc est élastique, on ajoute l'énergie cinétique.",
            r"\[m_1\vec v_1=m_1\vec v_1\,'+m_2\vec v_2\,'\]"
            r"<p>Sur \((Ox)\) :</p>\[m_1v_1=m_1v_1'\cos\alpha+m_2v_2'\cos\beta\]<p>Sur \((Oy)\) :</p>\[0=m_1v_1'\sin\alpha-m_2v_2'\sin\beta\]"
            r"<p>Choc élastique :</p>\[\tfrac12m_1v_1^2=\tfrac12m_1v_1'^2+\tfrac12m_2v_2'^2\]"
            r"<p><strong>Si les masses sont égales</strong> et le choc élastique, les deux boules partent à angle droit :</p>"
            r"\[\alpha+\beta=90^\circ\]\[v_1'=v_1\cos\alpha\qquad v_2'=v_1\sin\alpha\]",
            r"Ajouter les valeurs des vitesses, \(v_1=v_1'+v_2'\). Les vecteurs ne sont pas alignés : il faut projeter.",
            r"""<p>Deux boules de billard de même masse. La blanche arrive à \(v_1=2\ms\) et repart avec un angle \(\alpha=37^\circ\) (\(\cos\alpha=0{,}8\),
\(\sin\alpha=0{,}6\)). Le choc est élastique.</p>
<p>Système {deux boules}, pseudo-isolé. Les masses se simplifient : \(\vec v_1=\vec v_1\,'+\vec v_2\,'\) et \(v_1^2=v_1'^2+v_2'^2\).</p>
<p>Les trois vecteurs forment un triangle, et la seconde égalité est celle de Pythagore : le triangle est rectangle, d'hypoténuse \(v_1\). Donc
<u>\(\beta=90^\circ-\alpha\)</u>, <u>\(v_1'=v_1\cos\alpha\)</u> et <u>\(v_2'=v_1\sin\alpha\)</u>.</p>
<p>Application numérique : <u>\(\beta=53^\circ\)</u>, <u>\(v_1'=1{,}6\ms\)</u>, <u>\(v_2'=1{,}2\ms\)</u>.</p>
<p><strong>Vérification</strong> sur \((Oy)\) : \(v_1'\sin\alpha=1{,}6\times0{,}6=0{,}96\) et \(v_2'\sin\beta=1{,}2\times0{,}8=0{,}96\). C'est égal.</p>""",
            volet("Démonstration de l'angle droit, par le calcul",
                  r"<p>On élève \(\vec v_1=\vec v_1\,'+\vec v_2\,'\) au carré (produit scalaire) :</p>"
                  r"\[v_1^2=v_1'^2+v_2'^2+2\,\vec v_1\,'\cdot\vec v_2\,'\]"
                  r"<p>L'énergie donne \(v_1^2=v_1'^2+v_2'^2\). Il reste \(\vec v_1\,'\cdot\vec v_2\,'=0\) : les deux vecteurs sont perpendiculaires.</p>"
                  r"<p>L'exception : le choc de face. La boule 1 s'arrête, \(\vec v_1\,'=\vec 0\), et il n'y a plus d'angle.</p>"))
    + cas("Le recul d'une arme", figure("chocs-recul",
                   alt="Avant : le fusil et la balle sont immobiles. Après : la balle part vers la droite, le fusil recule "
                       "vers la gauche. Les deux quantités de mouvement ont la même valeur.",
                   legende="Même élan des deux côtés, en sens contraires. Le fusil est lourd, donc il recule lentement."), r"La vitesse de recul \(v_1'\) de l'arme.", r"La quantité de mouvement. C'est l'inverse d'un choc mou : un seul objet se sépare en deux.", r"<p>Avant le tir, tout est immobile : le total est nul. Il reste nul juste après.</p>"
            r"\[\vec 0=m_1\vec v_1\,'+m_2\vec v_2\,'\qquad\text{donc}\qquad\vec v_1\,'=-\frac{m_2}{m_1}\,\vec v_2\,'\]", r"Laisser la masse de la balle en grammes et celle du fusil en kilogrammes.", r"""<p>Un fusil de \(4\ \mathrm{kg}\), immobile et libre de reculer, tire horizontalement une balle de \(10\ \mathrm g\) à
\(800\ms\).</p>
<p>Système {fusil + balle}, pseudo-isolé pendant le tir. La poussée des gaz est une force intérieure.</p>
<p>Avant : \(\vec p=\vec 0\). Après : \(m_1\vec v_1\,'+m_2\vec v_2\,'\).</p>
<p>Sur \((Ox)\), dans le sens de la balle : \(0=m_1v_1'+m_2v_2'\), donc <u>\(v_1'=-\dfrac{m_2}{m_1}\,v_2'\)</u>.</p>
<p>Application numérique : \(v_1'=-\dfrac{0{,}01}{4}\times800=-2\ms\).
<u>Le fusil recule à \(2\ms\).</u></p>""", volet("Qui reçoit le plus d'énergie ?",
                  r"<p>La balle : \(\frac12m_2v_2'^2=\frac12\times0{,}01\times800^2=3200\ \mathrm J\). Le fusil : "
                  r"\(\frac12m_1v_1'^2=\frac12\times4\times2^2=8\ \mathrm J\).</p>"
                  r"<p>Les élans sont égaux, les énergies non. Avant le tir, l'énergie cinétique était nulle : elle vient de la "
                  r"poudre. Elle n'est donc pas conservée ici.</p>"))
    + cas("Avant, pendant, après : le problème complet", figure("chocs-pendule",
                   alt="Une balle arrive sur un bloc suspendu à un fil, s'y enfonce, puis l'ensemble monte d'une hauteur h.",
                   legende="On coupe l'histoire en morceaux. Chaque morceau a son outil."), r"Une hauteur, une distance ou une vitesse, loin du choc.", r"<strong>Pendant</strong> le choc : la quantité de mouvement. <strong>Avant</strong> et <strong>après</strong> : le "
            r"TEC (ou l'énergie mécanique sans frottement).", r"<p>La vitesse à la fin d'un morceau est la vitesse au début du suivant.</p>", r"Écrire le TEC d'un seul coup, du début à la fin, en passant par-dessus le choc. L'énergie perdue pendant le choc serait "
            r"oubliée.", r"""<p>Une balle (\(m=20\ \mathrm g\), \(v=200\ms\)) s'enfonce dans un bloc suspendu (\(M=1{,}98\ \mathrm{kg}\)). De quelle
hauteur \(h\) l'ensemble monte-t-il ? On prend \(g=10\mss\).</p>
<p><strong>Pendant le choc.</strong> La balle reste dans le bloc : choc mou. Juste à cet instant, le fil est vertical : la tension et
les poids sont verticaux, donc la quantité de mouvement se conserve <strong>sur l'axe horizontal</strong>.
\(mv=(M+m)\,V\), donc <u>\(V=\dfrac{mv}{M+m}\)</u>. Application numérique : \(V=\dfrac{0{,}02\times200}{2}\), <u>\(V=2\ms\)</u>.</p>
<p><strong>Après le choc.</strong> TEC pour l'ensemble, jusqu'au point le plus haut, où la vitesse est nulle :</p>
<p>\(0-\frac12(M+m)V^2=W(\vec P)+W(\vec T)\).</p>
<p>\(W(\vec T)=0\), car le fil est toujours perpendiculaire à la trajectoire. \(W(\vec P)=-(M+m)gh\), car l'ensemble monte.</p>
<p>Donc <u>\(h=\dfrac{V^2}{2g}\)</u>. Si on demande \(h\) avec les données de départ : \(h=\dfrac{m^2v^2}{2g\,(M+m)^2}\).</p>
<p>Application numérique : \(h=\dfrac{4}{20}\), <u>\(h=0{,}2\ \mathrm m\)</u>.</p>
<p><strong>Avec le piège</strong>, on aurait écrit \(\frac12mv^2=(M+m)gh\), soit \(h=20\ \mathrm m\) : cent fois trop. En réalité, le choc
transforme \(396\ \mathrm J\) sur \(400\) en chaleur et en déformation.</p>"""),

    # 3. Avec un guide
    r"""<p>Un problème complet, dans l'ordre : une descente, un choc, puis deux suites. <strong>Avant de calculer</strong>, écris
l'outil à côté de chaque question.</p>
"""
    + volet("Vérifier mes choix d'outils",
            r"<p>Question 1 : une vitesse, avant le choc → TEC.</p>"
            r"<p>Questions 2 et 3 : juste après un choc élastique → quantité de mouvement et énergie cinétique.</p>"
            r"<p>Question 4 : une hauteur, après le choc → TEC.</p>"
            r"<p>Question 5 : une distance avec frottement, après le choc → TEC.</p>"
            r"<p>Question 6 : juste après un choc mou → quantité de mouvement seule.</p>")
    + guide_court(r"<p>Une boule \(B_1\) (\(m_1=100\ \mathrm g\)) est attachée à un fil de longueur \(L=1{,}6\ \mathrm m\). On l'écarte de "
        r"\(60^\circ\) et on la lâche sans vitesse. Quand le fil est vertical, elle heurte une boule \(B_2\) "
        r"(\(m_2=300\ \mathrm g\)) immobile sur le sol. Le choc est parfaitement élastique. On prend \(g=10\mss\).</p>"
        + figure("chocs-guide",
                 alt="Le pendule B1 est écarté de 60 degrés. En bas, B2 est posée sur un sol horizontal rugueux."), [
            (r"Calcule la vitesse \(v_1\) de \(B_1\) juste avant le choc.",
             r"<p>Cherche d'abord la hauteur \(h\) de la descente. Le fil vertical mesure \(L\) ; quand il est incliné, sa hauteur "
             r"n'est plus que \(L\cos60^\circ\).</p>",
             r"<p>\(h=L-L\cos60^\circ=L(1-\cos60^\circ)=0{,}8\ \mathrm m\).</p>"
             r"<p>TEC : \(\frac12m_1v_1^2-0=W(\vec P)+W(\vec T)\). \(W(\vec T)=0\) (tension perpendiculaire à la trajectoire) et "
             r"\(W(\vec P)=m_1gh\) (elle descend).</p>"
             r"<p><u>\(v_1=\sqrt{2gh}=\sqrt{2gL(1-\cos60^\circ)}\)</u>. Application numérique : \(v_1=\sqrt{16}\), <u>\(v_1=4\ms\)</u>.</p>"),
            (r"Écris les deux équations du choc, projetées sur un axe horizontal dans le sens de \(\vec v_1\).",
             r"<p>« Parfaitement élastique » : deux grandeurs se conservent. \(B_2\) est immobile avant.</p>",
             r"<p>Système {\(B_1\) ; \(B_2\)}, pseudo-isolé sur l'axe horizontal pendant le choc.</p>"
             r"<p>\(m_1v_1=m_1v_1'+m_2v_2'\).</p>"
             r"<p>\(\frac12m_1v_1^2=\frac12m_1v_1'^2+\frac12m_2v_2'^2\).</p>"),
            (r"Calcule \(v_1'\) et \(v_2'\). Que fait \(B_1\) ?",
             r"<p>Les deux équations donnent \(v_1+v_1'=v_2'\). Remplace \(v_2'\) dans la première.</p>",
             r"<p>\(m_1v_1=m_1v_1'+m_2(v_1+v_1')\), donc <u>\(v_1'=\dfrac{m_1-m_2}{m_1+m_2}\,v_1\)</u>. Puis \(v_2'=v_1+v_1'\), <u>\(v_2'=\dfrac{2m_1}{m_1+m_2}\,v_1\)</u>.</p>"
             r"<p>Application numérique : \(v_1'=\dfrac{-0{,}2}{0{,}4}\times4\), <u>\(v_1'=-2\ms\)</u>. \(v_2'=\dfrac{0{,}2}{0{,}4}\times4\), <u>\(v_2'=2\ms\)</u>.</p>"
             r"<p>Le signe moins dit que \(B_1\) <strong>repart en arrière</strong>. C'est normal : elle est plus légère que "
             r"\(B_2\).</p>"),
            (r"De quelle hauteur \(h'\) la boule \(B_1\) remonte-t-elle ? Quel angle \(\beta\) fait alors le fil avec la "
             r"verticale ?",
             r"<p>TEC après le choc, jusqu'à l'arrêt. Puis reprends la relation entre hauteur et angle de la question 1.</p>",
             r"<p>\(0-\frac12m_1v_1'^2=-m_1gh'\), donc <u>\(h'=\dfrac{v_1'^2}{2g}\)</u> \(=\dfrac{4}{20}\), <u>\(h'=0{,}2\ \mathrm m\)</u>.</p>"
             r"<p>\(h'=L(1-\cos\beta)\), donc <u>\(\cos\beta=1-\dfrac{h'}{L}\)</u> \(=1-\dfrac{0{,}2}{1{,}6}=0{,}875\), <u>\(\beta\approx29^\circ\)</u>.</p>"),
            (r"\(B_2\) glisse ensuite sur le sol, avec un frottement constant \(f=0{,}3\ \mathrm N\). Sur quelle distance \(d\) "
             r"s'arrête-t-elle ?",
             r"<p>TEC pour \(B_2\) seule. Quelle est sa vitesse au départ de ce morceau ?</p>",
             r"<p>\(0-\frac12m_2v_2'^2=W(\vec P)+W(\vec R_N)+W(\vec f)\)</p><p>\(=0+0-f\,d\).</p>"
             r"<p>Donc <u>\(d=\dfrac{m_2v_2'^2}{2f}\)</u>. Application numérique : \(d=\dfrac{0{,}3\times4}{2\times0{,}3}\), "
             r"<u>\(d=2\ \mathrm m\)</u>.</p>"),
            (r"On recommence avec de la pâte à modeler entre les boules : elles restent collées. Calcule leur vitesse juste après, et "
             r"l'énergie cinétique perdue.",
             r"<p>Le type de choc a changé : combien d'inconnues ? Combien d'équations ?</p>",
             r"<p>\(m_1v_1=(m_1+m_2)\,v'\), donc <u>\(v'=\dfrac{m_1v_1}{m_1+m_2}\)</u> \(=\dfrac{0{,}4}{0{,}4}\), <u>\(v'=1\ms\)</u>.</p>"
             r"<p>Avant : \(\frac12\times0{,}1\times16=0{,}8\ \mathrm J\). Après : \(\frac12\times0{,}4\times1=0{,}2\ \mathrm J\). "
             r"<u>Perte : \(0{,}6\ \mathrm J\).</u></p>"),
        ], garde=3, sujet='ce problème'),

    # 4. Seul
    exercice(1, "★★", r"<p><strong>Vrai ou faux compte rendu ?</strong> Un chariot de \(2\ \mathrm{kg}\) arrive à \(3\ms\) sur un chariot de "
               r"\(1\ \mathrm{kg}\) immobile, sur un rail horizontal sans frottement. Trois élèves annoncent les vitesses mesurées "
               r"après le choc :</p>"
               r"""<div class="table-wrap"><table><thead><tr><th></th><th>\(v_1'\)</th><th>\(v_2'\)</th></tr></thead><tbody>"""
               r"<tr><td>Awa</td><td>\(1\ms\)</td><td>\(4\ms\)</td></tr>"
               r"<tr><td>Modou</td><td>\(1{,}5\ms\)</td><td>\(3\ms\)</td></tr>"
               r"<tr><td>Fatou</td><td>\(2\ms\)</td><td>\(3\ms\)</td></tr></tbody></table></div>"
               r"<p>a) Un des trois résultats est impossible. Lequel ?</p>"
               r"<p>b) Pour les deux autres, le choc est-il élastique ? Est-il mou ?</p>", r"<p>Un résultat possible doit d'abord conserver la quantité de mouvement. Calcule-la avant, puis après, pour chacun. "
               r"L'énergie cinétique vient ensuite.</p>", r"""<p>Avant : \(p=2\times3=6\kgms\) et \(E_c=\frac12\times2\times9=9\ \mathrm J\).</p>
<p>a) Après. Awa : \(2+4=6\). Modou : \(3+3=6\). Fatou : \(4+3=7\kgms\). <u>Le résultat de Fatou est impossible</u> : la quantité
de mouvement doit se conserver.</p>
<p>b) Awa : \(E_c=1+8=9\ \mathrm J\). <u>Le choc est élastique.</u></p>
<p>Modou : \(E_c=2{,}25+4{,}5=6{,}75\ \mathrm J\). De l'énergie est perdue : <u>il n'est pas élastique</u>. Il n'est pas mou non plus :
les chariots n'ont pas la même vitesse après.</p>""", r"<p>Mou et élastique sont les deux cas extrêmes. Un choc réel est souvent entre les deux. L'énoncé donne alors une des "
               r"vitesses.</p>")
    + exercice(2, "★★★ type bac", r"<p><strong>Descente, choc, remontée.</strong> Un solide \(S_1\) de masse \(m_1=200\ \mathrm g\) part sans vitesse du "
               r"point \(A\) et glisse sans frottement sur un plan incliné, \(AB=1{,}6\ \mathrm m\), \(\alpha=30^\circ\). Il continue sur "
               r"un plan horizontal \(BC=2\ \mathrm m\), où il subit un frottement constant \(f=0{,}35\ \mathrm N\). En \(C\), il heurte "
               r"un solide \(S_2\) immobile, de masse \(m_2=100\ \mathrm g\). Le choc est parfaitement élastique. \(S_2\) monte ensuite "
               r"sans frottement sur un second plan incliné \(CD\) de même angle \(\alpha\). On prend \(g=10\mss\) et on admet que "
               r"la vitesse garde la même valeur en \(B\) et au début de la montée.</p>"
               + figure("chocs-bac",
                        alt="Plan incliné AB lisse, palier BC rugueux, S2 immobile en C, puis plan incliné CD lisse.")
               + r"<p>1. Calcule la vitesse \(v_B\) de \(S_1\) en \(B\).</p>"
               r"<p>2. Calcule sa vitesse \(v_C\) juste avant le choc.</p>"
               r"<p>3. Établis les expressions de \(v_1'\) et \(v_2'\) juste après le choc, en fonction de \(m_1\), \(m_2\) et "
               r"\(v_C\).</p>"
               r"<p>4. Calcule-les, puis vérifie que l'énergie cinétique se conserve.</p>"
               r"<p>5. Quelle distance \(S_2\) parcourt-il sur le plan \(CD\) avant de s'arrêter ?</p>"
               r"<p>6. On remplace \(S_2\) par un solide de même masse qui reste collé à \(S_1\). Quelle distance l'ensemble "
               r"parcourt-il sur \(CD\) ? Quelle énergie cinétique le choc fait-il perdre ?</p>", r"<p>Trois morceaux : avant, pendant, après le choc. Pour la question 3, sers-toi de la démonstration du choc élastique. Pour les "
               r"questions 5 et 6, la hauteur est \(h=d\sin\alpha\).</p>", r"""<p>1. TEC pour \(S_1\) entre \(A\) et \(B\) : </p><p>\(\frac12m_1v_B^2-0=W(\vec P)+W(\vec R_N)\)</p><p>\(=m_1g\,AB\sin\alpha+0\).
<u>\(v_B=\sqrt{2g\,AB\sin\alpha}\)</u> \(=\sqrt{2\times10\times0{,}8}\), <u>\(v_B=4\ms\)</u>.</p>
<p>2. Entre \(B\) et \(C\), \(\vec P\) et \(\vec R_N\) ne travaillent pas : \(\frac12m_1v_C^2-\frac12m_1v_B^2=-f\,BC\), donc
\(v_C=\sqrt{v_B^2-\dfrac{2f\,BC}{m_1}}=\sqrt{16-7}\), <u>\(v_C=3\ms\)</u>.</p>
<p>3. Système {\(S_1\) ; \(S_2\)}, pseudo-isolé pendant le choc. Sur l'axe \(\overrightarrow{BC}\) :</p>
<p>\(m_1(v_C-v_1')=m_2v_2'\) \((1)\) et, choc élastique, \(m_1(v_C^2-v_1'^2)=m_2v_2'^2\) \((2)\).</p>
<p>\(v_2'\neq0\), donc on divise \((2)\) par \((1)\) : \(v_C+v_1'=v_2'\). On remplace dans \((1)\) :</p>
<p><u>\(v_1'=\dfrac{m_1-m_2}{m_1+m_2}\,v_C\)</u> et <u>\(v_2'=\dfrac{2m_1}{m_1+m_2}\,v_C\)</u>.</p>
<p>4. \(v_1'=\dfrac{100}{300}\times3\), <u>\(v_1'=1\ms\)</u>. \(v_2'=\dfrac{400}{300}\times3\), <u>\(v_2'=4\ms\)</u>.</p>
<p>Avant : \(\frac12\times0{,}2\times9=0{,}9\ \mathrm J\). Après : \(0{,}1+0{,}8=0{,}9\ \mathrm J\). Elle se conserve.</p>
<p>5. TEC pour \(S_2\), jusqu'à l'arrêt : \(0-\frac12m_2v_2'^2=-m_2g\,d\sin\alpha\) (il monte, le travail du poids est négatif), donc
\(d=\dfrac{v_2'^2}{2g\sin\alpha}=\dfrac{16}{10}\), <u>\(d=1{,}6\ \mathrm m\)</u>.</p>
<p>6. Choc mou : \(m_1v_C=(m_1+m_2)\,v'\), donc \(v'=\dfrac{m_1v_C}{m_1+m_2}=\dfrac{0{,}6}{0{,}3}=2\ms\). Puis \(d'=\dfrac{v'^2}{2g\sin\alpha}\),
<u>\(d'=0{,}4\ \mathrm m\)</u>.</p>
<p>Énergie : \(0{,}9\ \mathrm J\) avant, \(\frac12\times0{,}3\times4=0{,}6\ \mathrm J\) après. <u>Perte : \(0{,}3\ \mathrm J\).</u></p>""", r"<p>À la question 3, « établis » demande la démonstration. Donner seulement les formules ne suffit pas.</p>")
    + en_plus('les boules de pétanque (★)', r"<p><strong>Les boules de pétanque.</strong> Une boule de \(700\ \mathrm g\) arrive à \(5\ms\) sur une boule identique, "
             r"immobile. Le choc est parfaitement élastique et se fait en ligne droite.</p>"
             r"<p>a) Calcule les deux vitesses juste après le choc.</p>"
             r"<p>b) Même question si la boule immobile est un cochonnet de \(14\ \mathrm g\). Compare avec \(2v_1\).</p>", r"<p>La boule 2 est immobile : tu peux utiliser les deux formules du choc élastique.</p>", r"""<p>Système {deux objets}, pseudo-isolé. Choc élastique, cible immobile.</p>
<p>a) \(m_1=m_2\) : \(v_1'=0\) et \(v_2'=v_1\). <u>La première s'arrête net, la seconde part à \(5\ms\).</u></p>
<p>b) \(v_1'=\dfrac{700-14}{714}\times5\), <u>\(v_1'\approx4{,}8\ms\)</u>. \(v_2'=\dfrac{2\times700}{714}\times5\),
<u>\(v_2'\approx9{,}8\ms\)</u>.</p>
<p>La boule est à peine freinée, et le cochonnet part presque à \(2v_1=10\ms\).</p>""")
    + en_plus('les deux palets (★★)', r"<p><strong>Les deux palets.</strong> Sur une table à coussin d'air, un palet de masse \(m_1=0{,}3\ \mathrm{kg}\) arrive à \(v_1=4\ms\) sur un palet "
               r"immobile de masse \(m_2=0{,}5\ \mathrm{kg}\). Après le choc, le premier palet part <strong>perpendiculairement</strong> à sa direction de départ, à \(v_1'=2\ms\).</p>"
               r"<p>a) Fais un schéma, puis projette la conservation de la quantité de mouvement sur \((Ox)\) et sur \((Oy)\).</p>"
               r"<p>b) Exprime \(\tan\beta\), puis \(v_2'\), en fonction des données. Calcule-les.</p><p>c) Le choc est-il élastique ?</p>",
               r"<p>Ici \(\alpha=90^\circ\). Sur \((Ox)\), le premier palet n'apporte plus rien après le choc.</p>", r"""<p>a) Système {deux palets}, pseudo-isolé. Sur \((Ox)\) : \(m_1v_1=m_2v_2'\cos\beta\). \((1)\)</p>
<p>Sur \((Oy)\) : \(0=m_1v_1'-m_2v_2'\sin\beta\). \((2)\)</p>
<p>b) On divise \((2)\) par \((1)\) : <u>\(\tan\beta=\dfrac{v_1'}{v_1}\)</u> \(=0{,}5\), <u>\(\beta\approx27^\circ\)</u>.</p>
<p>On élève au carré et on ajoute : <u>\(v_2'=\dfrac{m_1}{m_2}\sqrt{v_1^2+v_1'^2}\)</u> \(=0{,}6\times\sqrt{20}\), <u>\(v_2'\approx2{,}7\ms\)</u>.</p>
<p>c) Avant : \(\frac12m_1v_1^2=2{,}4\ \mathrm J\). Après : \(\frac12m_1v_1'^2+\frac12m_2v_2'^2=0{,}6+1{,}8=2{,}4\ \mathrm J\). <u>Oui, il est élastique.</u></p>
<p>L'angle entre les deux palets vaut \(90^\circ+27^\circ\), pas \(90^\circ\) : les masses ne sont pas égales.</p>""")
    + en_plus('le canon sur roues (★★)', r"<p><strong>Le canon sur roues.</strong> Un canon de \(1000\ \mathrm{kg}\), immobile sur un sol horizontal, tire "
               r"horizontalement un obus de \(10\ \mathrm{kg}\) à \(200\ms\).</p>"
               r"<p>a) Calcule la vitesse de recul du canon.</p>"
               r"<p>b) Après le tir, le canon est freiné par une force constante \(f=500\ \mathrm N\). Sur quelle distance "
               r"recule-t-il ?</p>"
               r"<p>c) Pendant combien de temps recule-t-il ?</p>"
               r"<p>d) On veut réduire le recul de moitié avec la même force \(f\). Un élève propose de doubler la masse du canon. "
               r"A-t-il raison ?</p>", r"<p>a) Tout est immobile avant. b) Une distance, sans durée. c) Une durée. d) Écris la distance avec des lettres, en "
               r"remplaçant la vitesse de recul par son expression.</p>", r"""<p>a) Système {canon + obus}, pseudo-isolé pendant le tir. Sur un axe dans le sens de l'obus :
\(0=Mv_1'+mv\), donc <u>\(v_1'=-\dfrac{m}{M}\,v\)</u> \(=-\dfrac{10}{1000}\times200=-2\ms\). <u>Il recule à \(2\ms\).</u></p>
<p>b) TEC pour le canon : \(0-\frac12Mv_1'^2=-f\,d\) (le poids et la réaction ne travaillent pas), donc
<u>\(d=\dfrac{Mv_1'^2}{2f}\)</u> \(=\dfrac{1000\times4}{1000}\), <u>\(d=4\ \mathrm m\)</u>.</p>
<p>c) TCI sur l'axe du recul : \(-f=Ma\), donc \(a=-\dfrac fM=-0{,}5\mss\). \(\Delta t=\dfrac{\Delta v}{a}=\dfrac{0-2}{-0{,}5}\),
<u>\(\Delta t=4\ \mathrm s\)</u>.</p>
<p>d) \(d=\dfrac{Mv_1'^2}{2f}\) et \(v_1'=\dfrac{mv}{M}\) (en valeur), donc \(d=\dfrac{(mv)^2}{2fM}\). Si \(M\) double, \(d\) est
divisée par 2. <u>Il a raison</u> : \(d=2\ \mathrm m\).</p>"""),

    qcm("sortie", [
        (r"Dans un choc mou, on peut écrire la conservation :",
         [r"de la quantité de mouvement seulement", r"de l'énergie cinétique seulement", r"des deux"], 0,
         r"Une partie de l'énergie cinétique devient chaleur et déformation."),
        (r"Une balle « s'enfonce » dans un bloc. Le choc est :",
         [r"élastique", r"mou", r"on ne peut pas savoir"], 1,
         r"Après le choc, la balle et le bloc ont la même vitesse."),
        (r"Une bille légère heurte une bille lourde immobile (choc élastique, de face). La bille légère :",
         [r"s'arrête", r"continue dans le même sens", r"repart en arrière"], 2,
         r"\(m_1\lt m_2\), donc \(v_1'=\dfrac{m_1-m_2}{m_1+m_2}\,v_1\) est négative."),
        (r"Un fusil de \(5\ \mathrm{kg}\) tire une balle de \(10\ \mathrm g\) à \(500\ms\). Il recule à :",
         [r"\(1\ms\)", r"\(1000\ms\)", r"\(0{,}1\ms\)"], 0,
         r"\(\dfrac{0{,}01\times500}{5}=1\). Pense à convertir les grammes."),
        (r"Un pendule heurte une boule, qui glisse ensuite sur le sol. Pour trouver la distance d'arrêt, il faut :",
         [r"un seul TEC, du début à la fin", r"trois morceaux : avant, pendant, après le choc",
          r"seulement la quantité de mouvement"], 1,
         r"TEC, puis quantité de mouvement, puis TEC. On ne fait jamais passer le TEC par-dessus un choc."),
    ]),
    a_retenir([
        r"Choc ou recul : je prends les deux objets ensemble, et \(\vec p_{\text{avant}}=\vec p_{\text{après}}\).",
        r"Choc mou : une seule vitesse après, et l'énergie cinétique diminue.",
        r"Choc élastique : l'énergie cinétique se conserve aussi. Deux inconnues, deux équations.",
        r"Recul : le total est nul avant, donc nul après. Les deux parties s'éloignent en sens contraires.",
        r"Billard : deux directions, donc deux axes. À masses égales, choc élastique : les boules partent à \(90^\circ\).",
        r"Je choisis un axe et je garde les signes. Une vitesse négative veut dire « dans l'autre sens ».",
        r"Problème long : TEC avant, quantité de mouvement pendant, TEC après.",
    ]),
)


# ---------------------------------------------------------------- Étape 3 : mouvements rectilignes
CORPS["rectilignes"] = etape(
    qcm("entree", [
        (r"Un solide glisse sur un plan incliné d'angle \(\alpha\). Le long de la pente, la projection du poids vaut (en valeur) :",
         [r"\(mg\)", r"\(mg\cos\alpha\)", r"\(mg\sin\alpha\)"], 2, r"Sinus le long de la pente, cosinus perpendiculairement."),
        (r"Un mobile a \(v\gt0\) et \(a\lt0\) sur l'axe. Son mouvement est :",
         [r"retardé", r"accéléré", r"uniforme"], 0, r"\(a\cdot v\lt0\) : la vitesse diminue."),
        (r"On demande une distance d'arrêt, sans parler de durée. L'outil le plus direct est :",
         [r"le principe de l'inertie", r"le TEC", r"la quantité de mouvement"], 1, r"Une distance, pas de durée : TEC."),
    ]),

    # 1. Comprendre : une seule situation, la rampe
    r"""<h4>Une caisse sur une rampe</h4>
<p>On pose une caisse en haut d'une rampe et on la lâche. <strong>À quelle vitesse arrive-t-elle en bas ? En combien de temps ?</strong></p>
<p>Presque tous les problèmes de mécanique commencent ainsi. La vidéo explique d'où vient chaque terme, puis elle transforme la rampe pour obtenir
tous les autres mouvements en ligne droite : lancer vers le haut, sol plat, corde, chute libre. Le texte en dessous en garde l'essentiel, pour t'y retrouver ensuite.</p>
"""
    + video("dyn-mouvements-rectilignes.mp4", "Les mouvements rectilignes : la rampe, puis tous les autres cas", "10 min 22")
    + r"""<h4>L'essentiel à l'écrit</h4>"""
    + figure("rect-descente", alt="Un solide descend un plan incliné : poids vertical, réaction perpendiculaire au plan, "
                   "frottement vers le haut de la pente.")
    + p(r"\(m=2\ \mathrm{kg}\), \(\alpha=30^\circ\), \(AB=6\ \mathrm m\), \(f=4\ \mathrm N\), \(g=10\mss\), départ sans vitesse.")
    + figure("rect-descente-h", alt="Le triangle rectangle de la rampe : AB est l'hypoténuse, h est le côté en face de l'angle alpha.",
             legende=r"En rose, la hauteur descendue \(h\). Elle est en face de l'angle \(\alpha\) : \(h=AB\sin\alpha\).")
    + copie(p(r"<strong>La vitesse.</strong> Pas de durée dans la question : TEC entre \(A\) et \(B\).",
              r"\(\frac12mv_B^2-\frac12mv_A^2=W(\vec P)+W(\vec R_N)+W(\vec f)\)",
              r"\(v_A=0\) : elle part immobile. \(W(\vec R_N)=0\) : \(\vec R_N\) est perpendiculaire au déplacement. \(W(\vec f)=-f\,AB\) : \(\vec f\) est opposé au déplacement.",
              r"\(W(\vec P)=mgh\), et dans le triangle rectangle \(\sin\alpha=\dfrac{h}{AB}\), donc \(h=AB\sin\alpha\).",
              r"<u>\(v_B=\sqrt{2\,AB\left(g\sin\alpha-\dfrac fm\right)}\)</u>",
              r"Application numérique : \(v_B=\sqrt{12\times(5-2)}=\sqrt{36}\), <u>\(v_B=6\ms\)</u>."),
            "La vitesse, sur la copie")
    + copie(p(r"<strong>La durée.</strong> Il faut l'accélération : TCI, \(\vec P+\vec R_N+\vec f=m\vec a\).",
              r"Sur \((Ox)\), le long de la rampe, dans le sens du mouvement : \(mg\sin\alpha+0-f=ma\), donc <u>\(a=g\sin\alpha-\dfrac fm\)</u> \(=5-2\), <u>\(a=3\mss\)</u>.",
              r"Sur \((Oy)\), perpendiculaire : \(-mg\cos\alpha+R_N+0=0\), donc <u>\(R_N=mg\cos\alpha\approx17{,}3\ \mathrm N\)</u>.",
              r"On veut un temps, on connaît la variation de vitesse : \(a=\dfrac{\Delta v}{\Delta t}\), donc <u>\(\Delta t=\dfrac{v_B-0}{a}\)</u> \(=\dfrac{6}{3}\), <u>\(\Delta t=2\ \mathrm s\)</u>."),
            "La durée, sur la copie")
    + retenir(corps=r"<p>Quand \(a\) est constante :</p>\[a=\dfrac{\Delta v}{\Delta t}\]<p>si la question parle de <strong>temps</strong> ;</p>"
              r"\[a=\dfrac{\Delta (v^2)}{2\,d}\]<p>si elle parle de <strong>distance</strong>. \(\Delta(v^2)\), c'est \(v^2\) à l'arrivée moins \(v^2\) au départ.</p>"
              r"<p>La deuxième vient du TEC : la somme des forces vaut \(ma\), son travail vaut \(ma\,d\), donc \(\frac12m\,\Delta(v^2)=ma\,d\), et la masse se simplifie.</p>",
              label="Deux formules utiles")
    + p(r"<strong>Quel outil je prends ?</strong>", r"Une vitesse ou une distance, sans durée : <strong>TEC</strong>.",
        r"Une accélération, une force ou une durée : <strong>TCI</strong>, sur deux axes.",
        r"La vitesse est constante : <strong>principe de l'inertie</strong>, les forces se compensent.")
    + retenir(corps=r"<p>Les forces sont constantes, donc \(a\) est constante :</p>"
              r"\[v=at+v_0\]\[x=\tfrac12at^2+v_0t+x_0\]\[v^2-v_0^2=2a\,(x-x_0)\]"
              r"<p>\(a\cdot v\gt0\) : accéléré. \(a\cdot v\lt0\) : retardé.</p>", label="Les équations horaires"),

    # 2. Les cas voisins : seulement ce qui change
    p(r"<strong>La méthode de la rampe marche pour tous les mouvements en ligne droite.</strong> Voici les quatre cas voisins. À chaque nouveau schéma, on refait la même routine : "
      r"les forces, le TCI, la projection sur \((Ox)\), la projection sur \((Oy)\), puis \(a\). "
      r"L'exemple corrigé est là si tu en as besoin.")
    + variante("On lance la caisse vers le haut", figure("rect-montee", alt="Un solide lancé vers le haut du plan : le frottement est dirigé vers le bas de la pente, comme "
                   "la composante du poids.",
                   legende=r"En montée, \(\vec f\) et le poids freinent tous les deux."),
               r"Une seule force change de sens : le frottement. Il est toujours contre le mouvement, donc maintenant vers le bas de la pente. L'axe se retourne aussi : "
               r"il suit toujours le mouvement.",
               r"<br>TCI : \(\vec P+\vec R_N+\vec f=m\vec a\).<br>Sur \((Ox)\), vers le haut : \(-mg\sin\alpha+0-f=ma_1\).<br>Sur \((Oy)\) : \(-mg\cos\alpha+R_N+0=0\).<br>"
               r"Donc \(a_1=-\left(g\sin\alpha+\dfrac fm\right)\).<br>Quand il redescend, l'axe et \(\vec f\) se retournent : on retrouve \(a_2=g\sin\alpha-\dfrac fm\).",
               r"Garder la même accélération à l'aller et au retour. Et avant de dire qu'il redescend, vérifie que \(mg\sin\alpha\gt f\).",
               p(r"\(m=2\ \mathrm{kg}\), \(\alpha=30^\circ\), \(f=2\ \mathrm N\), lancé de \(O\) à \(6\ms\).",
              r"<strong>Montée.</strong> Sur \((Ox)\) vers le haut : \(-mg\sin\alpha-f=ma_1\), donc <u>\(a_1=-\left(g\sin\alpha+\dfrac fm\right)\)</u> \(=-5-1=-6\mss\).",
              r"<strong>Distance</strong> : \(0-v_0^2=2a_1d\), donc <u>\(d=-\dfrac{v_0^2}{2a_1}\)</u> \(=\dfrac{36}{12}\), <u>\(d=3\ \mathrm m\)</u>. <strong>Durée</strong> : \(0=a_1t+v_0\), donc <u>\(t=-\dfrac{v_0}{a_1}\)</u>, <u>\(t=1\ \mathrm s\)</u>.",
              r"<strong>Redescend-il ?</strong> \(mg\sin\alpha=10\ \mathrm N\) et \(f=2\ \mathrm N\) : oui.",
              r"<strong>Descente.</strong> \(\vec f\) est maintenant vers le haut : \(mg\sin\alpha-f=ma_2\), donc <u>\(a_2=g\sin\alpha-\dfrac fm\)</u> \(=5-1=4\mss\).",
              r"<u>\(v=\sqrt{2a_2d}\)</u> \(=\sqrt{2\times4\times3}\), <u>\(v\approx4{,}9\ms\)</u>. C'est moins que \(6\ms\).",
              r"<strong>Contrôle par le TEC</strong> sur l'aller-retour : le poids a un travail total nul (il revient à la même hauteur). "
              r"\(\frac12mv^2-\frac12mv_0^2=-f\times2d\), soit \(\frac12\times2\times v^2=36-12=24\)."))
    + variante("La rampe devient plate : freiner", figure("rect-freinage", alt="Une voiture lancée à la vitesse v0, avec une force de freinage f vers l'arrière, s'arrête "
                   "après la distance d."),
               r"Le poids est perpendiculaire au mouvement : son travail est nul, et sa projection sur \((Ox)\) aussi. Il ne reste que \(\vec f\).",
               r"<br>TCI : \(\vec P+\vec R_N+\vec f=m\vec a\).<br>Sur \((Ox)\) : \(0+0-f=ma\).<br>Sur \((Oy)\) : \(-mg+R_N+0=0\).<br>Donc \(a=-\dfrac fm\).<br>"
               r"Avec \(a=\dfrac{\Delta(v^2)}{2d}\) et \(\Delta(v^2)=0-v_0^2\) : \(d=\dfrac{mv_0^2}{2f}\).",
               r"La distance dépend de \(v_0^2\) : deux fois plus vite, c'est <strong>quatre fois</strong> plus de distance.",
               p(r"Une voiture de \(1000\ \mathrm{kg}\) roule à \(20\ms\) et freine avec \(f=5000\ \mathrm N\).",
              r"<strong>Façon 1, le TEC</strong>, de \(v_0\) jusqu'à l'arrêt : \(0-\frac12mv_0^2=W(\vec P)+W(\vec R_N)+W(\vec f)\). "
              r"\(\vec P\) et \(\vec R_N\) sont perpendiculaires au déplacement : travaux nuls. \(W(\vec f)=-f\,d\).",
              r"Donc <u>\(d=\dfrac{mv_0^2}{2f}\)</u> \(=\dfrac{1000\times400}{2\times5000}\), <u>\(d=40\ \mathrm m\)</u>.",
              r"<strong>Façon 2, le TCI.</strong> Sur \((Ox)\) : \(-f=ma\), donc \(a=-\dfrac fm=-5\mss\). "
              r"\(0-v_0^2=2a\,d\), donc \(d=-\dfrac{v_0^2}{2a}=\dfrac{400}{10}=40\ \mathrm m\).",
              r"<strong>La durée</strong> : \(0=at+v_0\), donc <u>\(t=-\dfrac{v_0}{a}\)</u> \(=\dfrac{20}{5}\), <u>\(t=4\ \mathrm s\)</u>."))
    + variante("On tire la caisse avec une corde", figure("rect-traction", alt="Une caisse tirée vers la droite par une force F inclinée d'un angle alpha vers le haut, avec "
                 "le poids, la réaction normale et le frottement vers la gauche.",
                 legende=r"La corde tire en avant, et un peu vers le haut. Dans la vidéo, cet angle s'appelle \(\theta\)."),
               r"Une force de plus, \(\vec F\), inclinée. On la coupe en deux, comme le poids sur la rampe : \(F\cos\alpha\) vers l'avant, \(F\sin\alpha\) vers le haut.",
               r"<br>TCI : \(\vec P+\vec R_N+\vec f+\vec F=m\vec a\).<br>Sur \((Ox)\) : \(0+0-f+F\cos\alpha=ma\).<br>Sur \((Oy)\) : \(-mg+R_N+0+F\sin\alpha=0\).<br>"
               r"Donc \(a=\dfrac{F\cos\alpha-f}{m}\) et \(R_N=mg-F\sin\alpha\).",
               r"Écrire \(R_N=mg\). La corde soulève un peu la caisse : le sol a moins à porter.",
               p(r"\(m=10\ \mathrm{kg}\), \(F=50\ \mathrm N\), \(\cos\alpha=0{,}8\), \(\sin\alpha=0{,}6\), \(f=20\ \mathrm N\), "
            r"\(g=10\mss\). La caisse part du repos. Vitesse après \(3\ \mathrm s\) ?",
            r"Système : la caisse. Référentiel terrestre supposé galiléen. TCI : \(\vec P+\vec R_N+\vec F+\vec f=m\vec a\).",
            r"Sur \((Ox)\) : \(0+0+F\cos\alpha-f=ma\), donc <u>\(a=\dfrac{F\cos\alpha-f}{m}\)</u> \(=\dfrac{40-20}{10}\), <u>\(a=2\mss\)</u>.",
            r"Sur \((Oy)\) : \(-mg+R_N+F\sin\alpha+0=0\), donc <u>\(R_N=mg-F\sin\alpha\)</u> \(=100-30\), <u>\(R_N=70\ \mathrm N\)</u>.",
            r"\(v=at+0=2\times3\), <u>\(v=6\ms\)</u>."))
    + variante("Plus de rampe du tout : la chute libre", figure("rect-chute", alt="À gauche, une bille lâchée d'une hauteur H, axe vers le bas. À droite, une bille lancée vers le haut "
                   "depuis une hauteur h, axe vers le haut."),
               r"Il ne reste qu'une force, le poids. C'est cela, une chute <strong>libre</strong>.",
               r"<br>TCI : \(\vec P=m\vec a\).<br>Axe vers le bas : \(mg=ma\), donc \(a=g\).<br>Axe vers le haut : \(-mg=ma\), donc \(a=-g\).<br>"
               r"La masse se simplifie : tous les objets tombent de la même façon.",
               r"Découper un lancer vers le haut en deux mouvements. Avec un axe vers le haut, \(a=-g\) tout le temps, à la montée comme à la descente : une seule équation suffit.",
               p(r"<strong>Lâcher</strong> de \(H=20\ \mathrm m\). Axe vers le bas : \(z=\frac12gt^2\). Au sol, \(z=H\) : <u>\(t=\sqrt{\dfrac{2H}{g}}\)</u> et <u>\(v=\sqrt{2gH}\)</u>. Application numérique : "
              r"<u>\(t=2\ \mathrm s\)</u> et <u>\(v=20\ms\)</u>.",
              r"<strong>Lancer</strong> vers le haut à \(15\ms\), d'une hauteur \(h=20\ \mathrm m\). Axe vers le haut, origine au sol : "
              r"\(z=-\frac12gt^2+v_0t+h\) et \(v=-gt+v_0\).",
              r"<strong>Hauteur maximale</strong> : au sommet, \(v=0\), donc \(t=\dfrac{v_0}{g}=1{,}5\ \mathrm s\) et <u>\(z_{\max}=h+\dfrac{v_0^2}{2g}\)</u>. "
              r"\(z_{\max}=20+\dfrac{225}{20}\), <u>\(z_{\max}=31{,}25\ \mathrm m\)</u>.",
              r"<strong>Arrivée au sol</strong> : \(z=0\), soit \(-5t^2+15t+20=0\), ou \(t^2-3t-4=0\). Solutions : \(-1\) et \(4\). Une date après le lancer est "
              r"positive : <u>\(t=4\ \mathrm s\)</u>. \(v=-gt+v_0=-40+15\), <u>\(v=-25\ms\)</u> : elle descend à \(25\ms\).")),

    # 3. Exercice guidé
    p(r"Un skieur descend une piste, puis s'arrête sur le plat. <strong>Écris d'abord l'outil</strong> à côté de chaque question.")
    + guide(p(r"Un skieur de masse \(m=80\ \mathrm{kg}\) (avec son équipement) part sans vitesse de \(A\). La piste \(AB=24\ \mathrm m\) est "
              r"inclinée de \(\alpha=30^\circ\), puis la piste est horizontale. Sur tout le trajet, le frottement vaut "
              r"\(f=160\ \mathrm N\). On prend \(g=10\mss\).")
            + figure("rect-guide", alt="Le skieur sur la pente AB, puis la partie horizontale où il s'arrête en C."),
            [(r"Calcule l'accélération sur \(AB\).", p(r"\((Ox)\) le long de la pente, vers le bas. Le poids se projette avec un sinus."),
              p(r"Système : le skieur. Référentiel terrestre supposé galiléen. TCI : \(\vec P+\vec R_N+\vec f=m\vec a_1\).",
                r"Sur \((Ox)\) : \(mg\sin\alpha-f=ma_1\), donc <u>\(a_1=g\sin\alpha-\dfrac fm\)</u> \(=5-\dfrac{160}{80}\), <u>\(a_1=3\mss\)</u>.")),
             (r"Calcule la vitesse \(v_B\) et la durée de la descente.", p(r"La relation sans le temps, puis \(v=at\)."),
              p(r"<u>\(v_B=\sqrt{2a_1\,AB}\)</u> \(=\sqrt{144}\), <u>\(v_B=12\ms\)</u>.",
                r"<u>\(t_1=\dfrac{v_B}{a_1}\)</u> \(=\dfrac{12}{3}\), <u>\(t_1=4\ \mathrm s\)</u>.",
                r"Avec le TEC : \(\frac12mv_B^2=(mg\sin\alpha-f)\,AB\)</p><p>\(=240\times24=5760\ \mathrm J\), donc \(v_B^2=144\).")),
             (r"Sur quelle distance \(BC\) s'arrête-t-il ?", p(r"TEC entre \(B\) et \(C\). Sur le plat, quelles forces travaillent ?"),
              p(r"\(0-\frac12mv_B^2=0+0-f\,BC\), donc <u>\(BC=\dfrac{mv_B^2}{2f}\)</u> \(=\dfrac{5760}{160}\), <u>\(BC=36\ \mathrm m\)</u>."))])
    + volet("Pour aller plus loin (facultatif) : trois questions de plus sur le skieur",
            "".join(p("<strong>" + q + "</strong>") + '<details class="indice"><summary>Un indice</summary><div class="prof">' + i + "</div></details>"
                    + volet("Voir la réponse", copie(r, "Réponse")) for q, i, r in [
                (r"Calcule la réaction normale sur la pente.", p(r"Projette sur \((Oy)\), perpendiculaire à la pente. Que vaut \(a_y\) ?"),
              p(r"\(R_N-mg\cos\alpha=0\), donc \(R_N=mg\cos\alpha=800\times0{,}866\), <u>\(R_N\approx693\ \mathrm N\)</u>.")),
                (r"Combien de temps dure ce freinage ?", p(r"Il faut la nouvelle accélération."),
              p(r"Sur l'horizontale : \(-f=ma_2\), donc \(a_2=-\dfrac fm=-2\mss\). \(0=a_2t_2+v_B\), donc \(t_2=-\dfrac{v_B}{a_2}\), <u>\(t_2=6\ \mathrm s\)</u>.")),
                (r"Avec le même frottement, quelle pente \(\alpha'\) lui ferait garder une vitesse constante ?",
              p(r"Vitesse constante en ligne droite : les forces se compensent, donc \(a=0\)."),
              p(r"\(mg\sin\alpha'-f=0\), donc \(\sin\alpha'=\dfrac{f}{mg}=\dfrac{160}{800}=0{,}2\), <u>\(\alpha'\approx11{,}5^\circ\)</u>."))])),

    # 4. Seul : un moyen, un type bac ; le reste est facultatif
    exercice(1, "★★",
             p(r"<strong>Mesurer un frottement.</strong> Un solide de \(0{,}5\ \mathrm{kg}\) part sans vitesse et glisse sur un plan incliné de "
                 r"\(30^\circ\). On mesure qu'il parcourt \(AB=1{,}2\ \mathrm m\) en \(1\ \mathrm s\). On prend \(g=10\mss\).",
                 r"a) Calcule son accélération. Est-ce la valeur attendue sans frottement ?", r"b) Déduis-en le frottement \(f\).",
                 r"c) Calcule \(v_B\), puis vérifie ta valeur de \(f\) avec le TEC."),
             p(r"a) \(x=\frac12at^2\). b) TCI le long de la pente, mais cette fois l'inconnue est \(f\)."),
             p(r"a) \(AB=\frac12at^2\), donc <u>\(a=\dfrac{2\,AB}{t^2}\)</u>, <u>\(a=2{,}4\mss\)</u>. Sans frottement, on aurait \(g\sin30^\circ=5\mss\) : il y a donc un "
                 r"frottement.",
                 r"b) \(mg\sin\alpha-f=ma\), donc <u>\(f=m\,(g\sin\alpha-a)\)</u> \(=0{,}5\,(5-2{,}4)\), <u>\(f=1{,}3\ \mathrm N\)</u>.",
                 r"c) \(v_B=at\), <u>\(v_B=2{,}4\ms\)</u>. \(\frac12mv_B^2=1{,}44\ \mathrm J\). Travaux : "
                 r"\(mg\,AB\sin\alpha-f\,AB=3-1{,}56=1{,}44\ \mathrm J\). C'est cohérent."))
    + exercice(2, "★★★ type bac",
               p(r"<strong>Aller-retour sur un plan incliné.</strong> Un solide de masse \(m=1\ \mathrm{kg}\) est lancé du point \(O\) vers le "
                 r"haut d'un plan incliné, à \(v_0=8\ms\). L'angle \(\alpha\) vérifie \(\sin\alpha=0{,}6\) et \(\cos\alpha=0{,}8\). Le "
                 r"frottement équivaut à une force constante \(f=2\ \mathrm N\). On prend \(g=10\mss\).",
                 r"1. Fais le bilan des forces et le schéma pendant la montée.",
                 r"2. Énonce le théorème du centre d'inertie. Calcule l'accélération et la réaction normale.",
                 r"3. Écris \(v(t)\) et \(x(t)\). À quelle date et à quelle distance de \(O\) s'arrête-t-il ?",
                 r"4. Montre qu'il redescend, puis calcule sa nouvelle accélération.",
                 r"5. Calcule sa vitesse quand il repasse en \(O\), et la durée totale de l'aller-retour."),
               p(r"Montée et descente sont deux exercices différents. Refais le schéma pour la descente : \(\vec f\) a changé de sens."),
               p(r"1. Forces : \(\vec P\) vertical, \(\vec R_N\) perpendiculaire au plan, \(\vec f\) vers le bas du plan (opposée à la vitesse).",
                 r"2. Dans un référentiel galiléen, la somme des forces extérieures est égale à la masse multipliée par l'accélération du "
                 r"centre d'inertie. Axe \((Ox)\) vers le haut du plan : \(-mg\sin\alpha-f=ma_1\), donc <u>\(a_1=-\left(g\sin\alpha+\dfrac fm\right)\)</u>, <u>\(a_1=-8\mss\)</u>. Sur \((Oy)\) : "
                 r"\(R_N=mg\cos\alpha\), <u>\(R_N=8\ \mathrm N\)</u>.",
                 r"3. \(v=a_1t+v_0=-8t+8\) et \(x=\frac12a_1t^2+v_0t=-4t^2+8t\). \(v=0\) pour \(t_1=-\dfrac{v_0}{a_1}\), <u>\(t_1=1\ \mathrm s\)</u>, et \(d=-\dfrac{v_0^2}{2a_1}\), <u>\(d=4\ \mathrm m\)</u>.",
                 r"4. \(mg\sin\alpha=6\ \mathrm N\gt f=2\ \mathrm N\) : il redescend. Axe vers le bas, \(\vec f\) vers le haut : "
                 r"\(mg\sin\alpha-f=ma_2\), donc <u>\(a_2=g\sin\alpha-\dfrac fm\)</u>, <u>\(a_2=4\mss\)</u>.",
                 r"5. \(v=\sqrt{2a_2d}=\sqrt{32}\), <u>\(v\approx5{,}7\ms\)</u>. \(t_2=\dfrac{v}{a_2}=\dfrac{5{,}66}{4}\approx1{,}4\ \mathrm s\). Durée totale : "
                 r"<u>environ \(2{,}4\ \mathrm s\)</u>."),
               p(r"La question 4 demande une justification avant le calcul : compare \(mg\sin\alpha\) et \(f\)."))
    + en_plus("le sac de riz (★)",
              p(r"<strong>Le sac de riz.</strong> Un sac de \(50\ \mathrm{kg}\) est tiré sur un sol horizontal, à vitesse constante, par une "
               r"corde qui fait \(60^\circ\) avec le sol. La corde tire avec \(F=100\ \mathrm N\). On prend \(g=10\mss\).",
               r"a) Calcule le frottement \(f\).", r"b) Calcule la réaction normale \(R_N\).",
               r"c) Quel serait le mouvement si on tirait plus fort ?"),
              p(r"« Vitesse constante » en ligne droite : que vaut \(a\) ? Puis projette sur les deux axes."),
              p(r"Principe de l'inertie : \(\vec P+\vec R_N+\vec F+\vec f=\vec 0\).",
               r"a) Sur \((Ox)\) : \(F\cos60^\circ-f=0\), donc \(f=F\cos60^\circ\), <u>\(f=50\ \mathrm N\)</u>.",
               r"b) Sur \((Oy)\) : \(R_N+F\sin60^\circ-mg=0\), donc \(R_N=mg-F\sin60^\circ=500-86{,}6\), <u>\(R_N\approx413\ \mathrm N\)</u>.",
               r"c) \(F\cos60^\circ\) dépasserait \(f\) : \(a\gt0\), le mouvement serait accéléré."))
    + en_plus("les deux mangues (★★)",
              p(r"<strong>Les deux mangues.</strong> Du haut d'un immeuble de \(45\ \mathrm m\), on lâche une mangue \(M_1\) sans vitesse. "
                 r"\(1\ \mathrm s\) plus tard, on lance une mangue \(M_2\) verticalement vers le bas. Elles touchent le sol en même temps. On "
                 r"néglige l'air et on prend \(g=10\mss\).",
                 r"a) Combien de temps dure la chute de \(M_1\) ?", r"b) Avec quelle vitesse \(v_0\) a-t-on lancé \(M_2\) ?",
                 r"c) Calcule les deux vitesses d'arrivée au sol."),
              p(r"Axe vers le bas, origine en haut. \(M_2\) a une seconde de moins pour faire la même distance."),
              p(r"Une seule force, le poids : \(\vec a=\vec g\).",
                 r"a) \(H=\frac12gt^2\), donc \(t=\sqrt{\dfrac{2H}{g}}\), <u>\(t=3\ \mathrm s\)</u>.",
                 r"b) \(M_2\) tombe pendant \(2\ \mathrm s\) : \(H=\frac12gt'^2+v_0t'\), donc \(v_0=\dfrac{H-\frac12gt'^2}{t'}=\dfrac{45-20}{2}\), <u>\(v_0=12{,}5\ms\)</u>.",
                 r"c) \(v_1=gt=10\times3\), <u>\(v_1=30\ms\)</u>. \(v_2=gt'+v_0=20+12{,}5\), <u>\(v_2=32{,}5\ms\)</u>.")),

    qcm("sortie", [
        (r"Une caisse est tirée par une corde inclinée vers le haut, sur un sol horizontal. La réaction normale est :",
         [r"plus petite que \(mg\)", r"égale à \(mg\)", r"plus grande que \(mg\)"], 0, r"\(R_N=mg-F\sin\alpha\) : la corde aide à porter."),
        (r"Une voiture freine de \(20\ms\) sur \(40\ \mathrm m\). À \(40\ms\), avec la même force, il lui faudrait :",
         [r"\(80\ \mathrm m\)", r"\(40\ \mathrm m\)", r"\(160\ \mathrm m\)"], 2, r"\(d\) est proportionnelle à \(v_0^2\)."),
        (r"Sur un plan incliné sans frottement, on double la masse du solide. Son accélération :",
         [r"double", r"ne change pas", r"est divisée par 2"], 1, r"\(a=g\sin\alpha\) : pas de masse."),
        (r"Un solide monte un plan incliné avec frottement. Le frottement est dirigé :",
         [r"vers le haut de la pente", r"vers le bas de la pente", r"perpendiculairement à la pente"], 1, r"Il est opposé à la vitesse."),
        (r"Au sommet d'un lancer vertical, l'accélération de la balle est :",
         [r"nulle", r"\(\vec g\), vers le bas", r"dirigée vers le haut"], 1,
         r"La vitesse est nulle, pas l'accélération : le poids agit toujours."),
    ]),
    a_retenir([
        r"\((Ox)\) dans le sens du mouvement : on trouve \(a\). \((Oy)\) perpendiculaire : on trouve \(R_N\).",
        r"Pente : \(mg\sin\alpha\) le long du plan, \(mg\cos\alpha\) perpendiculairement.",
        r"\(\vec f\) est opposé à la vitesse. Quand le sens change, je refais le schéma.",
        r"Durée : TCI. Vitesse ou distance : TEC. Vitesse constante : forces compensées.",
        r"Chute libre : une seule force, le poids, donc \(\vec a=\vec g\).",
    ]),
)
