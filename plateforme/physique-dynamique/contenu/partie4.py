"""Partie 4 · Champs uniformes : le projectile, la particule dans un champ électrique.

Calculs contrôlés par outils/verif_dynamique_suite.py. Sources d'inspiration : cours et séries de Wahab Diop, fascicules TS2, bac S2
(2012 lancer du poids, 2014 balistique) ; énoncés réécrits.
"""
from moteur.blocs import a_retenir, etape, examen, exercice, qcm, retenir, video

from _fiches import cas, copie, en_plus, guide_court, modele, p, tableau, volet
from _figures import figure

CORPS = {}

CORPS["projectile"] = etape(
    qcm("entree", [
        (r"Un vecteur \(\vec v_0\) fait l'angle \(\alpha\) avec l'horizontale. Sa composante verticale est :",
         [r"\(v_0\cos\alpha\)", r"\(v_0\sin\alpha\)", r"\(v_0\tan\alpha\)"], 1, r"Le côté opposé à l'angle : sinus."),
        (r"Une primitive de \(-gt+v_0\sin\alpha\) (par rapport à \(t\)) est :",
         [r"\(-\frac12gt^2+v_0\sin\alpha\;t\)", r"\(-g\)", r"\(-gt^2+v_0\sin\alpha\;t\)"], 0, r"La primitive de \(t\) est \(\frac12t^2\)."),
        (r"On néglige l'air. Une fois lancée, une balle est soumise :", [r"à la force du lanceur et au poids", r"à aucune force", r"à son poids seul"], 2,
         r"Le lanceur ne la touche plus."),
    ]),

    # 1. Comprendre
    r"""<h4>Un ballon en l'air</h4>
<p>On lance un ballon. <strong>À quelle hauteur monte-t-il ? Où retombe-t-il ? Passe-t-il au-dessus du mur ?</strong></p>
<p>Pendant le vol, une seule force : le poids. Tout le reste s'en déduit par une chaîne de quatre étapes, toujours la même.</p>
"""
    + video("dyn-tir.mp4", 'Le projectile : du TCI à la trajectoire, puis les trois questions du bac', "10 min 04")
    + r"""
<h4>L'idée : deux mouvements en un</h4>
<p>Le poids est vertical. Il ne peut donc rien changer à l'horizontale. Le mouvement se sépare en deux :</p>
<ul>
<li><strong>sur \((Ox)\)</strong>, horizontal : aucune force, donc vitesse constante ;</li>
<li><strong>sur \((Oy)\)</strong>, vertical : le poids, donc un mouvement uniformément varié, comme un lancer vertical.</li>
</ul>
<h4>La chaîne : \(\vec a\), puis \(\vec v\), puis la position, puis la trajectoire</h4>
<p>On garde les lettres jusqu'au bout. Les nombres viennent à la fin, seulement si on les demande.</p>
"""
    + figure("proj-oblique", alt="Une trajectoire en cloche partant de O avec la vitesse v zéro inclinée de alpha, de sommet S, retombant en I. Le vecteur g est vertical, vers le bas.",
             legende=r"Axe \((Oy)\) vers le haut. \(\vec g\) est vertical, vers le bas. En rose, ce que l'on cherchera : la hauteur \(H\) et la portée \(OI\).")
    + copie(p(r"<strong>Étape 1 : l'accélération.</strong> Système : le ballon. Référentiel terrestre supposé galiléen. Une seule force, le poids.",
              r"TCI : \(\vec P=m\vec a\), donc \(m\vec g=m\vec a\), et <u>\(\vec a=\vec g\)</u>.",
              r"\(\vec g\) est vertical : rien sur \((Ox)\). Il descend et \((Oy)\) monte : signe moins.")
            + r"\[\vec g\begin{cases}g_x=0\\g_y=-g\end{cases}\qquad\vec a\begin{cases}a_x=0\\a_y=-g\end{cases}\]", "L'accélération, sur la copie")
    + copie(p(r"<strong>Étape 2 : la vitesse.</strong> \(\vec a\) est la dérivée de \(\vec v\). On prend donc une primitive de chaque coordonnée, <strong>avec une constante</strong> :")
            + r"\[\vec v\begin{cases}v_x=C_1\\v_y=-gt+C_2\end{cases}\]"
            + p(r"<strong>Conditions initiales.</strong> À \(t=0\), la vitesse est \(\vec v_0\), inclinée de \(\alpha\) :")
            + r"\[\vec v_0\begin{cases}v_{0x}=v_0\cos\alpha\\v_{0y}=v_0\sin\alpha\end{cases}\]"
            + p(r"On remplace \(t\) par \(0\) : \(C_1=v_0\cos\alpha\) et \(C_2=v_0\sin\alpha\).")
            + r"\[\vec v\begin{cases}v_x=v_0\cos\alpha\\v_y=-gt+v_0\sin\alpha\end{cases}\]", "La vitesse, sur la copie")
    + copie(p(r"<strong>Étape 3 : la position.</strong> \(\vec v\) est la dérivée de \(\overrightarrow{OM}\). Encore une primitive, encore deux constantes :")
            + r"\[\overrightarrow{OM}\begin{cases}x=v_0\cos\alpha\;t+C_3\\y=-\frac12gt^2+v_0\sin\alpha\;t+C_4\end{cases}\]"
            + p(r"<strong>Conditions initiales.</strong> À \(t=0\), le ballon est en \(O\) : \(x=0\) et \(y=0\). Donc \(C_3=0\) et \(C_4=0\).")
            + r"\[\overrightarrow{OM}\begin{cases}x=v_0\cos\alpha\;t\\y=-\frac12gt^2+v_0\sin\alpha\;t\end{cases}\]"
            + p(r"Si le ballon partait de la hauteur \(h\), on aurait \(C_4=h\)."), "La position, sur la copie")
    + r"""<h4>Une deuxième façon, plus directe</h4>"""
    + p(r"\(\vec a\) est <strong>constante</strong>. On connaît donc déjà la forme des équations horaires, sur chaque axe :")
    + r"\[x=\tfrac12a_xt^2+v_{0x}t+x_0\]\[y=\tfrac12a_yt^2+v_{0y}t+y_0\]"
    + p(r"On va chercher les coordonnées une par une, puis on remplace.")
    + tableau(["", r"Sur \((Ox)\)", r"Sur \((Oy)\)"],
              [[r"Accélération", r"\(a_x=0\)", r"\(a_y=-g\)"], [r"Vitesse de départ", r"\(v_{0x}=v_0\cos\alpha\)", r"\(v_{0y}=v_0\sin\alpha\)"],
               [r"Position de départ", r"\(x_0=0\)", r"\(y_0=0\)"]])
    + p(r"Je remplace :") + r"\[x=v_0\cos\alpha\;t\]\[y=-\tfrac12gt^2+v_0\sin\alpha\;t\]"
    + p(r"Les deux façons donnent la même chose. Si l'énoncé dit « établir », montre d'où viennent les formules : prends la première.")
    + copie(p(r"<strong>Étape 4 : la trajectoire.</strong> On cherche \(y\) en fonction de \(x\), sans le temps.",
              r"\(x=v_0\cos\alpha\;t\), donc \(t=\dfrac{x}{v_0\cos\alpha}\).", r"On met ce \(t\) dans \(y\) :")
            + r"\[y=-\frac12g\left(\frac{x}{v_0\cos\alpha}\right)^2+v_0\sin\alpha\,\frac{x}{v_0\cos\alpha}\]"
            + p(r"\(v_0\) se simplifie dans le second terme, et \(\dfrac{\sin\alpha}{\cos\alpha}=\tan\alpha\)."), "La trajectoire, sur la copie")
    + retenir(corps=r"\[y=-\frac{g}{2v_0^2\cos^2\alpha}\,x^2+x\tan\alpha\]<p>C'est un arc de <strong>parabole</strong>. Si le départ est à la hauteur \(h\), on "
              r"ajoute \(+h\).</p>", label="L'équation de la trajectoire")
    + r"""<h4>Que me demande-t-on, et quel outil je prends ?</h4>"""
    + tableau(["La question", "Ce que j'écris"],
              [["Le point le plus haut (flèche)", r"\(v_y=0\)"], ["Le point de chute", r"\(y=0\) (ou \(y=\) la hauteur du sol)"],
               ["Passe-t-il au-dessus de l'obstacle ?", r"Je calcule \(y\) pour l'abscisse \(x\) de l'obstacle, et je compare"],
               ["La vitesse en un point", r"TEC, ou \(v=\sqrt{v_x^2+v_y^2}\)"], ["Une durée", r"\(x=v_0\cos\alpha\;t\)"]])
    + modele("Tir oblique depuis le sol : flèche et portée", figure("proj-oblique", alt="Trajectoire avec la flèche H et la portée OI.", legende=r"En rose : la flèche \(H\) et la portée \(OI\)."), r"La hauteur maximale (flèche \(H\)) et la distance au sol (portée \(OI\)).", r"Sommet : \(v_y=0\). Chute : \(y=0\).", r"\[H=\frac{v_0^2\sin^2\alpha}{2g}\qquad OI=\frac{v_0^2\sin2\alpha}{g}\]<p>La portée est maximale pour \(\alpha=45^\circ\).</p>", r"Écrire \(v=0\) au sommet. Seule \(v_y\) est nulle : il reste la vitesse horizontale \(v_0\cos\alpha\).", p(r"\(v_0=20\ms\), \(\cos\alpha=0{,}8\), \(\sin\alpha=0{,}6\), \(g=10\mss\).",
            r"On part de \(v_y=-gt+v_0\sin\alpha\), \(x=v_0\cos\alpha\;t\) et \(y=-\frac12gt^2+v_0\sin\alpha\;t\).",
            r"<strong>Flèche</strong> : \(v_y=0\) pour <u>\(t_S=\dfrac{v_0\sin\alpha}{g}\)</u>. On met \(t_S\) dans \(y\) : <u>\(H=\dfrac{v_0^2\sin^2\alpha}{2g}\)</u>.",
            r"Application numérique : \(t_S=1{,}2\ \mathrm s\) ; \(H=\dfrac{400\times0{,}36}{20}\), <u>\(H=7{,}2\ \mathrm m\)</u>.",
            r"<strong>Portée</strong> : \(y=0\) donne \(t\left(v_0\sin\alpha-\frac12gt\right)=0\). \(t=0\) est le départ ; l'autre solution est <u>\(t_I=\dfrac{2v_0\sin\alpha}{g}\)</u>. On la met dans \(x\) : <u>\(OI=\dfrac{2v_0^2\sin\alpha\cos\alpha}{g}\)</u>.",
            r"Application numérique : \(t_I=2{,}4\ \mathrm s\) ; "
            r"\(OI=\dfrac{2\times400\times0{,}6\times0{,}8}{10}\), <u>\(OI=38{,}4\ \mathrm m\)</u>.",
            r"<strong>Trajectoire</strong> avec ces nombres : \(y=-\dfrac{10}{2\times400\times0{,}64}x^2+0{,}75\,x\), soit \(y=-\dfrac{5}{256}x^2+0{,}75\,x\)."), volet("Démonstration des deux formules",
                p(r"<strong>Flèche.</strong> \(v_y=0\) pour \(t_S=\dfrac{v_0\sin\alpha}{g}\). On remplace dans \(y\) : "
                  r"\(H=-\dfrac{v_0^2\sin^2\alpha}{2g}+\dfrac{v_0^2\sin^2\alpha}{g}=\dfrac{v_0^2\sin^2\alpha}{2g}\).",
                  r"<strong>Portée.</strong> \(y=0\) avec \(x\neq0\) : \(\dfrac{g\,x}{2v_0^2\cos^2\alpha}=\tan\alpha\), donc "
                  r"\(x=\dfrac{2v_0^2\sin\alpha\cos\alpha}{g}=\dfrac{v_0^2\sin2\alpha}{g}\).",
                  r"Elle est maximale quand \(\sin2\alpha=1\), donc \(2\alpha=90^\circ\) et \(\alpha=45^\circ\)."))
          + volet("La hauteur maximale par l'énergie",
                  p(r"TEC de \(O\) à \(S\) : \(\frac12mv_S^2-\frac12mv_0^2=-mgH\), avec \(v_S=v_0\cos\alpha=16\ms\). "
                    r"\(H=\dfrac{400-256}{20}=7{,}2\ \mathrm m\). C'est la deuxième façon, et un bon contrôle."))),

    # 2. Les cas voisins
    p(r"<strong>Les cas voisins.</strong> La force ne change jamais : c'est le poids, donc \(\vec a=\vec g\), avec \(a_x=0\) et \(a_y=-g\). Seuls changent le départ et la question posée.")
    + cas("Tir horizontal depuis une hauteur", figure("proj-hauteur", alt="Un objet lancé horizontalement de A, à la hauteur h, touche le sol en I."), r"La durée de la chute, le point d'impact, la vitesse au sol.", r"La même chaîne, avec \(\alpha=0\) et une position de départ \(y_0=h\).", r"\[x=v_0t\qquad y=-\tfrac12gt^2+h\qquad y=-\frac{g}{2v_0^2}\,x^2+h\]<p>Durée : \(t=\sqrt{\dfrac{2h}{g}}\). Elle ne dépend pas de \(v_0\).</p>", r"Croire que l'objet lancé plus vite met plus de temps à tomber. Il va plus loin, dans le <strong>même temps</strong>.", p(r"<strong>Accélération.</strong> TCI : \(\vec P=m\vec a\), donc \(\vec a=\vec g\) : \(a_x=0\) et \(a_y=-g\).",
              r"<strong>Vitesse.</strong> Primitive : \(v_x=C_1\) et \(v_y=-gt+C_2\). Au départ, \(\vec v_0\) est horizontale : \(C_1=v_0\) et \(C_2=0\).",
              r"<strong>Position.</strong> Primitive : \(x=v_0t+C_3\) et \(y=-\frac12gt^2+C_4\). Au départ, l'objet est en \(A\,(0\,;\,h)\) : \(C_3=0\) et <strong>\(C_4=h\)</strong>.",
              r"<u>\(x=v_0t\)</u> et <u>\(y=-\frac12gt^2+h\)</u>.",
              r"<strong>Durée de chute</strong> : au sol, \(y=0\), donc <u>\(t=\sqrt{\dfrac{2h}{g}}\)</u>. <strong>Point d'impact</strong> : <u>\(x_I=v_0\sqrt{\dfrac{2h}{g}}\)</u>.",
              r"<strong>Vitesse au sol, façon 1</strong> : \(v=\sqrt{v_x^2+v_y^2}\), avec \(v_x=v_0\) et \(v_y=-gt\). <strong>Façon 2 (TEC)</strong> : "
              r"\(\frac12mv^2-\frac12mv_0^2=mgh\), donc <u>\(v=\sqrt{v_0^2+2gh}\)</u>.",
              r"<strong>Application numérique</strong>, \(h=20\ \mathrm m\), \(v_0=15\ms\) : \(t=\sqrt4\), <u>\(t=2\ \mathrm s\)</u> ; \(x_I=15\times2\), <u>\(x_I=30\ \mathrm m\)</u> ; "
              r"\(v=\sqrt{225+400}\), <u>\(v=25\ms\)</u>."))
    + cas("Obstacle et cible", figure("proj-but", alt="Un ballon part de O, passe au-dessus d'un mur à 10 m, et arrive au but à 35 m."), r"L'objet passe-t-il ? Touche-t-il ?", r"L'équation de la trajectoire : je remplace \(x\) par la position de l'obstacle.", r"<p>\(y(x_{\text{mur}})\gt h_{\text{mur}}\) : il passe au-dessus.</p><p>\(0\leq y(x_{\text{but}})\leq h_{\text{but}}\) : il entre.</p>", r"Répondre « oui » avec un nombre seul. Il faut écrire la <strong>comparaison</strong>, puis la phrase de conclusion.", p(r"Le ballon du tir oblique (\(v_0=20\ms\)). Un mur de \(2\ \mathrm m\) est à \(10\ \mathrm m\), le but de \(2{,}44\ \mathrm m\) de haut est à "
              r"\(35\ \mathrm m\).", r"<strong>L'expression.</strong> Au-dessus d'un obstacle placé à la distance \(d\) : <u>\(y(d)=-\dfrac{g\,d^2}{2v_0^2\cos^2\alpha}+d\tan\alpha\)</u>. Ici, \(\dfrac{g}{2v_0^2\cos^2\alpha}=\dfrac{5}{256}\) et \(\tan\alpha=0{,}75\).", r"<strong>Mur</strong> : \(y(10)=-\dfrac{5}{256}\times100+7{,}5\approx5{,}5\ \mathrm m\gt2\ \mathrm m\). <u>Il passe.</u>",
              r"<strong>But</strong> : \(y(35)=-\dfrac{5}{256}\times1225+26{,}25\approx2{,}3\ \mathrm m\lt2{,}44\ \mathrm m\). <u>Il entre, juste sous la "
              r"barre</u> (si le gardien ne l'arrête pas)."))
    + volet("Pour aller plus loin (facultatif) : la rencontre de deux mobiles", cas("La rencontre de deux mobiles", figure("proj-rencontre", alt="Un projectile lancé de O en visant une cible C qui tombe au même instant ; ils se rencontrent en M."), r"Se rencontrent-ils ? Où et quand ?", r"Les équations horaires des <strong>deux</strong> mobiles, dans le même repère et avec la même origine des dates.", r"<p>Rencontre : \(x_1=x_2\) <strong>et</strong> \(y_1=y_2\) <strong>à la même date</strong>.</p>", r"Chercher le croisement des trajectoires. Deux trajectoires peuvent se couper sans que les mobiles y soient en même temps.", p(r"Une cible \(C\) est à \(D=20\ \mathrm m\) de distance et \(H=15\ \mathrm m\) de hauteur. On tire de \(O\) <strong>en la visant</strong>, à "
              r"\(20\ms\). La cible tombe sans vitesse à l'instant du tir.",
              r"On vise \(C\) : \(\tan\alpha=\dfrac HD=\dfrac{15}{20}=0{,}75\), donc \(\cos\alpha=0{,}8\) et \(\sin\alpha=0{,}6\).",
              r"Projectile : \(x_1=v_0\cos\alpha\;t\), \(y_1=-\frac12gt^2+v_0\sin\alpha\;t\). Cible : \(x_2=D\), \(y_2=-\frac12gt^2+H\).",
              r"\(x_1=x_2\) : <u>\(t=\dfrac{D}{v_0\cos\alpha}\)</u>. À cette date, \(v_0\sin\alpha\;t=D\tan\alpha=H\), donc <u>\(y_1=y_2\)</u> : ils se rencontrent toujours.",
              r"Application numérique : \(t=\dfrac{20}{16}=1{,}25\ \mathrm s\) et \(y=-7{,}8+15\) : <u>ils se rencontrent à \(7{,}2\ \mathrm m\) du sol</u>.",
              r"Ce n'est pas un hasard : le projectile et la cible « tombent » tous les deux de \(\frac12gt^2\).")))
    + volet("Pour aller plus loin (facultatif) : tirer au-dessus d'un plan incliné", cas("Tir au-dessus d'un plan incliné", figure("proj-plan", alt="Un projectile lancé de O au-dessus d'un plan qui descend avec l'angle bêta touche le plan en I."), r"Le point \(I\) où l'objet touche la pente.", r"La trajectoire <strong>et</strong> l'équation de la droite du plan. \(I\) est sur les deux.", r"<p>Plan qui descend : \(y=-x\tan\beta\). Plan qui monte : \(y=+x\tan\beta\).</p><p>Distance sur la pente : \(OI=\dfrac{x_I}{\cos\beta}\).</p>", r"Écrire \(y=0\) par habitude. Le sol n'est plus horizontal.", p(r"\(v_0=20\ms\), \(\cos\alpha=0{,}8\), \(\sin\alpha=0{,}6\) ; le plan descend avec \(\tan\beta=0{,}5\).",
              r"En \(I\) : \(-\dfrac{g}{2v_0^2\cos^2\alpha}x^2+x\tan\alpha=-x\tan\beta\).", r"On divise par \(x\), qui n'est pas nul en \(I\) : <u>\(x_I=\dfrac{2v_0^2\cos^2\alpha}{g}\,(\tan\alpha+\tan\beta)\)</u> \(=\dfrac{256}{5}\times1{,}25\), "
              r"<u>\(x_I=64\ \mathrm m\)</u>.", r"\(y_I=-x_I\tan\beta=-32\ \mathrm m\). \(OI=\sqrt{x_I^2+y_I^2}\), <u>\(OI\approx71{,}6\ \mathrm m\)</u>."))),

    # 3. Avec un guide
    p(r"Le lancer du poids : un départ en hauteur <strong>et</strong> incliné. C'est le cas le plus complet.")
    + guide_court(p(r"Un lanceur lâche le boulet au point \(A\), à \(h=2{,}25\ \mathrm m\) du sol, avec une vitesse \(v_0=10\ms\) inclinée de \(\alpha\) au-dessus de "
              r"l'horizontale (\(\cos\alpha=0{,}8\), \(\sin\alpha=0{,}6\)). L'origine \(O\) est au sol, à la verticale de \(A\) ; \((Oy)\) est vers le haut. "
              r"On néglige l'air. \(g=10\mss\)."), [(r"Fais le bilan des forces et donne le vecteur accélération.", p(r"Le lanceur ne touche plus le boulet."),
              p(r"Système : le boulet. Référentiel terrestre supposé galiléen. Une seule force : \(\vec P=m\vec g\). TCI : \(m\vec g=m\vec a\), donc "
                r"<u>\(\vec a=\vec g\)</u> : \(a_x=0\), \(a_y=-10\mss\).")),
             (r"Établis les équations horaires.", p(r"Primitives. Au départ : \(\vec v_0\,(8\,;\,6)\) et \(A\,(0\,;\,2{,}25)\)."),
              p(r"Vitesse : \(v_x=C_1\) et \(v_y=-gt+C_2\). À \(t=0\), \(\vec v=\vec v_0\) : \(C_1=v_0\cos\alpha\), \(C_2=v_0\sin\alpha\).",
                r"Position : \(x=v_0\cos\alpha\;t+C_3\) et \(y=-\frac12gt^2+v_0\sin\alpha\;t+C_4\). À \(t=0\), le boulet est en \(A\) : \(C_3=0\), \(C_4=h\).",
                r"<u>\(x=v_0\cos\alpha\;t\)</u> et <u>\(y=-\frac12gt^2+v_0\sin\alpha\;t+h\)</u>. Avec les nombres : \(x=8t\) et \(y=-5t^2+6t+2{,}25\).")),
             (r"Déduis-en l'équation de la trajectoire et sa nature.", p(r"Tire \(t\) de \(x\), puis remplace-le dans \(y\)."),
              p(r"\(t=\dfrac{x}{v_0\cos\alpha}\), donc <u>\(y=-\dfrac{g}{2v_0^2\cos^2\alpha}x^2+x\tan\alpha+h\)</u>. Avec les nombres : \(y=-\dfrac{5}{64}x^2+0{,}75\,x+2{,}25\). C'est un <u>arc de parabole</u>.")),
             (r"Quelle hauteur maximale le boulet atteint-il ?", p(r"\(v_y=0\) au sommet. Compte depuis le sol."),
              p(r"\(t_S=\dfrac{v_0\sin\alpha}{g}\), donc <u>\(y_S=h+\dfrac{v_0^2\sin^2\alpha}{2g}\)</u>. Application numérique : \(y_S=2{,}25+\dfrac{36}{20}\), <u>\(y_S=4{,}05\ \mathrm m\)</u>.")),
             (r"À quelle date et à quelle distance touche-t-il le sol ?", p(r"\(y=0\) : une équation du second degré en \(t\). Garde la solution positive."),
              p(r"\(-5t^2+6t+2{,}25=0\) : \(\Delta=36+45=81\), \(t=\dfrac{6+9}{10}\), <u>\(t=1{,}5\ \mathrm s\)</u> (l'autre solution, \(-0{,}3\), est avant le "
                r"lancer). \(x=8\times1{,}5\), <u>\(12\ \mathrm m\)</u>.")),
             (r"Calcule sa vitesse au sol, de deux façons, et l'angle du vecteur vitesse avec l'horizontale.", p(r"Composantes à \(t=1{,}5\ \mathrm s\), puis TEC."),
              p(r"\(v=\sqrt{v_x^2+v_y^2}\), avec \(v_x=8\) et \(v_y=-9\) : \(v=\sqrt{64+81}\), <u>\(v\approx12\ms\)</u>. TEC : \(v^2=v_0^2+2gh=100+45=145\). C'est pareil.",
                r"\(\tan\theta=\dfrac{|v_y|}{v_x}=\dfrac98\), <u>\(\theta\approx48^\circ\)</u> sous l'horizontale."))], garde=3, sujet='le lancer du poids'),

    # 4. Seul
    exercice(1, "★★", p(r"<strong>Le lancer franc.</strong> Une joueuse lance le ballon à \(2\ \mathrm m\) du sol, avec un angle de \(45^\circ\). Le panier est à \(3\ \mathrm m\) du "
                 r"sol, à \(4\ \mathrm m\) devant elle. \(g=10\mss\).", r"a) Écris l'équation de la trajectoire, en gardant \(v_0\).",
                 r"b) Calcule \(v_0\) pour que le ballon passe par le panier.", r"c) Une défenseuse est à \(1\ \mathrm m\) devant elle, bras levés à \(2{,}7\ \mathrm m\). Touche-t-elle "
                 r"le ballon ?", r"d) Vérifie que le ballon redescend quand il arrive au panier."), p(r"À \(45^\circ\), \(\tan\alpha=1\) et \(2\cos^2\alpha=1\). Origine au sol, sous le ballon."), p(r"a) \(y=-\dfrac{g}{2v_0^2\cos^2\alpha}x^2+x\tan\alpha+h\), soit <u>\(y=-\dfrac{g}{v_0^2}x^2+x+h\)</u>, avec \(h=2\ \mathrm m\).", r"b) Au panier, \(x=D\) et \(y=H\) : \(H=-\dfrac{gD^2}{v_0^2}+D+h\), donc <u>\(v_0=\sqrt{\dfrac{gD^2}{D+h-H}}\)</u> \(=\sqrt{\dfrac{160}{3}}\), <u>\(v_0\approx7{,}3\ms\)</u>.",
                 r"c) \(y(1)=-\dfrac{10}{53{,}3}+3\approx2{,}81\ \mathrm m\gt2{,}7\ \mathrm m\) : <u>non</u>, il passe à \(11\ \mathrm{cm}\) au-dessus.",
                 r"d) Sommet : \(x_S=\dfrac{v_0^2}{2g}\approx2{,}7\ \mathrm m\lt4\ \mathrm m\). <u>Il redescend bien.</u>"))
    + exercice(2, "★★★ type bac", p(r"<strong>Le tremplin.</strong> Un solide de masse \(m=1\ \mathrm{kg}\) part sans vitesse de \(A\), à la hauteur \(H=5\ \mathrm m\). Il glisse sans frottement "
                 r"jusqu'en \(B\), sur l'horizontale \(BC\), puis monte un tremplin \(CO\) incliné de \(\alpha=30^\circ\). Il quitte le tremplin en \(O\), à la hauteur "
                 r"\(h=1{,}8\ \mathrm m\), et retombe en \(I\) sur le sol horizontal. On néglige tout frottement. \(g=10\mss\).")
               + figure("proj-bac", alt="Une piste descend de A à B, continue à l'horizontale jusqu'en C, monte un tremplin jusqu'en O, puis le solide vole jusqu'en I.")
               + p(r"1. Calcule la vitesse en \(B\), puis en \(O\).", r"2. Dans le repère d'origine \(O\) (axe \((Ox)\) horizontal, \((Oy)\) vers le haut), établis les équations "
                   r"horaires du mouvement après \(O\).", r"3. Établis l'équation de la trajectoire.", r"4. Calcule la hauteur maximale atteinte, comptée depuis le sol.",
                   r"5. Calcule les coordonnées de \(I\) et la durée du vol.", r"6. Calcule la vitesse en \(I\) sans utiliser les équations horaires. Commente."), p(r"Deux morceaux : le TEC sur la piste, puis la chaîne du projectile. En \(I\), \(y=-1{,}8\ \mathrm m\)."), p(r"1. TEC de \(A\) à \(B\) (seul \(\vec P\) travaille) : \(v_B=\sqrt{2gH}\), <u>\(v_B=10\ms\)</u>. De \(A\) à \(O\) : \(v_O=\sqrt{2g(H-h)}=\sqrt{64}\), "
                 r"<u>\(v_O=8\ms\)</u>.",
                 r"2. TCI : \(\vec a=\vec g\). \(v_x=v_O\cos\alpha\) ; \(v_y=-gt+v_O\sin\alpha\) (à \(t=0\), \(\vec v=\vec v_O\)). Départ en \(O\) : <u>\(x=v_O\cos\alpha\;t\)</u> et <u>\(y=-\frac12gt^2+v_O\sin\alpha\;t\)</u>. Avec les nombres : \(x=6{,}93\,t\) et \(y=-5t^2+4t\).",
                 r"3. \(t=\dfrac{x}{v_O\cos\alpha}\) : \(y=-\dfrac{g}{2v_O^2\cos^2\alpha}x^2+x\tan\alpha\), soit <u>\(y\approx-0{,}104\,x^2+0{,}577\,x\)</u>.",
                 r"4. \(v_y=0\) pour \(t=\dfrac{v_O\sin\alpha}{g}\), donc \(y_S=\dfrac{v_O^2\sin^2\alpha}{2g}=0{,}8\ \mathrm m\) au-dessus de \(O\). Du sol : <u>\(h+y_S\)</u>, soit <u>\(2{,}6\ \mathrm m\) du sol</u>.",
                 r"5. \(-\frac12gt^2+v_O\sin\alpha\;t=-h\), soit \(-5t^2+4t=-1{,}8\) : \(\Delta=16+36=52\), \(t=\dfrac{4+\sqrt{52}}{10}\), <u>\(t\approx1{,}12\ \mathrm s\)</u>. "
                 r"\(x_I=6{,}93\times1{,}12\), <u>\(I\,(7{,}8\ \mathrm m\,;\,-1{,}8\ \mathrm m)\)</u>.",
                 r"6. TEC de \(A\) à \(I\) : \(v_I=\sqrt{2gH}\), <u>\(v_I=10\ms\)</u>. C'est la même qu'en \(B\) : même hauteur, pas de frottement, donc même énergie."), p(r"Le sol n'est pas à \(y=0\) ici, car l'origine est en \(O\). C'est l'erreur de signe classique de cette question."))
    + en_plus('le colis (★)', p(r"<strong>Le colis.</strong> Un avion vole horizontalement à \(100\ms\), à \(500\ \mathrm m\) du sol. Il lâche un colis de secours. On néglige l'air, "
               r"\(g=10\mss\).", r"a) Quelle est la vitesse du colis juste au moment où on le lâche ?", r"b) Combien de temps tombe-t-il ?",
               r"c) À quelle distance du village, comptée à l'horizontale, faut-il le lâcher pour qu'il y tombe ?", r"d) Où est l'avion quand le colis touche le sol ?"), p(r"« Lâcher » ne veut pas dire « sans vitesse » : le colis allait à la vitesse de l'avion."), p(r"a) <u>\(100\ms\), horizontale</u> : celle de l'avion.", r"b) \(h=\frac12gt^2\), donc <u>\(t=\sqrt{\dfrac{2h}{g}}\)</u>, <u>\(t=10\ \mathrm s\)</u>.", r"c) <u>\(x=v_0t\)</u> \(=100\times10\), <u>\(1000\ \mathrm m\) avant</u>.",
               r"d) L'avion a aussi avancé de \(1000\ \mathrm m\) : <u>il est juste au-dessus du colis</u>."))
    + en_plus('deux angles pour une même portée (★★)', p(r"<strong>Deux angles pour une même portée.</strong> On lance une balle du sol à \(v_0=20\ms\). On veut qu'elle retombe au sol à \(34{,}6\ \mathrm m\) "
                 r"(\(20\sqrt3\ \mathrm m\)). \(g=10\mss\).", r"a) Quels angles de tir conviennent ?", r"b) Calcule la flèche et la durée pour chacun.",
                 r"c) Quelle est la portée maximale avec cette vitesse ?"), p(r"\(\sin2\alpha=\dfrac{g\,OI}{v_0^2}\). Entre \(0\) et \(180^\circ\), deux angles ont le même sinus."), p(r"a) \(OI=\dfrac{v_0^2\sin2\alpha}{g}\), donc <u>\(\sin2\alpha=\dfrac{g\,OI}{v_0^2}\)</u> \(=\dfrac{346}{400}=0{,}866\), donc \(2\alpha=60^\circ\) ou \(120^\circ\) : <u>\(\alpha=30^\circ\) ou \(60^\circ\)</u>.",
                 r"b) \(H=\dfrac{v_0^2\sin^2\alpha}{2g}\) : <u>\(5\ \mathrm m\)</u> pour \(30^\circ\), <u>\(15\ \mathrm m\)</u> pour \(60^\circ\). Durée \(\dfrac{2v_0\sin\alpha}{g}\) : "
                 r"<u>\(2\ \mathrm s\)</u> et <u>\(3{,}5\ \mathrm s\)</u>.", r"c) \(\alpha=45^\circ\) : <u>\(OI_{\max}=\dfrac{v_0^2}{g}\)</u> \(=\dfrac{400}{10}\), <u>\(40\ \mathrm m\)</u>.")),

    qcm("sortie", [
        (r"Au sommet de la trajectoire d'un tir oblique, la vitesse est :", [r"nulle", r"horizontale et non nulle", r"verticale"], 1, r"Il reste \(v_x=v_0\cos\alpha\)."),
        (r"On lâche une bille, et on en lance une autre à l'horizontale, de la même hauteur, au même instant. Laquelle touche le sol en premier ?",
         [r"les deux en même temps", r"celle qu'on lâche", r"celle qu'on lance"], 0, r"Le mouvement vertical est le même."),
        (r"Pour savoir si un ballon passe au-dessus d'un mur placé à \(x=10\ \mathrm m\), on calcule :", [r"la flèche", r"la portée", r"\(y(10)\)"], 2, r"Puis on compare à la "
         r"hauteur du mur."),
        (r"L'accélération d'un projectile, sans frottement, est :", [r"\(\vec g\) pendant tout le vol", r"nulle au sommet", r"tangente à la trajectoire"], 0, r"Le poids est la seule "
         r"force, du début à la fin."),
        (r"Avec la même vitesse de lancement, un tir à \(20^\circ\) a la même portée qu'un tir à :", [r"\(40^\circ\)", r"\(70^\circ\)", r"\(160^\circ\)"], 1, r"\(20+70=90\)."),
    ]),
    a_retenir([
        r"Une seule force, le poids : \(\vec a=\vec g\).", r"La chaîne : \(\vec a\) → \(\vec v\) → position → trajectoire.",
        r"\((Ox)\) : vitesse constante. \((Oy)\) : uniformément varié.", r"Sommet : \(v_y=0\). Chute : \(y=\) hauteur du sol. Obstacle : je calcule \(y\) et je compare.",
        r"Rencontre : même position <strong>à la même date</strong>.", r"Vitesse en un point : le TEC est le plus rapide.",
    ]),
)

