"""Partie 2 · Chocs et recul, puis mouvements rectilignes.

Calculs contrôlés par outils/verif_dynamique_chocs.py. Sources d'inspiration : cours de Wahab Diop (chocs, recul), sa série TS 2024/2025
sur la dynamique, fascicule du lycée de Bambey Sérère, étapes d1 et d2 de physique-p2-dynamique ; énoncés réécrits.
"""
from moteur.blocs import a_retenir, etape, examen, exercice, qcm, retenir

from _fiches import copie, fiche, guide, volet
from _figures import figure

CORPS = {}

CORPS["chocs"] = etape(
    qcm("entree", [
        (r"La quantité de mouvement d'un solide de \(3\ \mathrm{kg}\) qui roule à \(4\ms\) vaut :",
         [r"\(24\ \mathrm J\)", r"\(12\kgms\)", r"\(7\kgms\)"], 1,
         r"\(p=mv=3\times4\). \(24\ \mathrm J\), c'est son énergie cinétique."),
        (r"Un objet va dans le sens contraire de l'axe \((Ox)\), à \(2\ms\). Sur cet axe, sa vitesse se note :",
         [r"\(-2\ms\)", r"\(2\ms\)", r"\(0\)"], 0,
         r"Le signe dit le sens. La valeur de la vitesse, elle, reste \(2\ms\)."),
        (r"Pendant le choc de deux chariots, la force de 1 sur 2 et la force de 2 sur 1 :",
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
        (r"Dans un choc mou, on peut écrire la conservation :",
         [r"de la quantité de mouvement seulement", r"de l'énergie cinétique seulement", r"des deux"], 0,
         r"Une partie de l'énergie cinétique devient chaleur et déformation."),
        (r"Une balle « s'enfonce » dans un bloc. Le choc est :",
         [r"élastique", r"mou", r"on ne peut pas savoir"], 1,
         r"Après le choc, la balle et le bloc ont la même vitesse."),
        (r"Une bille légère heurte une bille lourde immobile (choc élastique, de face). La bille légère :",
         [r"s'arrête", r"continue dans le même sens", r"repart en arrière"], 2,
         r"\(m_1\lt m_2\), donc \(v_1'=\dfrac{m_1-m_2}{m_1+m_2}\,v_1\) est négative."),
        (r"Un fusil de \(5\ \mathrm{kg}\) tire une balle de \(10\ \mathrm g\) à \(500\ms\). Il recule à :",
         [r"\(1\ms\)", r"\(1000\ms\)", r"\(0{,}1\ms\)"], 0,
         r"\(\dfrac{0{,}01\times500}{5}=1\). Pense à convertir les grammes."),
        (r"Un pendule heurte une boule, qui glisse ensuite sur le sol. Pour trouver la distance d'arrêt, il faut :",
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
