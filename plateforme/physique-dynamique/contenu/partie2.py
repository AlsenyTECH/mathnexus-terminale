"""Partie 2 · Chocs et recul, puis mouvements rectilignes.

Calculs contrôlés par outils/verif_dynamique_chocs.py. Sources d'inspiration : cours de Wahab Diop (chocs, recul), sa série TS 2024/2025
sur la dynamique, fascicule du lycée de Bambey Sérère, étapes d1 et d2 de physique-p2-dynamique ; énoncés réécrits.
"""
from moteur.blocs import a_retenir, etape, examen, exercice, qcm, retenir, video

from _fiches import copie, fiche, guide, objectif, p, tableau, volet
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
    r"""<h4>L'objectif : où va-t-on, pourquoi, comment ?</h4>
<p><strong>Où va-t-on ?</strong> On veut trouver la vitesse des objets <strong>juste après</strong> un choc ou un tir.</p>
<p><strong>Pourquoi ?</strong> Dans un problème de bac, le choc peut arriver au milieu : un objet descend une pente, en heurte un
autre, et c'est cet autre qui continue. Sans la vitesse après le choc, on ne peut pas continuer.</p>
<p><strong>Comment ?</strong> Avec un seul outil, la <strong>quantité de mouvement</strong>. S'il manque une équation, on ajoute
l'énergie cinétique, mais seulement si le choc est élastique.</p>
"""
    + video("dyn-chocs.mp4", "Chocs et recul : la quantité de mouvement", "6 min 17")
    + r"""
<h4>Que me demande-t-on, et quel outil je prends ?</h4>
<p>On demande une vitesse. On pense donc au TEC. Mais pour l'écrire, il faut le travail des forces pendant le choc. Or ces
forces sont très grandes, elles durent un instant, et <strong>on ne les connaît pas</strong>. Le TEC est bloqué.</p>
<p>La quantité de mouvement, elle, ne demande pas de connaître ces forces. Si on prend <strong>les deux objets
ensemble</strong> comme système, ce sont des forces intérieures : ce que l'un perd, l'autre le gagne.</p>
"""
    + retenir(corps=r"<p>Le système est <strong>isolé</strong> s'il ne subit aucune force extérieure, <strong>pseudo-isolé</strong> "
              r"si elles se compensent. Alors sa quantité de mouvement totale se conserve :</p>"
              r"\[m_1\vec v_1+m_2\vec v_2=m_1\vec v_1\,'+m_2\vec v_2\,'\]"
              r"<p>Sans prime : juste avant. Avec prime : juste après.</p>",
              label="L'outil de l'étape")
    + r"""
<p><strong>Pourquoi a-t-on le droit de l'écrire ?</strong> Sur un sol horizontal lisse, le poids et la réaction se compensent :
le système est pseudo-isolé. S'il y a un frottement, il est très petit devant les forces du choc, et le choc dure trop peu pour
qu'il compte. On écrit alors : « système pseudo-isolé pendant le choc ».</p>

<h4>Quel type de choc ?</h4>
<p>C'est la première chose à chercher dans l'énoncé, car elle décide du nombre d'équations.</p>
<div class="table-wrap"><table>
<thead><tr><th></th><th>Choc mou</th><th>Choc élastique</th></tr></thead>
<tbody>
<tr><td>Les mots de l'énoncé</td><td>« restent accrochés », « s'enfonce », « collés »</td><td>« parfaitement élastique »</td></tr>
<tr><td>Ce que je cherche</td><td>une seule vitesse \(v'\)</td><td>deux vitesses \(v_1'\) et \(v_2'\)</td></tr>
<tr><td>Mes équations</td><td>quantité de mouvement</td><td>quantité de mouvement <strong>et</strong> énergie cinétique</td></tr>
</tbody></table></div>
<p>Une inconnue, une équation. Deux inconnues, deux équations. Si l'énoncé ne dit pas que le choc est élastique,
<strong>n'écris pas</strong> que l'énergie cinétique se conserve.</p>

<h4>La méthode, toujours la même</h4>
<ol>
<li><strong>Système</strong> : les deux objets ensemble, pseudo-isolé pendant le choc.</li>
<li><strong>Axe</strong> : je choisis un sens positif et je le dessine.</li>
<li><strong>Avant</strong>, puis <strong>après</strong> : j'écris la quantité de mouvement totale.</li>
<li><strong>Loi</strong> : elles sont égales. Je <strong>projette sur l'axe</strong>, avec les signes.</li>
<li>Choc élastique : j'ajoute la conservation de l'énergie cinétique.</li>
</ol>
<p>Une vitesse négative à la fin n'est pas une erreur : l'objet part <strong>dans l'autre sens</strong>.</p>
"""
    + examen(r"<p>Écris toujours la relation avec les vecteurs, puis dis sur quel axe tu projettes. Passer directement aux "
             r"nombres fait oublier un signe.</p>", label="Au bac"),

    # 2. Les fiches
    fiche(1, "Le choc mou",
          figure("chocs-mou",
                 alt="Avant : le wagon de 20 tonnes arrive à 3 mètres par seconde sur le wagon de 10 tonnes immobile. "
                     "Après : ils roulent attelés à la vitesse v prime.",
                 legende="Deux wagons qui s'attellent sur une voie horizontale."),
          r"La vitesse commune \(v'\) des deux objets accrochés.",
          r"La quantité de mouvement, seule. Après le choc, il n'y a plus qu'un objet de masse \(m_1+m_2\).",
          r"\[v'=\frac{m_1v_1+m_2v_2}{m_1+m_2}\]<p>\(v_1\) et \(v_2\) sont comptées avec leur signe sur l'axe.</p>",
          r"Écrire que l'énergie cinétique se conserve : elle diminue toujours dans un choc mou. Ou oublier le signe "
          r"moins quand les deux objets arrivent face à face.",
          r"""<p>Système {deux wagons}, pseudo-isolé : poids et réactions des rails se compensent.</p>
<p>\(m_1\vec v_1+m_2\vec v_2=(m_1+m_2)\,\vec v\,'\), avec \(\vec v_2=\vec 0\) car le wagon 2 est immobile.</p>
<p>Sur \((Ox)\) : \(m_1v_1=(m_1+m_2)\,v'\), donc \(v'=\dfrac{20\times3}{30}\), <u>\(v'=2\ms\)</u>. (Les masses peuvent rester en
tonnes : l'unité se simplifie dans la fraction.)</p>
<p><strong>Énergie</strong>, avec les masses en kg cette fois. Avant : \(\frac12\times20\,000\times3^2=90\,000\ \mathrm J\). Après :
\(\frac12\times30\,000\times2^2=60\,000\ \mathrm J\). <u>\(30\,000\ \mathrm J\) sont perdus</u> en chaleur et en déformation.</p>
<p><strong>Et s'ils arrivaient face à face</strong>, à \(3\ms\) chacun ? Alors \(v_2=-3\ms\), et
\(v'=\dfrac{20\times3-10\times3}{30}=1\ms\) : l'ensemble part dans le sens du plus lourd.</p>""")
    + fiche(2, "Le choc élastique",
            figure("chocs-elastique",
                   alt="Avant : la boule 1 arrive à 4 mètres par seconde sur la boule 2 immobile. Après : les deux boules "
                       "roulent séparément, vers la droite.",
                   legende=r"\(m_1=0{,}3\ \mathrm{kg}\) et \(m_2=0{,}1\ \mathrm{kg}\). La boule 2 est immobile au départ."),
            r"Les deux vitesses \(v_1'\) et \(v_2'\).",
            r"La quantité de mouvement <strong>et</strong> l'énergie cinétique.",
            r"<p>Si l'objet 2 est immobile avant le choc :</p>"
            r"\[v_1'=\frac{m_1-m_2}{m_1+m_2}\,v_1\qquad v_2'=\frac{2m_1}{m_1+m_2}\,v_1\]"
            r"<p>\(m_1\gt m_2\) : l'objet 1 continue. \(m_1=m_2\) : il s'arrête et l'objet 2 part avec la vitesse \(v_1\). "
            r"\(m_1\lt m_2\) : il rebondit.</p>",
            r"Utiliser ces deux formules quand l'objet 2 roule déjà. Elles ne marchent que s'il est immobile. Dans l'autre cas, on "
            r"repart des deux conservations (volet ci-dessous).",
            r"""<p>Système {deux boules}, pseudo-isolé. Choc élastique, donc les deux grandeurs se conservent.</p>
<p>Sur \((Ox)\) : \(m_1v_1=m_1v_1'+m_2v_2'\), soit \(1{,}2=0{,}3\,v_1'+0{,}1\,v_2'\). \((1)\)</p>
<p>Énergie cinétique : \(\frac12m_1v_1^2=\frac12m_1v_1'^2+\frac12m_2v_2'^2\). \((2)\)</p>
<p>\((1)\) et \((2)\) donnent \(v_1+v_1'=v_2'\) (démonstration dans le volet), soit \(v_2'=4+v_1'\).</p>
<p>On remplace dans \((1)\) : \(1{,}2=0{,}3\,v_1'+0{,}4+0{,}1\,v_1'\), donc \(0{,}4\,v_1'=0{,}8\),
<u>\(v_1'=2\ms\)</u> et <u>\(v_2'=6\ms\)</u>.</p>
<p><strong>Vérification.</strong> Quantité de mouvement : \(0{,}6+0{,}6=1{,}2\kgms\). Énergie : avant \(2{,}4\ \mathrm J\), après
\(0{,}6+1{,}8=2{,}4\ \mathrm J\). Tout est conservé.</p>""",
            volet("Démonstration des deux formules (à savoir refaire)",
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
    + fiche(3, "Le recul d'une arme",
            figure("chocs-recul",
                   alt="Avant : le fusil et la balle sont immobiles. Après : la balle part vers la droite, le fusil recule "
                       "vers la gauche. Les deux quantités de mouvement ont la même valeur.",
                   legende="Même élan des deux côtés, en sens contraires. Le fusil est lourd, donc il recule lentement."),
            r"La vitesse de recul \(v_1'\) de l'arme.",
            r"La quantité de mouvement. C'est l'inverse d'un choc mou : un seul objet se sépare en deux.",
            r"<p>Avant le tir, tout est immobile : le total est nul. Il reste nul juste après.</p>"
            r"\[\vec 0=m_1\vec v_1\,'+m_2\vec v_2\,'\qquad\text{donc}\qquad\vec v_1\,'=-\frac{m_2}{m_1}\,\vec v_2\,'\]",
            r"Laisser la masse de la balle en grammes et celle du fusil en kilogrammes.",
            r"""<p>Un fusil de \(4\ \mathrm{kg}\), immobile et libre de reculer, tire horizontalement une balle de \(10\ \mathrm g\) à
\(800\ms\).</p>
<p>Système {fusil + balle}, pseudo-isolé pendant le tir. La poussée des gaz est une force intérieure.</p>
<p>Avant : \(\vec p=\vec 0\). Après : \(m_1\vec v_1\,'+m_2\vec v_2\,'\).</p>
<p>Sur \((Ox)\), dans le sens de la balle : \(0=4\,v_1'+0{,}01\times800\), donc \(v_1'=-\dfrac84=-2\ms\).
<u>Le fusil recule à \(2\ms\).</u></p>""",
            volet("Qui reçoit le plus d'énergie ?",
                  r"<p>La balle : \(\frac12\times0{,}01\times800^2=3200\ \mathrm J\). Le fusil : "
                  r"\(\frac12\times4\times2^2=8\ \mathrm J\).</p>"
                  r"<p>Les élans sont égaux, les énergies non. Avant le tir, l'énergie cinétique était nulle : elle vient de la "
                  r"poudre. Elle n'est donc pas conservée ici.</p>"))
    + fiche(4, "Avant, pendant, après : le problème complet",
            figure("chocs-pendule",
                   alt="Une balle arrive sur un bloc suspendu à un fil, s'y enfonce, puis l'ensemble monte d'une hauteur h.",
                   legende="On coupe l'histoire en morceaux. Chaque morceau a son outil."),
            r"Une hauteur, une distance ou une vitesse, loin du choc.",
            r"<strong>Pendant</strong> le choc : la quantité de mouvement. <strong>Avant</strong> et <strong>après</strong> : le "
            r"TEC (ou l'énergie mécanique sans frottement).",
            r"<p>La vitesse à la fin d'un morceau est la vitesse au début du suivant.</p>",
            r"Écrire le TEC d'un seul coup, du début à la fin, en passant par-dessus le choc. L'énergie perdue pendant le choc serait "
            r"oubliée.",
            r"""<p>Une balle (\(m=20\ \mathrm g\), \(v=200\ms\)) s'enfonce dans un bloc suspendu (\(M=1{,}98\ \mathrm{kg}\)). De quelle
hauteur \(h\) l'ensemble monte-t-il ? On prend \(g=10\mss\).</p>
<p><strong>Pendant le choc.</strong> La balle reste dans le bloc : choc mou. Juste à cet instant, le fil est vertical : la tension et
les poids sont verticaux, donc la quantité de mouvement se conserve <strong>sur l'axe horizontal</strong>.
\(mv=(M+m)\,V\), donc \(V=\dfrac{0{,}02\times200}{2}\), <u>\(V=2\ms\)</u>.</p>
<p><strong>Après le choc.</strong> TEC pour l'ensemble, jusqu'au point le plus haut, où la vitesse est nulle :</p>
<p>\(0-\frac12(M+m)V^2=W(\vec P)+W(\vec T)\).</p>
<p>\(W(\vec T)=0\), car le fil est toujours perpendiculaire à la trajectoire. \(W(\vec P)=-(M+m)gh\), car l'ensemble monte.</p>
<p>Donc \(h=\dfrac{V^2}{2g}=\dfrac{4}{20}\), <u>\(h=0{,}2\ \mathrm m\)</u>.</p>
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
    + guide(
        r"<p>Une boule \(B_1\) (\(m_1=100\ \mathrm g\)) est attachée à un fil de longueur \(L=1{,}6\ \mathrm m\). On l'écarte de "
        r"\(60^\circ\) et on la lâche sans vitesse. Quand le fil est vertical, elle heurte une boule \(B_2\) "
        r"(\(m_2=300\ \mathrm g\)) immobile sur le sol. Le choc est parfaitement élastique. On prend \(g=10\mss\).</p>"
        + figure("chocs-guide",
                 alt="Le pendule B1 est écarté de 60 degrés. En bas, B2 est posée sur un sol horizontal rugueux."),
        [
            (r"Calcule la vitesse \(v_1\) de \(B_1\) juste avant le choc.",
             r"<p>Cherche d'abord la hauteur \(h\) de la descente. Le fil vertical mesure \(L\) ; quand il est incliné, sa hauteur "
             r"n'est plus que \(L\cos60^\circ\).</p>",
             r"<p>\(h=L-L\cos60^\circ=1{,}6-0{,}8=0{,}8\ \mathrm m\).</p>"
             r"<p>TEC : \(\frac12m_1v_1^2-0=W(\vec P)+W(\vec T)\). \(W(\vec T)=0\) (tension perpendiculaire à la trajectoire) et "
             r"\(W(\vec P)=m_1gh\) (elle descend).</p>"
             r"<p>\(v_1=\sqrt{2gh}=\sqrt{16}\), <u>\(v_1=4\ms\)</u>.</p>"),
            (r"Écris les deux équations du choc, projetées sur un axe horizontal dans le sens de \(\vec v_1\).",
             r"<p>« Parfaitement élastique » : deux grandeurs se conservent. \(B_2\) est immobile avant.</p>",
             r"<p>Système {\(B_1\) ; \(B_2\)}, pseudo-isolé sur l'axe horizontal pendant le choc.</p>"
             r"<p>\(m_1v_1=m_1v_1'+m_2v_2'\), soit \(0{,}4=0{,}1\,v_1'+0{,}3\,v_2'\).</p>"
             r"<p>\(\frac12m_1v_1^2=\frac12m_1v_1'^2+\frac12m_2v_2'^2\).</p>"),
            (r"Calcule \(v_1'\) et \(v_2'\). Que fait \(B_1\) ?",
             r"<p>Les deux équations donnent \(v_1+v_1'=v_2'\). Remplace \(v_2'\) dans la première.</p>",
             r"<p>\(0{,}4=0{,}1\,v_1'+0{,}3\,(4+v_1')\), donc \(0{,}4\,v_1'=-0{,}8\) : <u>\(v_1'=-2\ms\)</u> et "
             r"<u>\(v_2'=2\ms\)</u>.</p>"
             r"<p>Le signe moins dit que \(B_1\) <strong>repart en arrière</strong>. C'est normal : elle est plus légère que "
             r"\(B_2\).</p>"),
            (r"De quelle hauteur \(h'\) la boule \(B_1\) remonte-t-elle ? Quel angle \(\beta\) fait alors le fil avec la "
             r"verticale ?",
             r"<p>TEC après le choc, jusqu'à l'arrêt. Puis reprends la relation entre hauteur et angle de la question 1.</p>",
             r"<p>\(0-\frac12m_1v_1'^2=-m_1gh'\), donc \(h'=\dfrac{4}{20}\), <u>\(h'=0{,}2\ \mathrm m\)</u>.</p>"
             r"<p>\(h'=L(1-\cos\beta)\), donc \(\cos\beta=1-\dfrac{0{,}2}{1{,}6}=0{,}875\), <u>\(\beta\approx29^\circ\)</u>.</p>"),
            (r"\(B_2\) glisse ensuite sur le sol, avec un frottement constant \(f=0{,}3\ \mathrm N\). Sur quelle distance \(d\) "
             r"s'arrête-t-elle ?",
             r"<p>TEC pour \(B_2\) seule. Quelle est sa vitesse au départ de ce morceau ?</p>",
             r"<p>\(0-\frac12m_2v_2'^2=W(\vec P)+W(\vec R_N)+W(\vec f)=0+0-f\,d\).</p>"
             r"<p>\(\frac12\times0{,}3\times4=0{,}6\ \mathrm J\), donc \(d=\dfrac{0{,}6}{0{,}3}\), "
             r"<u>\(d=2\ \mathrm m\)</u>.</p>"),
            (r"On recommence avec de la pâte à modeler entre les boules : elles restent collées. Calcule leur vitesse juste après, et "
             r"l'énergie cinétique perdue.",
             r"<p>Le type de choc a changé : combien d'inconnues ? Combien d'équations ?</p>",
             r"<p>\(m_1v_1=(m_1+m_2)\,v'\), donc \(v'=\dfrac{0{,}4}{0{,}4}\), <u>\(v'=1\ms\)</u>.</p>"
             r"<p>Avant : \(\frac12\times0{,}1\times16=0{,}8\ \mathrm J\). Après : \(\frac12\times0{,}4\times1=0{,}2\ \mathrm J\). "
             r"<u>Perte : \(0{,}6\ \mathrm J\).</u></p>"),
        ]),

    # 4. Seul
    exercice(1, "★",
             r"<p><strong>Les boules de pétanque.</strong> Une boule de \(700\ \mathrm g\) arrive à \(5\ms\) sur une boule identique, "
             r"immobile. Le choc est parfaitement élastique et se fait en ligne droite.</p>"
             r"<p>a) Calcule les deux vitesses juste après le choc.</p>"
             r"<p>b) Même question si la boule immobile est un cochonnet de \(14\ \mathrm g\). Compare avec \(2v_1\).</p>",
             r"<p>La boule 2 est immobile : tu peux utiliser les deux formules de la fiche 2.</p>",
             r"""<p>Système {deux objets}, pseudo-isolé. Choc élastique, cible immobile.</p>
<p>a) \(m_1=m_2\) : \(v_1'=0\) et \(v_2'=v_1\). <u>La première s'arrête net, la seconde part à \(5\ms\).</u></p>
<p>b) \(v_1'=\dfrac{700-14}{714}\times5\), <u>\(v_1'\approx4{,}8\ms\)</u>. \(v_2'=\dfrac{2\times700}{714}\times5\),
<u>\(v_2'\approx9{,}8\ms\)</u>.</p>
<p>La boule est à peine freinée, et le cochonnet part presque à \(2v_1=10\ms\).</p>""")
    + exercice(2, "★★",
               r"<p><strong>Vrai ou faux compte rendu ?</strong> Un chariot de \(2\ \mathrm{kg}\) arrive à \(3\ms\) sur un chariot de "
               r"\(1\ \mathrm{kg}\) immobile, sur un rail horizontal sans frottement. Trois élèves annoncent les vitesses mesurées "
               r"après le choc :</p>"
               r"""<div class="table-wrap"><table><thead><tr><th></th><th>\(v_1'\)</th><th>\(v_2'\)</th></tr></thead><tbody>"""
               r"<tr><td>Awa</td><td>\(1\ms\)</td><td>\(4\ms\)</td></tr>"
               r"<tr><td>Modou</td><td>\(1{,}5\ms\)</td><td>\(3\ms\)</td></tr>"
               r"<tr><td>Fatou</td><td>\(2\ms\)</td><td>\(3\ms\)</td></tr></tbody></table></div>"
               r"<p>a) Un des trois résultats est impossible. Lequel ?</p>"
               r"<p>b) Pour les deux autres, le choc est-il élastique ? Est-il mou ?</p>",
               r"<p>Un résultat possible doit d'abord conserver la quantité de mouvement. Calcule-la avant, puis après, pour chacun. "
               r"L'énergie cinétique vient ensuite.</p>",
               r"""<p>Avant : \(p=2\times3=6\kgms\) et \(E_c=\frac12\times2\times9=9\ \mathrm J\).</p>
<p>a) Après. Awa : \(2+4=6\). Modou : \(3+3=6\). Fatou : \(4+3=7\kgms\). <u>Le résultat de Fatou est impossible</u> : la quantité
de mouvement doit se conserver.</p>
<p>b) Awa : \(E_c=1+8=9\ \mathrm J\). <u>Le choc est élastique.</u></p>
<p>Modou : \(E_c=2{,}25+4{,}5=6{,}75\ \mathrm J\). De l'énergie est perdue : <u>il n'est pas élastique</u>. Il n'est pas mou non plus :
les chariots n'ont pas la même vitesse après.</p>""",
               r"<p>Mou et élastique sont les deux cas extrêmes. Un choc réel est souvent entre les deux. L'énoncé donne alors une des "
               r"vitesses.</p>")
    + exercice(3, "★★",
               r"<p><strong>Le canon sur roues.</strong> Un canon de \(1000\ \mathrm{kg}\), immobile sur un sol horizontal, tire "
               r"horizontalement un obus de \(10\ \mathrm{kg}\) à \(200\ms\).</p>"
               r"<p>a) Calcule la vitesse de recul du canon.</p>"
               r"<p>b) Après le tir, le canon est freiné par une force constante \(f=500\ \mathrm N\). Sur quelle distance "
               r"recule-t-il ?</p>"
               r"<p>c) Pendant combien de temps recule-t-il ?</p>"
               r"<p>d) On veut réduire le recul de moitié avec la même force \(f\). Un élève propose de doubler la masse du canon. "
               r"A-t-il raison ?</p>",
               r"<p>a) Tout est immobile avant. b) Une distance, sans durée. c) Une durée. d) Écris la distance avec des lettres, en "
               r"remplaçant la vitesse de recul par son expression.</p>",
               r"""<p>a) Système {canon + obus}, pseudo-isolé pendant le tir. Sur un axe dans le sens de l'obus :
\(0=1000\,v_1'+10\times200\), donc \(v_1'=-2\ms\). <u>Il recule à \(2\ms\).</u></p>
<p>b) TEC pour le canon : \(0-\frac12\times1000\times2^2=-500\,d\) (le poids et la réaction ne travaillent pas), donc
<u>\(d=4\ \mathrm m\)</u>.</p>
<p>c) TCI sur l'axe du recul : \(-f=Ma\), donc \(a=-0{,}5\mss\). \(\Delta t=\dfrac{\Delta v}{a}=\dfrac{0-2}{-0{,}5}\),
<u>\(\Delta t=4\ \mathrm s\)</u>.</p>
<p>d) \(d=\dfrac{Mv_1'^2}{2f}\) et \(v_1'=\dfrac{mv}{M}\) (en valeur), donc \(d=\dfrac{(mv)^2}{2fM}\). Si \(M\) double, \(d\) est
divisée par 2. <u>Il a raison</u> : \(d=2\ \mathrm m\).</p>""")
    + exercice(4, "★★★ type bac",
               r"<p><strong>Descente, choc, remontée.</strong> Un solide \(S_1\) de masse \(m_1=200\ \mathrm g\) part sans vitesse du "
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
               r"parcourt-il sur \(CD\) ? Quelle énergie cinétique le choc fait-il perdre ?</p>",
               r"<p>Trois morceaux : avant, pendant, après le choc. Pour la question 3, sers-toi de la démonstration de la fiche 2. Pour les "
               r"questions 5 et 6, la hauteur est \(h=d\sin\alpha\).</p>",
               r"""<p>1. TEC pour \(S_1\) entre \(A\) et \(B\) : \(\frac12m_1v_B^2-0=W(\vec P)+W(\vec R_N)=m_1g\,AB\sin\alpha+0\).
\(v_B=\sqrt{2\times10\times0{,}8}\), <u>\(v_B=4\ms\)</u>.</p>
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
<p>6. Choc mou : \(m_1v_C=(m_1+m_2)\,v'\), donc \(v'=\dfrac{0{,}6}{0{,}3}=2\ms\). Puis \(d'=\dfrac{v'^2}{2g\sin\alpha}\),
<u>\(d'=0{,}4\ \mathrm m\)</u>.</p>
<p>Énergie : \(0{,}9\ \mathrm J\) avant, \(\frac12\times0{,}3\times4=0{,}6\ \mathrm J\) après. <u>Perte : \(0{,}3\ \mathrm J\).</u></p>""",
               r"<p>À la question 3, « établis » demande la démonstration. Donner seulement les formules ne suffit pas.</p>"),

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

    objectif(r"On étudie tous les mouvements en ligne droite : tirer, freiner, descendre ou monter une pente, tomber.",
             r"C'est la première partie de presque tous les problèmes. Le résultat obtenu ici (une vitesse, une durée) sert dans la "
             r"suite : un cercle, un choc, un projectile.",
             r"Avec <strong>une seule méthode</strong>. D'un cas à l'autre, il n'y a que deux choses qui changent : les forces et le "
             r"sens de l'axe.")
    + video("dyn-rectilignes.mp4", "Descendre, monter, tomber : les mouvements en ligne droite", "5 min 04")
    + r"""<h4>Que me demande-t-on, et quel outil je prends ?</h4>"""
    + tableau(["La question", "L'outil"],
              [["Une accélération, une force, une durée", "<strong>TCI</strong>, puis les équations horaires"],
               ["Une vitesse ou une distance, sans durée", "<strong>TEC</strong> (ou le TCI, puis \\(v^2-v_0^2=2a\\,d\\))"],
               ["La vitesse est constante", "<strong>Principe de l'inertie</strong> : les forces se compensent"]])
    + r"""
<h4>La méthode : deux axes, deux équations</h4>
<p>On choisit toujours <strong>\((Ox)\) le long du mouvement, dans le sens du mouvement</strong>, et \((Oy)\) perpendiculaire.
Pourquoi ? Parce que l'accélération n'a alors qu'une seule composante.</p>
<ul>
<li><strong>Sur \((Ox)\)</strong> : la somme des projections vaut \(ma\). On trouve \(a\).</li>
<li><strong>Sur \((Oy)\)</strong> : le solide ne décolle pas et ne s'enfonce pas, donc \(a_y=0\). On trouve \(R_N\).</li>
</ul>
<p>Le frottement \(\vec f\) est toujours <strong>opposé à la vitesse</strong>. Sur \((Ox)\), il compte donc en moins. Et si le solide
change de sens, \(\vec f\) change de sens aussi : il faut refaire le schéma.</p>
"""
    + retenir(corps=r"<p>Si les forces sont constantes, \(a\) est constante : le mouvement est rectiligne uniformément varié.</p>"
              r"\[v=at+v_0\qquad x=\tfrac12at^2+v_0t+x_0\qquad v^2-v_0^2=2a\,(x-x_0)\]"
              r"<p>\(a\cdot v\gt0\) : accéléré. \(a\cdot v\lt0\) : retardé.</p>",
              label="Les équations horaires")
    + examen(p(r"« Quelle est la nature du mouvement ? » attend trois mots : la <strong>trajectoire</strong> (rectiligne), "
               r"l'<strong>accélération</strong> (constante, donc uniformément varié), le <strong>sens</strong> (accéléré ou "
               r"retardé), avec la justification."), label="Au bac"),

    fiche(1, "Plan horizontal : tirer un objet",
          figure("rect-traction", alt="Une caisse tirée vers la droite par une force F inclinée d'un angle alpha vers le haut, avec "
                 "le poids, la réaction normale et le frottement vers la gauche.",
                 legende=r"La corde tire en avant, et un peu vers le haut."),
          r"L'accélération, et la réaction \(R_N\).", r"Le TCI, projeté sur les deux axes.",
          r"\[a=\frac{F\cos\alpha-f}{m}\qquad R_N=mg-F\sin\alpha\]",
          r"Écrire \(R_N=mg\). La corde soulève un peu la caisse : le sol a moins à porter.",
          p(r"\(m=10\ \mathrm{kg}\), \(F=50\ \mathrm N\), \(\cos\alpha=0{,}8\), \(\sin\alpha=0{,}6\), \(f=20\ \mathrm N\), "
            r"\(g=10\mss\). La caisse part du repos. Vitesse après \(3\ \mathrm s\) ?",
            r"Système : la caisse. Référentiel terrestre supposé galiléen. TCI : \(\vec P+\vec R_N+\vec F+\vec f=m\vec a\).",
            r"Sur \((Ox)\) : \(0+0+F\cos\alpha-f=ma\), donc \(a=\dfrac{40-20}{10}\), <u>\(a=2\mss\)</u>.",
            r"Sur \((Oy)\) : \(-mg+R_N+F\sin\alpha+0=0\), donc \(R_N=100-30\), <u>\(R_N=70\ \mathrm N\)</u>.",
            r"\(v=at+0=2\times3\), <u>\(v=6\ms\)</u>."))
    + fiche(2, "Plan horizontal : freiner",
            figure("rect-freinage", alt="Une voiture lancée à la vitesse v0, avec une force de freinage f vers l'arrière, s'arrête "
                   "après la distance d."),
            r"La distance d'arrêt \(d\) et la durée du freinage.", r"Distance : TEC ou TCI. Durée : TCI.",
            r"\[a=-\frac fm\qquad d=\frac{mv_0^2}{2f}\qquad t=\frac{mv_0}{f}\]",
            r"Oublier que \(d\) dépend de \(v_0^2\) : deux fois plus vite, c'est <strong>quatre fois</strong> plus de distance.",
            p(r"Une voiture de \(1000\ \mathrm{kg}\) roule à \(20\ms\) et freine avec \(f=5000\ \mathrm N\).",
              r"<strong>Façon 1, le TEC</strong>, de \(v_0\) jusqu'à l'arrêt : \(0-\frac12mv_0^2=W(\vec P)+W(\vec R_N)+W(\vec f)\). "
              r"\(\vec P\) et \(\vec R_N\) sont perpendiculaires au déplacement : travaux nuls. \(W(\vec f)=-f\,d\).",
              r"\(d=\dfrac{1000\times400}{2\times5000}\), <u>\(d=40\ \mathrm m\)</u>.",
              r"<strong>Façon 2, le TCI.</strong> Sur \((Ox)\) : \(-f=ma\), donc \(a=-5\mss\). "
              r"\(0-v_0^2=2a\,d\), donc \(d=\dfrac{400}{10}=40\ \mathrm m\).",
              r"<strong>La durée</strong> : \(0=at+v_0\), donc \(t=\dfrac{20}{5}\), <u>\(t=4\ \mathrm s\)</u>."))
    + fiche(3, "Plan incliné : descendre",
            figure("rect-descente", alt="Un solide descend un plan incliné : poids vertical, réaction perpendiculaire au plan, "
                   "frottement vers le haut de la pente."),
            r"L'accélération, la vitesse en bas, la durée.", r"TCI, puis équations horaires. Pour la vitesse seule : TEC.",
            r"\[a=g\sin\alpha-\frac fm\qquad R_N=mg\cos\alpha\]<p>Sans frottement : \(a=g\sin\alpha\). La masse n'y est plus.</p>",
            r"Échanger sinus et cosinus. Contrôle : si la pente devient plate, \(\alpha=0\), et on doit trouver \(a=0\).",
            p(r"\(m=2\ \mathrm{kg}\), \(\alpha=30^\circ\), \(f=4\ \mathrm N\), \(AB=6\ \mathrm m\), départ sans vitesse.",
              r"TCI : \(\vec P+\vec R_N+\vec f=m\vec a\).",
              r"Sur \((Ox)\) : \(mg\sin\alpha+0-f=ma\), donc \(a=10\times0{,}5-\dfrac42\), <u>\(a=3\mss\)</u>.",
              r"Sur \((Oy)\) : \(-mg\cos\alpha+R_N+0=0\), donc <u>\(R_N\approx17{,}3\ \mathrm N\)</u>.",
              r"<strong>Vitesse, façon 1 (TEC)</strong> : \(\frac12mv_B^2-0=mg\,AB\sin\alpha+0-f\,AB=60-24=36\ \mathrm J\), donc "
              r"<u>\(v_B=6\ms\)</u>.",
              r"<strong>Façon 2 (TCI)</strong> : \(v_B^2-0=2a\,AB=36\). C'est pareil.",
              r"<strong>Durée</strong> : \(v_B=at\), donc <u>\(t=2\ \mathrm s\)</u>."),
            volet("La réaction totale du plan",
                  p(r"Le plan exerce deux actions : \(\vec R_N\), perpendiculaire, et \(\vec f\), le long du plan. La réaction totale est "
                    r"\(\vec R=\vec R_N+\vec f\). Elles sont perpendiculaires, donc \(R=\sqrt{R_N^2+f^2}\).",
                    r"Ici : \(R=\sqrt{17{,}3^2+4^2}\approx17{,}8\ \mathrm N\).")))
    + fiche(4, "Plan incliné : monter, puis redescendre",
            figure("rect-montee", alt="Un solide lancé vers le haut du plan : le frottement est dirigé vers le bas de la pente, comme "
                   "la composante du poids.",
                   legende=r"En montée, \(\vec f\) et le poids freinent tous les deux."),
            r"La distance de montée, puis la vitesse au retour.",
            r"TCI ou TEC, mais <strong>deux fois</strong> : une pour la montée, une pour la descente.",
            r"<p>Montée, axe vers le haut : \(a_1=-\left(g\sin\alpha+\dfrac fm\right)\).</p>"
            r"<p>Descente, axe vers le bas : \(a_2=g\sin\alpha-\dfrac fm\).</p>"
            r"<p>Il redescend seulement si \(mg\sin\alpha\gt f\).</p>",
            r"Garder la même accélération pour les deux trajets. Avec du frottement, elles sont différentes, et il revient moins vite "
            r"qu'il n'est parti.",
            p(r"\(m=2\ \mathrm{kg}\), \(\alpha=30^\circ\), \(f=2\ \mathrm N\), lancé de \(O\) à \(6\ms\).",
              r"<strong>Montée.</strong> Sur \((Ox)\) vers le haut : \(-mg\sin\alpha-f=ma_1\), donc \(a_1=-5-1=-6\mss\).",
              r"\(0-6^2=2\times(-6)\,d\), donc <u>\(d=3\ \mathrm m\)</u>. Durée : \(0=-6t+6\), <u>\(t=1\ \mathrm s\)</u>.",
              r"<strong>Redescend-il ?</strong> \(mg\sin\alpha=10\ \mathrm N\) et \(f=2\ \mathrm N\) : oui.",
              r"<strong>Descente.</strong> \(\vec f\) est maintenant vers le haut : \(mg\sin\alpha-f=ma_2\), donc \(a_2=5-1=4\mss\).",
              r"\(v^2=2\times4\times3=24\), <u>\(v\approx4{,}9\ms\)</u>. C'est moins que \(6\ms\).",
              r"<strong>Contrôle par le TEC</strong> sur l'aller-retour : le poids a un travail total nul (il revient à la même hauteur). "
              r"\(\frac12mv^2-\frac12mv_0^2=-f\times2d\), soit \(\frac12\times2\times v^2=36-12=24\)."))
    + fiche(5, "La chute libre et le lancer vertical",
            figure("rect-chute", alt="À gauche, une bille lâchée d'une hauteur H, axe vers le bas. À droite, une bille lancée vers le haut "
                   "depuis une hauteur h, axe vers le haut."),
            r"La durée, la vitesse au sol, la hauteur maximale.",
            r"TCI avec une seule force, le poids. C'est cela, une chute <strong>libre</strong>.",
            r"\[m\vec g=m\vec a\quad\text{donc}\quad\vec a=\vec g\]<p>Toutes les masses tombent de la même façon.</p>"
            r"<p>Lâcher d'une hauteur \(H\) : \(t=\sqrt{\dfrac{2H}{g}}\), \(v=\sqrt{2gH}\).</p>",
            r"Découper le lancer vers le haut en deux mouvements. Une seule équation suffit, de la main jusqu'au sol, si on garde le même "
            r"axe : \(a=-g\) tout le temps, même quand la balle redescend.",
            p(r"<strong>Lâcher</strong> de \(H=20\ \mathrm m\). Axe vers le bas : \(z=\frac12gt^2\). \(20=5t^2\), donc "
              r"<u>\(t=2\ \mathrm s\)</u> et \(v=gt\), <u>\(v=20\ms\)</u>.",
              r"<strong>Lancer</strong> vers le haut à \(15\ms\), d'une hauteur \(h=20\ \mathrm m\). Axe vers le haut, origine au sol : "
              r"\(z=-5t^2+15t+20\) et \(v=-10t+15\).",
              r"<strong>Hauteur maximale</strong> : au sommet, \(v=0\), donc \(t=1{,}5\ \mathrm s\). "
              r"\(z_{\max}=-11{,}25+22{,}5+20\), <u>\(z_{\max}=31{,}25\ \mathrm m\)</u>.",
              r"<strong>Arrivée au sol</strong> : \(z=0\), soit \(t^2-3t-4=0\). Solutions : \(-1\) et \(4\). Une date après le lancer est "
              r"positive : <u>\(t=4\ \mathrm s\)</u>. \(v=-40+15\), <u>\(v=-25\ms\)</u> : elle descend à \(25\ms\).")),

    p(r"Un skieur descend une piste, puis s'arrête sur le plat. <strong>Écris d'abord l'outil</strong> à côté de chaque question.")
    + volet("Vérifier mes choix d'outils",
            p(r"Questions 1 et 2 : une accélération, une force → TCI.", r"Question 3 : vitesse et durée → TEC ou TCI, puis équation horaire.",
              r"Question 4 : une distance → TEC.", r"Question 5 : une durée → TCI.", r"Question 6 : vitesse constante → principe de l'inertie."))
    + guide(p(r"Un skieur de masse \(m=80\ \mathrm{kg}\) (avec son équipement) part sans vitesse de \(A\). La piste \(AB=24\ \mathrm m\) est "
              r"inclinée de \(\alpha=30^\circ\), puis la piste est horizontale. Sur tout le trajet, le frottement vaut "
              r"\(f=160\ \mathrm N\). On prend \(g=10\mss\).")
            + figure("rect-guide", alt="Le skieur sur la pente AB, puis la partie horizontale où il s'arrête en C."),
            [(r"Calcule l'accélération sur \(AB\).", p(r"\((Ox)\) le long de la pente, vers le bas. Le poids se projette avec un sinus."),
              p(r"Système : le skieur. Référentiel terrestre supposé galiléen. TCI : \(\vec P+\vec R_N+\vec f=m\vec a_1\).",
                r"Sur \((Ox)\) : \(mg\sin\alpha-f=ma_1\), donc \(a_1=5-\dfrac{160}{80}\), <u>\(a_1=3\mss\)</u>.")),
             (r"Calcule la réaction normale sur la pente.", p(r"Projette sur \((Oy)\), perpendiculaire à la pente. Que vaut \(a_y\) ?"),
              p(r"\(R_N-mg\cos\alpha=0\), donc \(R_N=800\times0{,}866\), <u>\(R_N\approx693\ \mathrm N\)</u>.")),
             (r"Calcule la vitesse \(v_B\) et la durée de la descente.", p(r"La relation sans le temps, puis \(v=at\)."),
              p(r"\(v_B^2=2\times3\times24=144\), <u>\(v_B=12\ms\)</u>. \(t_1=\dfrac{12}{3}\), <u>\(t_1=4\ \mathrm s\)</u>.",
                r"Avec le TEC : \(\frac12\times80\,v_B^2=(400-160)\times24=5760\ \mathrm J\), donc \(v_B^2=144\).")),
             (r"Sur quelle distance \(BC\) s'arrête-t-il ?", p(r"TEC entre \(B\) et \(C\). Sur le plat, quelles forces travaillent ?"),
              p(r"\(0-\frac12mv_B^2=0+0-f\,BC\), donc \(BC=\dfrac{5760}{160}\), <u>\(BC=36\ \mathrm m\)</u>.")),
             (r"Combien de temps dure ce freinage ?", p(r"Il faut la nouvelle accélération."),
              p(r"Sur l'horizontale : \(-f=ma_2\), donc \(a_2=-2\mss\). \(0=-2t_2+12\), <u>\(t_2=6\ \mathrm s\)</u>.")),
             (r"Avec le même frottement, quelle pente \(\alpha'\) lui ferait garder une vitesse constante ?",
              p(r"Vitesse constante en ligne droite : les forces se compensent, donc \(a=0\)."),
              p(r"\(mg\sin\alpha'-f=0\), donc \(\sin\alpha'=\dfrac{160}{800}=0{,}2\), <u>\(\alpha'\approx11{,}5^\circ\)</u>."))]),

    exercice(1, "★",
             p(r"<strong>Le sac de riz.</strong> Un sac de \(50\ \mathrm{kg}\) est tiré sur un sol horizontal, à vitesse constante, par une "
               r"corde qui fait \(60^\circ\) avec le sol. La corde tire avec \(F=100\ \mathrm N\). On prend \(g=10\mss\).",
               r"a) Calcule le frottement \(f\).", r"b) Calcule la réaction normale \(R_N\).",
               r"c) Quel serait le mouvement si on tirait plus fort ?"),
             p(r"« Vitesse constante » en ligne droite : que vaut \(a\) ? Puis projette sur les deux axes."),
             p(r"Principe de l'inertie : \(\vec P+\vec R_N+\vec F+\vec f=\vec 0\).",
               r"a) Sur \((Ox)\) : \(F\cos60^\circ-f=0\), <u>\(f=50\ \mathrm N\)</u>.",
               r"b) Sur \((Oy)\) : \(R_N+F\sin60^\circ-mg=0\), donc \(R_N=500-86{,}6\), <u>\(R_N\approx413\ \mathrm N\)</u>.",
               r"c) \(F\cos60^\circ\) dépasserait \(f\) : \(a\gt0\), le mouvement serait accéléré."))
    + exercice(2, "★★",
               p(r"<strong>Mesurer un frottement.</strong> Un solide de \(0{,}5\ \mathrm{kg}\) part sans vitesse et glisse sur un plan incliné de "
                 r"\(30^\circ\). On mesure qu'il parcourt \(AB=1{,}2\ \mathrm m\) en \(1\ \mathrm s\). On prend \(g=10\mss\).",
                 r"a) Calcule son accélération. Est-ce la valeur attendue sans frottement ?", r"b) Déduis-en le frottement \(f\).",
                 r"c) Calcule \(v_B\), puis vérifie ta valeur de \(f\) avec le TEC."),
               p(r"a) \(x=\frac12at^2\). b) TCI le long de la pente, mais cette fois l'inconnue est \(f\)."),
               p(r"a) \(1{,}2=\frac12a\times1^2\), <u>\(a=2{,}4\mss\)</u>. Sans frottement, on aurait \(g\sin30^\circ=5\mss\) : il y a donc un "
                 r"frottement.",
                 r"b) \(mg\sin\alpha-f=ma\), donc \(f=0{,}5\,(5-2{,}4)\), <u>\(f=1{,}3\ \mathrm N\)</u>.",
                 r"c) \(v_B=at\), <u>\(v_B=2{,}4\ms\)</u>. \(\frac12mv_B^2=1{,}44\ \mathrm J\). Travaux : "
                 r"\(mg\,AB\sin\alpha-f\,AB=3-1{,}56=1{,}44\ \mathrm J\). C'est cohérent."))
    + exercice(3, "★★",
               p(r"<strong>Les deux mangues.</strong> Du haut d'un immeuble de \(45\ \mathrm m\), on lâche une mangue \(M_1\) sans vitesse. "
                 r"\(1\ \mathrm s\) plus tard, on lance une mangue \(M_2\) verticalement vers le bas. Elles touchent le sol en même temps. On "
                 r"néglige l'air et on prend \(g=10\mss\).",
                 r"a) Combien de temps dure la chute de \(M_1\) ?", r"b) Avec quelle vitesse \(v_0\) a-t-on lancé \(M_2\) ?",
                 r"c) Calcule les deux vitesses d'arrivée au sol."),
               p(r"Axe vers le bas, origine en haut. \(M_2\) a une seconde de moins pour faire la même distance."),
               p(r"Une seule force, le poids : \(\vec a=\vec g\).",
                 r"a) \(45=5t^2\), <u>\(t=3\ \mathrm s\)</u>.",
                 r"b) \(M_2\) tombe pendant \(2\ \mathrm s\) : \(45=5\times4+v_0\times2\), <u>\(v_0=12{,}5\ms\)</u>.",
                 r"c) \(v_1=10\times3\), <u>\(v_1=30\ms\)</u>. \(v_2=12{,}5+20\), <u>\(v_2=32{,}5\ms\)</u>."))
    + exercice(4, "★★★ type bac",
               p(r"<strong>Aller-retour sur un plan incliné.</strong> Un solide de masse \(m=1\ \mathrm{kg}\) est lancé du point \(O\) vers le "
                 r"haut d'un plan incliné, à \(v_0=8\ms\). L'angle \(\alpha\) vérifie \(\sin\alpha=0{,}6\) et \(\cos\alpha=0{,}8\). Le "
                 r"frottement équivaut à une force constante \(f=2\ \mathrm N\). On prend \(g=10\mss\).",
                 r"1. Fais le bilan des forces et le schéma pendant la montée.",
                 r"2. Énonce le théorème du centre d'inertie. Calcule l'accélération et la réaction normale.",
                 r"3. Écris \(v(t)\) et \(x(t)\). À quelle date et à quelle distance de \(O\) s'arrête-t-il ?",
                 r"4. Montre qu'il redescend, puis calcule sa nouvelle accélération.",
                 r"5. Calcule sa vitesse quand il repasse en \(O\), et la durée totale de l'aller-retour.",
                 r"6. Calcule l'énergie mécanique perdue. Compare-la au travail du frottement."),
               p(r"Montée et descente sont deux exercices différents. Refais le schéma pour la descente : \(\vec f\) a changé de sens."),
               p(r"1. Forces : \(\vec P\) vertical, \(\vec R_N\) perpendiculaire au plan, \(\vec f\) vers le bas du plan (opposée à la vitesse).",
                 r"2. Dans un référentiel galiléen, la somme des forces extérieures est égale à la masse multipliée par l'accélération du "
                 r"centre d'inertie. Axe \((Ox)\) vers le haut du plan : \(-mg\sin\alpha-f=ma_1\), <u>\(a_1=-8\mss\)</u>. Sur \((Oy)\) : "
                 r"\(R_N=mg\cos\alpha\), <u>\(R_N=8\ \mathrm N\)</u>.",
                 r"3. \(v=-8t+8\) et \(x=-4t^2+8t\). \(v=0\) pour <u>\(t_1=1\ \mathrm s\)</u>, et \(x=-4+8\), <u>\(x=4\ \mathrm m\)</u>.",
                 r"4. \(mg\sin\alpha=6\ \mathrm N\gt f=2\ \mathrm N\) : il redescend. Axe vers le bas, \(\vec f\) vers le haut : "
                 r"\(mg\sin\alpha-f=ma_2\), <u>\(a_2=4\mss\)</u>.",
                 r"5. \(v^2=2\times4\times4=32\), <u>\(v\approx5{,}7\ms\)</u>. \(t_2=\dfrac{5{,}66}{4}\approx1{,}4\ \mathrm s\). Durée totale : "
                 r"<u>environ \(2{,}4\ \mathrm s\)</u>.",
                 r"6. En \(O\), la hauteur est la même : la perte est \(\frac12m(v_0^2-v^2)=32-16\), <u>\(16\ \mathrm J\)</u>. Le travail du "
                 r"frottement est \(-f\times2\times4=-16\ \mathrm J\). Toute l'énergie perdue est passée en chaleur."),
               p(r"La question 4 demande une justification avant le calcul : compare \(mg\sin\alpha\) et \(f\).")),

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