# ---------------------------------------------------------------- Particule dans un champ électrique
CORPS["particule-e"] = etape(
    qcm("entree", [
        (r"Entre deux plaques parallèles distantes de \(d\), sous la tension \(U\), le champ électrique vaut :", [r"\(Ud\)", r"\(\dfrac Ud\)", r"\(\dfrac dU\)"], 1,
         r"En \(\mathrm{V\cdot m^{-1}}\)."),
        (r"Le champ \(\vec E\) entre deux plaques est dirigé :", [r"de la plaque \(-\) vers la plaque \(+\)", r"de la plaque \(+\) vers la plaque \(-\)"], 1, r"\(\vec E\) va vers les potentiels décroissants."),
        (r"Un électron est placé dans un champ \(\vec E\). La force qu'il subit est :", [r"dans le sens de \(\vec E\)", r"perpendiculaire à \(\vec E\)", r"opposée à \(\vec E\)"], 2,
         r"\(\vec F=q\vec E\) avec \(q\lt0\)."),
    ]),

    # 1. Comprendre
    r"""<h4>Un électron dans un vieil écran</h4>
<p>On accélère un électron, on le dévie entre deux plaques, et il frappe l'écran. <strong>À quelle vitesse ? Où ?</strong></p>
<p>Accélérer, c'est un mouvement rectiligne. Dévier, c'est un tir horizontal. Après les plaques, c'est une ligne droite. Tu connais déjà les trois.</p>
"""
    + video("dyn-champ-e.mp4", "L'électron : accélérer, dévier, arriver sur l'écran", "5 min 09")
    + r"""<h4>Une seule nouveauté : la force électrique</h4>"""
    + retenir(corps=r"\[\vec F=q\vec E\qquad E=\frac Ud\]\[W_{AB}(\vec F)=q\,(V_A-V_B)\]"
              r"<p>\(q\gt0\) : \(\vec F\) dans le sens de \(\vec E\). \(q\lt0\) : sens opposé.</p>"
              r"<p>En pratique : la particule est attirée par la plaque de <strong>signe contraire</strong>.</p>", label="La force électrique")
    + p(r"<strong>Et le poids ?</strong> Pour un électron, \(mg\approx9\times10^{-30}\ \mathrm N\). Avec \(E=5000\ \mathrm{V\cdot m^{-1}}\), "
        r"\(F=8\times10^{-16}\ \mathrm N\) : presque cent mille milliards de fois plus. On néglige le poids, et on l'écrit sur la copie.")
    + r"""<h4>Le projectile et la particule : la même histoire</h4>"""
    + tableau(["", "Projectile", "Particule"],
              [["La force", r"\(m\vec g\), constante", r"\(q\vec E\), constante"], ["L'accélération", r"\(g\)", r"\(\dfrac{|q|E}{m}\)"],
               ["La trajectoire", "parabole", r"parabole <strong>entre les plaques</strong>, droite après"]])
    + r"""<h4>Que me demande-t-on, et quel outil je prends ?</h4>"""
    + tableau(["La question", "L'outil"],
              [["La vitesse après une tension \\(U_0\\)", "<strong>TEC</strong> : \\(\\frac12mv^2=|q|U_0\\)"], ["La trajectoire entre les plaques", "<strong>TCI</strong>, puis la chaîne"],
               ["« Sort-elle sans toucher les plaques ? »", "Je calcule \\(y_S\\) et je compare à \\(\\frac d2\\)"], ["Le point sur l'écran", "Après \\(S\\), plus de force : <strong>ligne droite</strong>"]])
    + modele("Accélérer : \\(\\vec E\\) parallèle à la vitesse", figure("part-accel", alt="Un canon à électrons : l'électron part de la plaque A négative et va vers la plaque B positive.",
                 legende=r"L'électron est attiré par la plaque \(+\). Le champ \(\vec E\) est dans l'autre sens."), r"La vitesse \(v_0\) à la sortie.", r"Le TEC. La force est constante et le trajet rectiligne.", r"\[\frac12mv_0^2=|q|\,U_0\qquad v_0=\sqrt{\frac{2|q|U_0}{m}}\]<p>La distance entre les plaques n'intervient pas.</p>", r"Se tromper de signe dans \(q(V_A-V_B)\). Pour un électron qui accélère de \(A\) vers \(B\), \(V_B\gt V_A\) : \(-e\,(V_A-V_B)=e\,U_0\), positif.", p(r"Électron, \(U_0=1000\ \mathrm V\). \(e=1{,}6\times10^{-19}\ \mathrm C\), \(m=9{,}1\times10^{-31}\ \mathrm{kg}\).",
            r"TEC de \(A\) à \(B\) : \(\frac12mv_0^2-0=W(\vec F)=eU_0\) (il part presque sans vitesse, et on néglige le poids). Donc <u>\(v_0=\sqrt{\dfrac{2eU_0}{m}}\)</u>.",
            r"\(v_0=\sqrt{\dfrac{2\times1{,}6\times10^{-19}\times1000}{9{,}1\times10^{-31}}}\), <u>\(v_0\approx1{,}9\times10^7\ms\)</u>."), volet("L'autre façon : le TCI",
                p(r"\(ma=eE=\dfrac{eU_0}{d}\), donc \(a=\dfrac{eU_0}{md}\), constante. \(v_0^2-0=2a\,d=\dfrac{2eU_0}{m}\). On retrouve le résultat, et on voit "
                  r"\(d\) se simplifier.", r"Le TCI est utile si on demande la <strong>durée</strong> : \(t=\dfrac{v_0}{a}\)."))),

    # 2. Les cas voisins
    p(r"<strong>Les cas voisins.</strong> À chaque morceau, la même question : <strong>où est la force ?</strong> Dans le sens du mouvement, en travers, ou plus de force du tout.")
    + cas("Dévier : \\(\\vec E\\) perpendiculaire à la vitesse", figure("part-deviation", alt="Un électron entre en O à mi-distance de deux plaques horizontales, est dévié vers la plaque positive, sort en S, puis va en ligne "
                   "droite jusqu'au point I de l'écran.", legende=r"Il entre en \(O\), à égale distance des plaques."), r"La trajectoire, le point de sortie \(S\), l'angle de déviation \(\alpha\).", r"TCI, puis la chaîne. \((Oy)\) dans le sens de \(\vec F\).", r"\[y=\frac{|q|U}{2md\,v_0^2}\,x^2\]<p>Sortie, en \(x=\ell\) : \(y_S=\dfrac{|q|U\ell^2}{2mdv_0^2}\) et \(\tan\alpha=\dfrac{|q|U\ell}{mdv_0^2}\).</p>"
            r"<p>Elle sort si \(y_S\lt\dfrac d2\).</p>", r"Comparer \(y_S\) à \(d\). La particule entre au milieu : elle n'a que \(\dfrac d2\) devant elle.", p(r"\(v_0=2{,}0\times10^7\ms\), \(U=100\ \mathrm V\), \(d=2\ \mathrm{cm}\), \(\ell=4\ \mathrm{cm}\).",
              r"TCI : \(-e\vec E=m\vec a\). Sur \((Ox)\) : \(a_x=0\). Sur \((Oy)\) : \(a_y=\dfrac{eE}{m}=\dfrac{eU}{md}\).",
              r"<strong>Vitesse.</strong> Primitive : \(v_x=C_1\), \(v_y=a_yt+C_2\). À \(t=0\), \(\vec v_0\) est toute sur \((Ox)\) : \(C_1=v_0\), \(C_2=0\).",
              r"<strong>Position.</strong> Primitive : \(x=v_0t+C_3\), \(y=\frac12a_yt^2+C_4\). Elle entre en \(O\) : \(C_3=C_4=0\). Donc <u>\(x=v_0t\)</u> et <u>\(y=\frac12a_yt^2\)</u>.",
              r"<strong>Trajectoire.</strong> \(t=\dfrac{x}{v_0}\), donc <u>\(y=\dfrac{eU}{2mdv_0^2}x^2\)</u> : arc de parabole.",
              r"<strong>Sortie</strong>, en \(x=\ell\) : <u>\(y_S=\dfrac{eU\ell^2}{2mdv_0^2}\)</u>. Application numérique : \(a_y\approx8{,}8\times10^{14}\mss\), <u>\(y_S\approx1{,}8\ \mathrm{mm}\)</u>. C'est moins que "
              r"\(\dfrac d2=10\ \mathrm{mm}\) : <u>il sort</u>.",
              r"\(\tan\alpha=\dfrac{v_y}{v_x}=\dfrac{a_y\ell}{v_0^2}\approx0{,}088\), <u>\(\alpha\approx5^\circ\)</u>."), volet("La plus grande tension possible",
                  p(r"À la limite, \(y_S=\dfrac d2\) : \(\dfrac{|q|U\ell^2}{2mdv_0^2}=\dfrac d2\), donc \(U_{\max}=\dfrac{md^2v_0^2}{|q|\ell^2}\).",
                    r"Ici : \(U_{\max}\approx570\ \mathrm V\).")))
    + cas("Le point d'impact sur l'écran", figure("part-deviation", alt="Après S, la trajectoire est une droite qui semble venir du milieu C des plaques."), r"La déviation \(Y\) sur l'écran.", r"Principe de l'inertie après \(S\) : plus de champ, plus de force, donc mouvement rectiligne uniforme.", r"<p>La droite \(SI\) prolongée passe par le milieu \(C\) des plaques :</p>\[Y=L\tan\alpha=\frac{|q|U\ell L}{mdv_0^2}\]<p>\(L\) est la distance de \(C\) à l'écran.</p>", r"Continuer la parabole après la sortie. Et vérifier d'où part \(L\) : du milieu \(C\), ou du bord des plaques ?", p(r"Même électron, écran à \(L=20\ \mathrm{cm}\) de \(C\).", r"<u>\(Y=L\tan\alpha\)</u> \(=0{,}20\times0{,}088\), <u>\(Y\approx1{,}8\ \mathrm{cm}\)</u>.",
              r"\(Y\) est proportionnelle à \(U\) : c'est ce qui permet de mesurer une tension avec un oscilloscope."), volet("Pourquoi la droite passe-t-elle par \\(C\\) ?",
                  p(r"En \(S\), la tangente a pour pente \(\tan\alpha=\dfrac{|q|U\ell}{mdv_0^2}\). Or \(y_S=\dfrac{|q|U\ell^2}{2mdv_0^2}=\dfrac\ell2\tan\alpha\).",
                    r"Donc, en reculant de \(\dfrac\ell2\) depuis \(S\), la tangente descend exactement de \(y_S\) : elle coupe l'axe en \(x=\dfrac\ell2\), le milieu \(C\).")))
    + volet("Pour aller plus loin (facultatif) : entrer de travers", cas("Entrer de travers", figure("part-oblique", alt="Un électron entre par la plaque du bas, positive, avec un angle alpha ; il monte, puis retombe sur la même plaque."), r"La hauteur atteinte et le point de retour.", r"La chaîne du projectile, avec \(a=\dfrac{|q|E}{m}\) à la place de \(g\).", r"\[OI=\frac{v_0^2\sin2\alpha}{a}\qquad H=\frac{v_0^2\sin^2\alpha}{2a}\qquad a=\frac{|q|U}{md}\]", r"Oublier de vérifier que \(H\lt d\) : sinon, la particule touche l'autre plaque avant de redescendre.", p(r"Électron, \(v_0=1{,}0\times10^7\ms\), \(\alpha=45^\circ\), \(E=1{,}0\times10^4\ \mathrm{V\cdot m^{-1}}\), plaques distantes de \(3\ \mathrm{cm}\).",
              r"Il entre par la plaque \(+\), qui le rappelle : \(\vec a\) est vers le bas, comme \(\vec g\).",
              r"\(a=\dfrac{eE}{m}\)</p><p>\(=\dfrac{1{,}6\times10^{-19}\times10^4}{9{,}1\times10^{-31}}\approx1{,}76\times10^{15}\mss\).",
              r"\(H=\dfrac{v_0^2\sin^2\alpha}{2a}=\dfrac{10^{14}\times0{,}5}{2\times1{,}76\times10^{15}}\), <u>\(H\approx1{,}4\ \mathrm{cm}\)</u>, moins que \(3\ \mathrm{cm}\) : il redescend. "
              r"\(OI=\dfrac{v_0^2\sin2\alpha}{a}=\dfrac{10^{14}}{1{,}76\times10^{15}}\), <u>\(OI\approx5{,}7\ \mathrm{cm}\)</u>.")))
    + volet("Pour aller plus loin (facultatif) : une petite sphère, dont le poids compte aussi", cas("Une petite sphère : le poids compte aussi", figure("part-sphere", alt="Une petite sphère chargée, au bout d'un fil entre deux plaques verticales, s'écarte de la verticale de l'angle alpha."), r"L'angle \(\alpha\) à l'équilibre, ou le mouvement quand on coupe le fil.", r"Équilibre : \(\vec P+\vec F+\vec T=\vec 0\). Après la coupure : TCI avec \(\vec P\) et \(\vec F\).", r"\[\tan\alpha=\frac{|q|E}{mg}\qquad T=\frac{mg}{\cos\alpha}\]", r"Négliger le poids par habitude. Une sphère de \(2\ \mathrm g\) est énormément plus lourde qu'un électron.", p(r"\(m=2\ \mathrm g\), \(q=10^{-6}\ \mathrm C\), \(E=1{,}5\times10^4\ \mathrm{V\cdot m^{-1}}\), \(g=10\mss\).",
              r"\(P=0{,}020\ \mathrm N\) et \(F=qE=0{,}015\ \mathrm N\).", r"Sur la verticale : \(T\cos\alpha=mg\). Sur l'horizontale : \(T\sin\alpha=qE\). On divise : "
              r"<u>\(\tan\alpha=\dfrac{qE}{mg}\)</u> \(=0{,}75\), <u>\(\alpha\approx37^\circ\)</u>. \(T=\sqrt{P^2+F^2}\), <u>\(T=0{,}025\ \mathrm N\)</u>.",
              r"<strong>On coupe le fil.</strong> \(\vec P+\vec F=m\vec a\) : \(\vec a\) est constante et la sphère part du repos. Elle avance donc <strong>en ligne droite</strong>, dans le "
              r"prolongement du fil, avec \(a=\dfrac{\sqrt{P^2+F^2}}{m}=\dfrac{0{,}025}{0{,}002}\), <u>\(a=12{,}5\mss\)</u>."))),

    # 3. Avec un guide
    p(r"Un tube à électrons complet : accélérer, dévier, arriver sur l'écran.")
    + guide_court(p(r"Des électrons, émis sans vitesse, sont accélérés par une tension \(U_0=1000\ \mathrm V\). Ils entrent en \(O\) avec une vitesse horizontale \(\vec v_0\), au milieu "
              r"de deux plaques horizontales de longueur \(\ell=8\ \mathrm{cm}\), distantes de \(d=3\ \mathrm{cm}\), sous la tension \(U=50\ \mathrm V\). L'écran est à \(L=30\ \mathrm{cm}\) du "
              r"milieu \(C\) des plaques. \(e=1{,}6\times10^{-19}\ \mathrm C\), \(m=9{,}1\times10^{-31}\ \mathrm{kg}\).")
            + figure("part-deviation", alt="Les électrons entrent en O, sortent en S et frappent l'écran en I."), [(r"Calcule la vitesse \(v_0\).", p(r"TEC dans le canon à électrons."), p(r"\(\frac12mv_0^2-0=eU_0\), donc <u>\(v_0=\sqrt{\dfrac{2eU_0}{m}}\)</u>, <u>\(v_0\approx1{,}9\times10^7\ms\)</u>.")),
             (r"Les électrons sont déviés vers le haut. Quel est le signe de la plaque du haut ?", p(r"Sens de \(\vec F\), signe de \(q\), sens de \(\vec E\), signe des plaques."),
              p(r"\(\vec F\) vers le haut ; \(q\lt0\), donc \(\vec E\) vers le bas ; \(\vec E\) va de \(+\) vers \(-\) : <u>la plaque du haut est positive</u>.")),
             (r"Établis l'équation de la trajectoire entre les plaques.", p(r"TCI, puis \(\vec a\) → \(\vec v\) → position."),
              p(r"TCI : \(-e\vec E=m\vec a\), donc \(a_x=0\) et \(a_y=\dfrac{eU}{md}\).",
                r"Primitive : \(v_x=C_1\), \(v_y=\dfrac{eU}{md}t+C_2\). À \(t=0\), \(\vec v=\vec v_0\) : \(C_1=v_0\), \(C_2=0\).",
                r"Primitive : \(x=v_0t+C_3\), \(y=\dfrac{eU}{2md}t^2+C_4\). Départ en \(O\) : \(C_3=C_4=0\).",
                r"\(t=\dfrac{x}{v_0}\), donc <u>\(y=\dfrac{eU}{2mdv_0^2}x^2\)</u>.")),
             (r"Montre que \(y=\dfrac{U}{4dU_0}x^2\). Qu'est-ce que cela a d'étonnant ?", p(r"Remplace \(mv_0^2\) grâce à la question 1."),
              p(r"\(mv_0^2=2eU_0\), donc \(y=\dfrac{eU}{2d\times2eU_0}x^2=\dfrac{U}{4dU_0}x^2\). <u>Ni la charge, ni la masse n'apparaissent</u> : toutes les particules négatives accélérées par "
                r"la même tension suivent la même trajectoire.")),
             (r"Les électrons sortent-ils sans toucher les plaques ? Quelle est la tension \(U\) maximale ?", p(r"\(y_S\) pour \(x=\ell\), à comparer à \(\dfrac d2\)."),
              p(r"<u>\(y_S=\dfrac{U\ell^2}{4dU_0}\)</u> \(=\dfrac{50\times0{,}08^2}{4\times0{,}03\times1000}\), <u>\(y_S\approx2{,}7\ \mathrm{mm}\lt15\ \mathrm{mm}\)</u> : ils sortent. À la limite, "
                r"\(U_{\max}=\dfrac{2d^2U_0}{\ell^2}\), <u>\(U_{\max}\approx281\ \mathrm V\)</u>.")),
             (r"Calcule la déviation \(Y\) sur l'écran.", p(r"Après \(S\), ligne droite, qui semble venir de \(C\)."),
              p(r"\(\tan\alpha=\dfrac{y_S}{\ell/2}=\dfrac{2{,}67}{40}\approx0{,}067\). <u>\(Y=L\tan\alpha\)</u> \(=30\times0{,}067\), <u>\(Y=2{,}0\ \mathrm{cm}\)</u>."))], garde=3, sujet='le tube à électrons'),

    # 4. Seul
    exercice(1, "★★", p(r"<strong>Freiner un électron.</strong> Un électron arrive à \(v_0=1{,}0\times10^7\ms\) dans un champ uniforme \(E=1{,}0\times10^4\ \mathrm{V\cdot m^{-1}}\), parallèle à sa vitesse et "
                 r"<strong>de même sens</strong>. \(e=1{,}6\times10^{-19}\ \mathrm C\), \(m=9{,}1\times10^{-31}\ \mathrm{kg}\).", r"a) Pourquoi est-il freiné ?", r"b) Quelle distance parcourt-il avant de s'arrêter ?",
                 r"c) En combien de temps ? Que fait-il ensuite ?"), p(r"b) TEC. c) TCI, puis \(v=at+v_0\)."), p(r"a) \(\vec F=-e\vec E\) est opposée à \(\vec E\), donc opposée à la vitesse.", r"b) \(0-\frac12mv_0^2=-eE\,x\), donc \(x=\dfrac{mv_0^2}{2eE}\), <u>\(x\approx2{,}8\ \mathrm{cm}\)</u>.",
                 r"c) \(a=-\dfrac{eE}{m}\approx-1{,}76\times10^{15}\mss\). \(t=\dfrac{v_0}{|a|}\), <u>\(t\approx5{,}7\times10^{-9}\ \mathrm s\)</u>. La force existe toujours : <u>il repart en arrière</u>."))
    + exercice(2, "★★★ type bac", p(r"<strong>Un faisceau d'ions magnésium.</strong> Des ions \(\mathrm{Mg^{2+}}\) de masse \(m=4{,}0\times10^{-26}\ \mathrm{kg}\), émis sans vitesse en \(A\), sont accélérés jusqu'en \(B\) par "
                 r"une tension de valeur \(U_0=2000\ \mathrm V\). Ils entrent en \(O\), horizontalement, à égale distance de deux plaques horizontales : \(\ell=10\ \mathrm{cm}\), \(d=4\ \mathrm{cm}\), tension \(U\). Un écran "
                 r"est placé à \(L=50\ \mathrm{cm}\) du centre \(C\) des plaques. \(e=1{,}6\times10^{-19}\ \mathrm C\). On néglige le poids.",
                 r"1. Quel est le signe de \(V_A-V_B\) ? Justifie.", r"2. Exprime la vitesse \(v_0\) en \(O\) en fonction de \(e\), \(U_0\) et \(m\). Calcule-la.",
                 r"3. On veut une déviation vers le haut. Donne le signe des plaques.", r"4. Établis l'équation de la trajectoire entre les plaques, puis montre que \(y=\dfrac{U}{4dU_0}x^2\).",
                 r"5. Établis l'expression de la déviation \(Y\) sur l'écran. Calcule \(U\) pour avoir \(Y=5\ \mathrm{cm}\).", r"6. Vérifie que les ions sortent des plaques sans les toucher. Quelle est la tension maximale ?"), p(r"La charge est \(q=+2e\) : elle est positive, donc \(\vec F\) et \(\vec E\) ont le même sens."), p(r"1. Le travail \(q(V_A-V_B)\) doit être positif, et \(q\gt0\) : <u>\(V_A-V_B\gt0\)</u>.",
                 r"2. TEC : \(\frac12mv_0^2-0=2eU_0\), donc <u>\(v_0=2\sqrt{\dfrac{eU_0}{m}}\)</u> \(=2\sqrt{\dfrac{3{,}2\times10^{-16}}{4{,}0\times10^{-26}}}\), <u>\(v_0\approx1{,}8\times10^5\ms\)</u>.",
                 r"3. \(\vec F\) vers le haut, \(q\gt0\), donc \(\vec E\) vers le haut : <u>plaque du bas positive, plaque du haut négative</u>.",
                 r"4. TCI : \(2e\vec E=m\vec a\). \(a_x=0\), \(a_y=\dfrac{2eU}{md}\). Primitives, avec \(\vec v=\vec v_0\) et départ en \(O\) à \(t=0\) : \(v_x=v_0\), \(v_y=a_yt\), puis \(x=v_0t\), \(y=\frac12a_yt^2\). On chasse \(t\) : \(y=\dfrac{eU}{mdv_0^2}x^2\). Avec \(mv_0^2=4eU_0\) : <u>\(y=\dfrac{U}{4dU_0}x^2\)</u>.",
                 r"5. \(\tan\alpha=\left(\dfrac{dy}{dx}\right)_{x=\ell}=\dfrac{U\ell}{2dU_0}\). Après \(S\), aucune force : la droite passe par \(C\), et <u>\(Y=L\tan\alpha=\dfrac{U\ell L}{2dU_0}\)</u>. "
                 r"\(U=\dfrac{2dU_0Y}{\ell L}=\dfrac{2\times0{,}04\times2000\times0{,}05}{0{,}10\times0{,}50}\), <u>\(U=160\ \mathrm V\)</u>.",
                 r"6. \(y_S=\dfrac{U\ell^2}{4dU_0}=\dfrac{160\times0{,}10^2}{4\times0{,}04\times2000}=5\ \mathrm{mm}\), moins que \(\dfrac d2=20\ \mathrm{mm}\) : <u>ils sortent</u>. \(U_{\max}=\dfrac{2d^2U_0}{\ell^2}\), <u>\(U_{\max}=640\ \mathrm V\)</u>."), p(r"Avec \(\mathrm{Mg^{2+}}\), n'oublie pas le facteur 2 de la charge. Il disparaît à la question 4, et c'est normal."))
    + en_plus("proton et noyau d'hélium (★)", p(r"<strong>Proton et noyau d'hélium.</strong> On accélère, sans vitesse de départ et sous la même tension \(U=500\ \mathrm V\), un proton (\(q=e\), \(m=1{,}67\times10^{-27}\ \mathrm{kg}\)) "
               r"et un noyau d'hélium (\(q=2e\), masse \(4m\)). \(e=1{,}6\times10^{-19}\ \mathrm C\).", r"a) Calcule leurs vitesses.", r"b) Lequel a la plus grande énergie cinétique ?"), p(r"\(\frac12mv^2=qU\) pour chacun, avec sa charge et sa masse."), p(r"a) Proton : \(v=\sqrt{\dfrac{2eU}{m}}\), <u>\(3{,}1\times10^5\ms\)</u>. Hélium : \(v=\sqrt{\dfrac{2\times2e\,U}{4m}}\), soit \(\sqrt2\) fois moins, "
               r"<u>\(2{,}2\times10^5\ms\)</u>.", r"b) \(E_c=qU\) : <u>le noyau d'hélium, deux fois plus</u>, car sa charge est double."))
    + en_plus('peut-on trier des isotopes ainsi\xa0? (★★)', p(r"<strong>Peut-on trier des isotopes ainsi ?</strong> Des ions \({}^6\mathrm{Li}^+\) et \({}^7\mathrm{Li}^+\), sans vitesse au départ, sont accélérés par la même tension \(U_0\), puis déviés par les mêmes "
                 r"plaques (tension \(U\), longueur \(\ell\), distance \(d\)).", r"a) Lesquels sortent le plus vite du canon ?", r"b) Exprime \(y_S\) en fonction de \(U\), \(U_0\), \(\ell\) et \(d\).",
                 r"c) Un élève dit : « les plus lourds seront moins déviés, on peut les séparer ». Que lui réponds-tu ?"), p(r"Regarde la question 4 de l'exercice guidé."), p(r"a) \(v_0=\sqrt{\dfrac{2eU_0}{m}}\) : <u>les \({}^6\mathrm{Li}^+\)</u>, plus légers.", r"b) \(y_S=\dfrac{eU\ell^2}{2mdv_0^2}\) et \(mv_0^2=2eU_0\) : <u>\(y_S=\dfrac{U\ell^2}{4dU_0}\)</u>.",
                 r"c) <u>Non</u>. La masse n'apparaît pas : les deux trajectoires sont les mêmes. Les plus lourds résistent davantage à la déviation, mais ils passent aussi plus lentement, donc plus longtemps, entre les "
                 r"plaques. Les deux effets se compensent.")),

    qcm("sortie", [
        (r"Entre deux plaques, un électron entre perpendiculairement à \(\vec E\). Sa trajectoire est :", [r"une droite", r"un arc de parabole", r"un arc de cercle"], 1, r"Force constante, comme le poids."),
        (r"Après la sortie des plaques, la particule :", [r"continue en ligne droite, à vitesse constante", r"continue la parabole", r"ralentit"], 0, r"Plus de force : principe de l'inertie."),
        (r"On double la tension accélératrice \(U_0\). La vitesse est multipliée par :", [r"\(2\)", r"\(4\)", r"\(\sqrt2\)"], 2, r"\(v_0=\sqrt{\dfrac{2eU_0}{m}}\)."),
        (r"Un proton est dévié vers le haut. La plaque du haut est :", [r"négative", r"positive"], 0, r"Il est attiré par le signe contraire."),
        (r"Pour savoir si la particule sort, on compare \(y_S\) à :", [r"\(d\)", r"\(\ell\)", r"\(\dfrac d2\)"], 2, r"Elle est entrée au milieu."),
    ]),
    a_retenir([
        r"\(\vec F=q\vec E\), avec \(E=\dfrac Ud\). La particule va vers la plaque de signe contraire.", r"Accélérer : TEC, \(\frac12mv_0^2=|q|U_0\).",
        r"Dévier : TCI, puis la chaîne du projectile. Parabole \(y=\dfrac{|q|U}{2mdv_0^2}x^2\).", r"Sortie : \(y_S\lt\dfrac d2\). Ensuite, une ligne droite qui semble venir du milieu des plaques.",
        r"Écran : \(Y=L\tan\alpha\).", r"On néglige le poids d'un électron ou d'un ion, pas celui d'une sphère.",
    ]),
)
