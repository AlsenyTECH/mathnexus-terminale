"""Partie 6 · Vers le bac : problèmes enchaînés, puis deux évaluations de deux heures.

Calculs contrôlés par outils/verif_dynamique_suite.py. Sources d'inspiration : bac S2 (2008 à 2025), séries de Wahab Diop, évaluations de
physique-p2-dynamique ; énoncés réécrits.
"""
from moteur.blocs import a_retenir, etape, examen, exercice, qcm, video

from _fiches import en_plus, guide_court, p, tableau, volet
from _figures import figure

CORPS = {}

CORPS["problemes-bac"] = etape(
    qcm("entree", [
        (r"Un pendule heurte une bille, qui tombe de la table. Combien de morceaux dans le problème ?", [r"un", r"deux", r"trois"], 2, r"La descente, le choc, le vol."),
        (r"Entre deux morceaux d'un problème, ce qui passe de l'un à l'autre est :", [r"l'accélération", r"la vitesse", r"la réaction"], 1,
         r"La vitesse à la fin d'un morceau est celle du début du suivant."),
        (r"Un solide quitte une piste en \(D\). Juste après, son accélération est :", [r"\(\vec g\)", r"la même que juste avant", r"nulle"], 0,
         r"Plus de contact : il ne reste que le poids."),
    ]),

    # 1. Comprendre
    r"""<h4>Un long problème, ce sont des petits</h4>
<p>Un solide descend une pente, glisse, en heurte un autre, et tombe de la table. <strong>Par où commencer ?</strong></p>
<p>Par ne rien calculer. On coupe dès que les forces changent, on choisit un outil par morceau, et la vitesse passe le relais.</p>
"""
    + video("dyn-bac.mp4", 'Un problème complet : couper, choisir, passer le relais', "3 min 07")
    + r"""<h4>La méthode : découper avant de calculer</h4>
<ol>
<li><strong>Je lis tout l'énoncé</strong>, et je refais le schéma en grand.</li>
<li><strong>Je coupe</strong> dès que les forces changent : fin de la pente, début du frottement, choc, départ de la piste, sortie des plaques.</li>
<li><strong>J'écris un outil par morceau</strong>, avec le tableau de choix.</li>
<li><strong>Je passe le relais</strong> : la vitesse de fin devient la vitesse de départ.</li>
<li><strong>Je contrôle</strong> : unité, ordre de grandeur, et bilan d'énergie quand c'est possible.</li>
</ol>
"""
    + figure("outils-choisir",
             alt="Repos ou vitesse constante : principe de l'inertie. Accélération, force ou durée : TCI. Vitesse ou distance sans durée : TEC. "
                 "Sans frottement : énergie mécanique. Choc ou recul : quantité de mouvement.")
    + examen(p(r"Une question te bloque ? Quand l'énoncé dit « montre que \(v=\ldots\) », tu peux <strong>utiliser le résultat donné</strong> pour la "
               r"suite, même sans l'avoir démontré. Écris « on admet que » et avance."), label="Au bac"),

    # 2. Les cas voisins
    p(r"Voici les enchaînements les plus courants. Chaque ligne est un problème que tu sais déjà faire, morceau par morceau.")
    + tableau(["Le problème", "Morceau 1", "Morceau 2", "Morceau 3"],
              [["Pente, piste, saut", "TEC (ou TCI) sur la pente", "Arc : TEC, puis TCI sur \\(\\vec n\\)", "Projectile"],
               ["Pendule, choc, chute", "TEC", "Quantité de mouvement (et énergie si élastique)", "Projectile"],
               ["Canon à électrons, plaques, écran", "TEC", "TCI : parabole", "Ligne droite"],
               ["Fil et poulie, rupture", "TCI par solide", "TCI sans tension", "Descente ou chute"],
               ["Air, puis huile", "Chute libre", "Équation différentielle", "Vitesse limite : mouvement uniforme"]])
    + r"""<h4>Les passages où l'on se trompe</h4>
<ul>
<li><strong>Au choc</strong> : jamais de TEC par-dessus. La vitesse change d'un coup, et la masse aussi si le choc est mou.</li>
<li><strong>À l'entrée d'un arc</strong> : la vitesse ne change pas, mais la réaction, si. Juste avant : \(R_N=mg\). Juste après :
\(R_N=mg+m\dfrac{v^2}{R}\).</li>
<li><strong>Au départ d'une piste</strong> : \(\vec v\) est tangente à la piste. Pour un arc qui monte d'un angle \(\theta\), \(\vec v\) fait l'angle
\(\theta\) avec l'horizontale.</li>
<li><strong>Pour le projectile</strong> : regarde où est l'origine du repère. Le sol n'est pas toujours à \(y=0\).</li>
</ul>
""",

    # 3. Avec un guide
    p(r"<strong>Pente, frottement, arc, saut.</strong> Avant de commencer, découpe : combien de morceaux ? Quel outil pour chacun ?")
    + volet("Vérifier mon découpage",
            p(r"\(AB\) : pente lisse → TEC.", r"\(BC\) : plat rugueux → TEC.", r"\(CD\) : arc lisse → TEC pour la vitesse, TCI sur \(\vec n\) pour la réaction.",
              r"\(DI\) : projectile → TCI et la chaîne. Vitesse en \(I\) → TEC."))
    + guide_court(p(r"Un solide de masse \(m=100\ \mathrm g\) part sans vitesse de \(A\), à \(1{,}8\ \mathrm m\) au-dessus du plan horizontal \(BC\). La pente "
              r"\(AB\) est lisse. Sur \(BC=2\ \mathrm m\) agit un frottement constant \(f\). \(CD\) est un arc lisse de rayon \(R=0{,}5\ \mathrm m\) et "
              r"d'angle \(\theta=60^\circ\). En \(D\), le solide quitte la piste ; il retombe en \(I\) sur le sol, au niveau de \(BC\). \(g=10\mss\).")
            + figure("pb-piste", alt="Pente AB, plat BC avec frottement, arc CD de centre Oméga et d'angle thêta, puis vol jusqu'en I."), [(r"Calcule la vitesse en \(B\).", p(r"TEC ; la réaction ne travaille pas."), p(r"\(\frac12mv_B^2-0=mgh\), donc <u>\(v_B=\sqrt{2gh}\)</u>.</p><p>\(v_B=\sqrt{36}\), <u>\(v_B=6\ms\)</u>.")),
             (r"On mesure \(v_C=5\ms\). Calcule \(f\).", p(r"TEC entre \(B\) et \(C\) ; l'inconnue est \(f\)."),
              p(r"\(\frac12m(v_C^2-v_B^2)=-f\,BC\), donc <u>\(f=\dfrac{m\,(v_B^2-v_C^2)}{2\,BC}\)</u> \(=\dfrac{0{,}1\times11}{4}\), <u>\(f=0{,}275\ \mathrm N\)</u>.")),
             (r"Calcule la réaction normale juste avant \(C\), puis juste après.", p(r"Avant : ligne droite. Après : cercle."),
              p(r"Avant : \(R_N=mg\), <u>\(1\ \mathrm N\)</u>. Après : \(R_N-mg=m\dfrac{v_C^2}R\), donc <u>\(R_N=mg+m\dfrac{v_C^2}R\)</u> \(=1+5\), <u>\(6\ \mathrm N\)</u>.")),
             (r"Calcule la vitesse, puis la réaction, en \(D\).", p(r"\(D\) est à la hauteur \(R(1-\cos\theta)\)."),
              p(r"\(\frac12mv_D^2-\frac12mv_C^2=-mgR(1-\cos\theta)\), donc <u>\(v_D=\sqrt{v_C^2-2gR(1-\cos\theta)}\)</u> \(=\sqrt{25-5}\), <u>\(v_D\approx4{,}5\ms\)</u>. "
                r"<u>\(R_N=mg\cos\theta+m\dfrac{v_D^2}R\)</u> \(=0{,}5+4\), <u>\(R_N=4{,}5\ \mathrm N\)</u>.")),
             (r"Dans le repère d'origine \(D\) (\(x\) horizontal, \(y\) vers le haut), établis l'équation de la trajectoire.",
              p(r"\(\vec v_D\) fait \(60^\circ\) avec l'horizontale."),
              p(r"TCI : \(\vec a=\vec g\). Primitives, avec \(\vec v=\vec v_D\) et départ en \(D\) à \(t=0\) : \(x=v_D\cos\theta\;t\) et \(y=-\frac12gt^2+v_D\sin\theta\;t\).",
                r"On chasse \(t\) : <u>\(y=-\dfrac{g}{2v_D^2\cos^2\theta}x^2+x\tan\theta\)</u>. Avec \(v_D^2\cos^2\theta=5\) : "
                r"<u>\(y=-x^2+1{,}73\,x\)</u>.")),
             (r"Calcule la hauteur maximale au-dessus du sol, l'abscisse de \(I\) et la vitesse en \(I\).",
              p(r"Sommet : \(v_y=0\). En \(I\) : \(y=-0{,}25\ \mathrm m\). Vitesse : TEC depuis \(C\)."),
              p(r"\(y_S=\dfrac{v_D^2\sin^260^\circ}{2g}=0{,}75\ \mathrm m\), soit <u>\(1{,}0\ \mathrm m\) au-dessus du sol</u>.",
                r"\(-x^2+1{,}73x=-0{,}25\) : <u>\(x_I\approx1{,}87\ \mathrm m\)</u>.",
                r"De \(C\) à \(I\), même hauteur et pas de frottement : <u>\(v_I=v_C=5\ms\)</u>."))], garde=4, sujet='ce problème'),

    # 4. Seul
    exercice(1, "★★★ type bac", p(r"<strong>Pendule, choc, chute.</strong> Une boule \(B_1\) (\(m_1=300\ \mathrm g\)) est attachée à un fil de longueur \(L=0{,}8\ \mathrm m\). On "
               r"l'écarte jusqu'à ce que le fil soit horizontal, et on la lâche sans vitesse. Au point le plus bas, elle heurte une bille \(B_2\) "
               r"(\(m_2=100\ \mathrm g\)) immobile au bord d'une table de hauteur \(h=0{,}8\ \mathrm m\). Le choc est parfaitement élastique. \(g=10\mss\).")
             + figure("pb-pendule", alt="Le pendule lâché à l'horizontale heurte la bille B2 posée au bord de la table ; elle tombe en I.")
             + p(r"1. Calcule la vitesse \(v_1\) de \(B_1\) juste avant le choc.", r"2. Calcule la tension du fil à cet instant.",
                 r"3. Établis les expressions des vitesses juste après le choc, puis calcule-les.", r"4. De quel angle le fil s'écarte-t-il ensuite ?",
                 r"5. À quelle distance du pied de la table \(B_2\) touche-t-elle le sol ? Quelle est alors sa vitesse ?",
                 r"6. On recommence avec un choc mou : les deux boules restent collées, et le fil se détache au choc. Où tombent-elles ?"), p(r"Trois morceaux : TEC, choc, projectile horizontal. Question 4 : \(B_1\) seule, avec sa vitesse après le choc."), p(r"1. TEC, \(W(\vec T)=0\) : \(v_1=\sqrt{2gL}\), <u>\(v_1=4\ms\)</u>.",
               r"2. TCI sur \(\vec n\) : <u>\(T=m_1g+m_1\dfrac{v_1^2}L=3m_1g\)</u>, <u>\(T=9\ \mathrm N\)</u>.",
               r"3. Système {\(B_1\) ; \(B_2\)}, pseudo-isolé sur l'axe horizontal : \(m_1(v_1-v_1')=m_2v_2'\) et \(m_1(v_1^2-v_1'^2)=m_2v_2'^2\). On divise "
               r"(\(v_2'\neq0\)) : \(v_1+v_1'=v_2'\). Donc \(v_1'=\dfrac{m_1-m_2}{m_1+m_2}v_1\) et \(v_2'=\dfrac{2m_1}{m_1+m_2}v_1\) : "
               r"<u>\(v_1'=2\ms\) et \(v_2'=6\ms\)</u>.",
               r"4. TEC pour \(B_1\) : \(h'=\dfrac{v_1'^2}{2g}=0{,}2\ \mathrm m=L(1-\cos\beta)\), donc <u>\(\cos\beta=1-\dfrac{v_1'^2}{2gL}\)</u> \(=0{,}75\), <u>\(\beta\approx41^\circ\)</u>.",
               r"5. Tir horizontal, axe vers le bas : \(x=v_2't\) et \(y=\frac12gt^2\). Au sol, \(y=h\) : \(t=\sqrt{\dfrac{2h}{g}}\), donc <u>\(x=v_2'\sqrt{\dfrac{2h}{g}}\)</u> \(=6\times0{,}4\), <u>\(x=2{,}4\ \mathrm m\)</u>. TEC : <u>\(v=\sqrt{v_2'^2+2gh}\)</u> \(=\sqrt{52}\), "
               r"<u>\(v\approx7{,}2\ms\)</u>.",
               r"6. \(m_1v_1=(m_1+m_2)v'\), donc <u>\(v'=\dfrac{m_1v_1}{m_1+m_2}\)</u> \(=3\ms\). La durée de chute ne change pas : \(x=v'\sqrt{\dfrac{2h}{g}}=3\times0{,}4\), <u>\(x=1{,}2\ \mathrm m\)</u>."), p(r"À la question 6, la durée est la même qu'à la question 5 : elle ne dépend que de la hauteur."))
    + exercice(2, "★★★ type bac", p(r"<strong>Le tube d'un oscilloscope.</strong> Des électrons, émis sans vitesse, sont accélérés par une tension \(U_0=4550\ \mathrm V\). Ils entrent "
                 r"ensuite, au milieu, entre deux plaques horizontales de longueur \(\ell=6\ \mathrm{cm}\), distantes de \(d=2\ \mathrm{cm}\), sous une tension "
                 r"\(U\). L'écran est à \(L=25\ \mathrm{cm}\) du centre \(C\) des plaques. \(e=1{,}6\times10^{-19}\ \mathrm C\), "
                 r"\(m=9{,}1\times10^{-31}\ \mathrm{kg}\), \(g=10\mss\).")
               + figure("part-deviation", alt="Le faisceau d'électrons, les plaques et l'écran.")
               + p(r"1. Calcule la vitesse \(v_0\) à l'entrée des plaques.", r"2. Pour \(U=200\ \mathrm V\), compare le poids de l'électron et la force électrique. Conclus.",
                   r"3. Établis l'équation de la trajectoire entre les plaques, en fonction de \(U\), \(U_0\) et \(d\).", r"4. Pour \(U=200\ \mathrm V\), calcule l'ordonnée de sortie.",
                   r"5. Montre que la déviation sur l'écran est \(Y=\dfrac{\ell L}{2dU_0}U\). Calcule-la.",
                   r"6. Le spot est maintenant à \(Y=3{,}3\ \mathrm{cm}\). Quelle tension a-t-on appliquée ? Quelle est la plus grande tension mesurable ?"), p(r"\(mv_0^2=2eU_0\) simplifie tout. Question 6 : \(Y\) est proportionnelle à \(U\)."), p(r"1. TEC : \(\frac12mv_0^2-0=eU_0\), donc <u>\(v_0=\sqrt{\dfrac{2eU_0}{m}}\)</u>, <u>\(v_0=4{,}0\times10^7\ms\)</u>.",
                 r"2. \(P=mg=9{,}1\times10^{-30}\ \mathrm N\) ; \(F=\dfrac{eU}d=1{,}6\times10^{-15}\ \mathrm N\). <u>Le poids est négligeable.</u>",
                 r"3. TCI : \(a_x=0\), \(a_y=\dfrac{eU}{md}\). Primitives, avec \(\vec v=\vec v_0\) et départ en \(O\) à \(t=0\) : \(v_x=v_0\), \(v_y=a_yt\), puis \(x=v_0t\), \(y=\frac12a_yt^2\). On chasse \(t\) : \(y=\dfrac{eU}{2mdv_0^2}x^2\). Avec \(mv_0^2=2eU_0\) : "
                 r"<u>\(y=\dfrac{U}{4dU_0}x^2\)</u>.",
                 r"4. <u>\(y_S=\dfrac{U\ell^2}{4dU_0}\)</u> \(=\dfrac{200\times0{,}06^2}{4\times0{,}02\times4550}\), <u>\(y_S\approx2{,}0\ \mathrm{mm}\)</u> (moins que \(\dfrac d2=10\ \mathrm{mm}\)).",
                 r"5. \(\tan\alpha=\left(\dfrac{dy}{dx}\right)_{x=\ell}=\dfrac{U\ell}{2dU_0}\). Après \(S\), ligne droite qui semble venir de \(C\) : \(Y=L\tan\alpha\), d'où "
                 r"le résultat. <u>\(Y\approx1{,}65\ \mathrm{cm}\)</u>.",
                 r"6. Deux fois plus de déviation : <u>\(U=400\ \mathrm V\)</u>. Limite \(y_S=\dfrac d2\) : \(U_{\max}=\dfrac{2d^2U_0}{\ell^2}\), "
                 r"<u>environ \(1010\ \mathrm V\)</u>."))
    + en_plus('le colis et la poulie (★★★ type bac)', p(r"<strong>Le colis et la poulie.</strong> Un colis \(S_1\) (\(m_1=2\ \mathrm{kg}\)), sur une table horizontale où le frottement vaut \(f=5\ \mathrm N\), "
                 r"est relié par un fil et une poulie idéale à une masse \(S_2\) (\(m_2=3\ \mathrm{kg}\)) suspendue. On lâche sans vitesse. Après \(1\ \mathrm m\), le "
                 r"fil casse. Le colis glisse encore sur \(0{,}8\ \mathrm m\), jusqu'au bord de la table, haute de \(0{,}8\ \mathrm m\), et tombe. \(g=10\mss\).",
                 r"1. Calcule l'accélération et la tension avant la rupture.", r"2. Calcule la vitesse au moment de la rupture, de deux façons.",
                 r"3. Calcule la vitesse du colis au bord de la table.", r"4. À quelle distance du pied de la table tombe-t-il ?",
                 r"5. Quelle énergie mécanique le colis a-t-il perdue depuis la rupture du fil jusqu'au sol ?"), p(r"Trois morceaux : deux solides reliés, glissade freinée, tir horizontal. Fais un schéma pour chacun."), p(r"1. \(S_1\) : \(T-f=m_1a\). \(S_2\) : \(m_2g-T=m_2a\). On ajoute : <u>\(a=\dfrac{m_2g-f}{m_1+m_2}\)</u> \(=\dfrac{30-5}{5}\), <u>\(a=5\mss\)</u>. <u>\(T=f+m_1a\)</u> \(=5+10\), <u>\(T=15\ \mathrm N\)</u>.",
                 r"2. <u>\(v=\sqrt{2ad}\)</u> \(=\sqrt{2\times5\times1}\), <u>\(v\approx3{,}2\ms\)</u>. TEC sur l'ensemble : \(\frac12(m_1+m_2)v^2=(m_2g-f)\,d=25\ \mathrm J\), donc \(v^2=10\).",
                 r"3. TEC : \(\frac12m_1(v'^2-v^2)=-f\,d'\), donc <u>\(v'=\sqrt{v^2-\dfrac{2f\,d'}{m_1}}\)</u> \(=\sqrt{10-4}\), <u>\(v'\approx2{,}4\ms\)</u>.",
                 r"4. \(h=\frac12gt^2\) et \(x=v't\), donc <u>\(x=v'\sqrt{\dfrac{2h}{g}}\)</u> \(=2{,}45\times0{,}4\), <u>\(x\approx0{,}98\ \mathrm m\)</u>.",
                 r"5. Seul le frottement en fait perdre : \(f\times0{,}8\), <u>\(4\ \mathrm J\)</u>. Pendant la chute, l'énergie mécanique se conserve.")),

    qcm("sortie", [
        (r"Quand faut-il couper un problème en un nouveau morceau ?", [r"à chaque question", r"quand les forces changent", r"quand la vitesse change"], 1,
         r"Nouvelles forces : nouveau bilan, nouvel outil."),
        (r"Juste après l'entrée dans un arc creux, la réaction normale :", [r"augmente d'un coup", r"ne change pas", r"s'annule"], 0, r"Le terme \(m\dfrac{v^2}{R}\) apparaît."),
        (r"Un solide quitte un arc qui monte d'un angle \(\theta\). Sa vitesse fait avec l'horizontale l'angle :", [r"\(90^\circ-\theta\)", r"\(0\)", r"\(\theta\)"], 2,
         r"La tangente est perpendiculaire au rayon."),
        (r"Tu n'as pas su démontrer « \(v_B=4\ms\) ». Pour la question suivante :", [r"tu t'arrêtes", r"tu admets le résultat et tu continues", r"tu inventes une autre valeur"], 1,
         r"Le résultat donné sert à cela."),
        (r"Un pendule heurte une bille. Pour la vitesse de la bille, on écrit :",
         [r"un TEC du lâcher jusqu'après le choc", r"le TCI pendant le choc", r"un TEC jusqu'au choc, puis la quantité de mouvement"], 2, r"Jamais de TEC à travers un choc."),
    ]),
    a_retenir([
        r"Je coupe le problème dès que les forces changent.", r"Un morceau, un outil. La vitesse passe le relais.",
        r"Au choc : quantité de mouvement, jamais de TEC par-dessus.", r"Je contrôle avec l'énergie quand il n'y a pas de frottement.",
        r"Un résultat donné dans l'énoncé peut servir, même si je ne l'ai pas démontré.",
    ]),
)


def _consigne(quand):
    return p("<strong>%s</strong> Fais-la comme un vrai devoir : une feuille, une calculatrice, un chronomètre, sans le cours. "
             "<strong>Durée : 2 heures. Note sur 20.</strong>" % quand,
             r"Dans tout le sujet, \(g=10\mss\), les référentiels sont supposés galiléens, et on néglige l'action de l'air. Donne l'expression littérale avant "
             r"chaque calcul. Ouvre les corrections seulement à la fin.")


CORPS["evaluation-1"] = (
    _consigne("Évaluation d'entraînement, à faire juste après les problèmes.")
    + exercice(1, "6 points",
               p(r"<strong>De la pente à l'arc.</strong> Un solide de masse \(m=200\ \mathrm g\) part sans vitesse du point \(A\) d'un plan incliné de "
                 r"\(\alpha=30^\circ\), avec \(AB=2\ \mathrm m\). Il atteint \(B\) au bout de \(1\ \mathrm s\). Un frottement constant \(\vec f\) agit sur \(AB\). Il "
                 r"continue sur un arc \(BC\) lisse, de centre \(O\) et de rayon \(R=1\ \mathrm m\). On admet que la vitesse garde la même valeur au passage en "
                 r"\(B\). On note \(\theta\) l'angle entre \(OB\), vertical, et \(OC\) : \(\cos\theta=0{,}65\).")
               + figure("ev-piste", alt="Une pente AB suivie d'un arc de cercle montant BC de centre O.")
               + p(r"1. Fais le bilan des forces sur \(AB\) et énonce le théorème du centre d'inertie. (1 pt)", r"2. Calcule l'accélération du solide et sa vitesse en \(B\). (1 pt)",
                   r"3. Calcule l'intensité du frottement et la réaction normale sur \(AB\). (1,5 pt)", r"4. Calcule la vitesse en \(C\). (1 pt)",
                   r"5. Établis l'expression de la réaction de la piste en \(C\), puis calcule-la. (1,5 pt)"),
               p(r"La durée est donnée : \(AB=\frac12at^2\). Sur l'arc : TEC, puis TCI sur la normale."),
               p(r"1. \(\vec P\) ; \(\vec R_N\), perpendiculaire au plan ; \(\vec f\), opposée à la vitesse. Dans un référentiel galiléen, la somme des forces extérieures est "
                 r"égale à \(m\vec a_G\). (1 pt)",
                 r"2. \(a=\dfrac{2AB}{t^2}\), <u>\(a=4\mss\)</u>. \(v_B=at\), <u>\(v_B=4\ms\)</u>. (1 pt)",
                 r"3. Sur \((Ox)\) : \(mg\sin\alpha-f=ma\), donc <u>\(f=m\,(g\sin\alpha-a)\)</u> \(=0{,}2\,(5-4)\), <u>\(f=0{,}2\ \mathrm N\)</u>. Sur \((Oy)\) : \(R_N=mg\cos\alpha\), "
                 r"<u>\(R_N\approx1{,}73\ \mathrm N\)</u>. (1,5 pt)",
                 r"4. TEC de \(B\) à \(C\) : <u>\(v_C=\sqrt{v_B^2-2gR(1-\cos\theta)}\)</u> \(=\sqrt{16-7}\), <u>\(v_C=3\ms\)</u>. (1 pt)",
                 r"5. TCI sur \(\vec n\), vers \(O\) : \(R_N-mg\cos\theta=m\dfrac{v_C^2}R\), donc <u>\(R_N=mg\cos\theta+m\dfrac{v_C^2}R\)</u> \(=1{,}3+1{,}8\), "
                 r"<u>\(R_N=3{,}1\ \mathrm N\)</u>. (1,5 pt)"))
    + exercice(2, "4 points",
               p(r"<strong>Mesurer la vitesse d'une balle.</strong> Un fusil de \(2\ \mathrm{kg}\), libre de reculer, tire horizontalement une balle de \(10\ \mathrm g\). "
                 r"Elle s'enfonce dans un bloc de bois de \(990\ \mathrm g\) suspendu à un fil. L'ensemble s'élève de \(h=5\ \mathrm{cm}\).",
                 r"1. Calcule la vitesse \(V\) du bloc juste après le choc. (1 pt)", r"2. Déduis-en la vitesse \(v\) de la balle. (1 pt)",
                 r"3. Quelle part de l'énergie cinétique de la balle est perdue dans le choc ? (1 pt)", r"4. Calcule la vitesse de recul du fusil. (1 pt)"),
               p(r"On remonte le temps : d'abord après le choc (TEC), puis le choc (quantité de mouvement), puis le tir."),
               p(r"1. TEC, la tension ne travaille pas : \(V=\sqrt{2gh}\), <u>\(V=1\ms\)</u>. (1 pt)",
                 r"2. Choc mou, système pseudo-isolé sur l'axe horizontal : \(mv=(m+M)V\), donc <u>\(v=\dfrac{m+M}{m}V\)</u> \(=\dfrac{1\times1}{0{,}010}\), <u>\(v=100\ms\)</u>. (1 pt)",
                 r"3. Avant : \(\frac12mv^2=50\ \mathrm J\). Après : \(\frac12(m+M)V^2=0{,}5\ \mathrm J\). Perte : \(49{,}5\ \mathrm J\), <u>\(99\,\%\)</u>. (1 pt)",
                 r"4. \(\vec 0=m_f\vec v_f+m\vec v\) : <u>\(v_f=-\dfrac{m}{m_f}v\)</u> \(=-\dfrac{0{,}010\times100}{2}\), <u>recul à \(0{,}5\ms\)</u>. (1 pt)"))
    + exercice(3, "6 points",
               p(r"<strong>Le service au volley.</strong> Un joueur frappe le ballon en \(A\), à \(2\ \mathrm m\) au-dessus du sol. La vitesse initiale vaut \(v_0=10\ms\) et "
                 r"fait \(45^\circ\) avec l'horizontale. Le filet, haut de \(2{,}43\ \mathrm m\), est à \(6\ \mathrm m\) du joueur ; la ligne de fond adverse est à "
                 r"\(15\ \mathrm m\). L'origine \(O\) est au sol, à la verticale de \(A\).",
                 r"1. Établis les équations horaires, puis l'équation de la trajectoire. (2 pts)", r"2. Le ballon passe-t-il au-dessus du filet ? (1 pt)",
                 r"3. Calcule la hauteur maximale atteinte. (1 pt)", r"4. Le ballon tombe-t-il dans le terrain adverse ? (1 pt)", r"5. Calcule sa vitesse au sol. (1 pt)"),
               p(r"\(\cos^245^\circ=0{,}5\) et \(\tan45^\circ=1\) : l'équation de la trajectoire est très simple."),
               p(r"1. TCI : \(\vec a=\vec g\). Primitives, avec \(\vec v=\vec v_0\) et départ en \(A\,(0\,;\,h)\) à \(t=0\) : <u>\(x=v_0\cos\alpha\;t\)</u> et <u>\(y=-\frac12gt^2+v_0\sin\alpha\;t+h\)</u>. On chasse \(t\) : <u>\(y=-\dfrac{g}{2v_0^2\cos^2\alpha}x^2+x\tan\alpha+h\)</u>, soit \(y=-0{,}1x^2+x+2\). (2 pts)",
                 r"2. \(y(6)=-3{,}6+8=4{,}4\ \mathrm m\gt2{,}43\ \mathrm m\) : <u>oui</u>. (1 pt)",
                 r"3. \(v_y=0\) pour \(t=\dfrac{v_0\sin\alpha}{g}\), donc <u>\(y_{\max}=h+\dfrac{v_0^2\sin^2\alpha}{2g}\)</u> \(=2+2{,}5\), <u>\(4{,}5\ \mathrm m\)</u>. (1 pt)",
                 r"4. \(y=0\) : \(x^2-10x-20=0\), \(x=5+\sqrt{45}\approx11{,}7\ \mathrm m\), entre \(6\) et \(15\ \mathrm m\) : <u>oui</u>. (1 pt)",
                 r"5. TEC : <u>\(v=\sqrt{v_0^2+2gh}\)</u> \(=\sqrt{140}\), <u>\(v\approx11{,}8\ms\)</u>. (1 pt)"))
    + exercice(4, "4 points",
               p(r"<strong>La bille dans l'huile.</strong> Une bille de masse \(m=20\ \mathrm g\) est lâchée sans vitesse dans une huile. La poussée d'Archimède vaut "
                 r"\(\Pi=0{,}04\ \mathrm N\), et le frottement \(f=kv\), avec \(k=0{,}8\ \mathrm{kg\cdot s^{-1}}\).",
                 r"1. Fais le schéma des forces et établis l'équation différentielle vérifiée par la vitesse. (1,5 pt)", r"2. Calcule l'accélération juste au départ. (0,75 pt)",
                 r"3. Calcule la vitesse limite et le temps caractéristique. (1 pt)", r"4. Trace l'allure de \(v(t)\) en plaçant ces deux valeurs. (0,75 pt)"),
               p(r"Divise le TCI par \(m\), puis identifie avec \(\dfrac{dv}{dt}+\dfrac v\tau=C\)."),
               p(r"1. \(\vec P\) vers le bas, \(\vec\Pi\) et \(\vec f\) vers le haut. \(mg-\Pi-kv=m\dfrac{dv}{dt}\), donc <u>\(\dfrac{dv}{dt}+\dfrac kmv=g-\dfrac\Pi m\)</u>, "
                 r"soit \(\dfrac{dv}{dt}+40v=8\). (1,5 pt)", r"2. \(v=0\) : <u>\(8\mss\)</u>. (0,75 pt)",
                 r"3. \(v_\ell=\dfrac{mg-\Pi}k=\dfrac{0{,}16}{0{,}8}\), <u>\(v_\ell=0{,}2\ms\)</u>. \(\tau=\dfrac mk\), <u>\(\tau=25\ \mathrm{ms}\)</u>. (1 pt)",
                 r"4. La courbe part de l'origine, monte et tend vers l'asymptote \(0{,}2\ms\) ; sa tangente à l'origine coupe l'asymptote à \(25\ \mathrm{ms}\). (0,75 pt)"))
    + r"<h4>Et maintenant ?</h4>"
    + p(r"Compte tes points, puis note la cause de chaque erreur : méthode, calcul, temps ou cours. En dessous de 12, refais les fiches des exercices ratés avant de passer à "
        r"l'évaluation 2."))

CORPS["evaluation-2"] = (
    _consigne("Évaluation de contrôle, à faire quelques jours après la première, sans revoir le cours : elle dit si le chapitre est acquis.")
    + exercice(1, "5 points",
               p(r"<strong>Deux solides et un fil.</strong> Un solide \(S_1\) (\(m_1=1\ \mathrm{kg}\)) peut glisser sur un plan incliné de \(\alpha=30^\circ\). Le frottement vaut "
                 r"\(f=1\ \mathrm N\) pendant le mouvement. Un fil passant sur une poulie le relie à \(S_2\) (\(m_2=1\ \mathrm{kg}\)), suspendu. On lâche sans vitesse. Fil "
                 r"inextensible, fil et poulie de masse négligeable.")
               + figure("rel-incline", alt="S1 sur le plan incliné, relié à S2 suspendu.")
               + p(r"1. Justifie que \(S_2\) descend. (0,5 pt)", r"2. Établis l'expression de l'accélération et calcule-la. (1,5 pt)", r"3. Calcule la tension du fil. (0,75 pt)",
                   r"4. Calcule la vitesse après \(1\ \mathrm m\) de parcours. (0,75 pt)",
                   r"5. Le fil casse à cet instant. Sur quelle distance, et pendant combien de temps, \(S_1\) monte-t-il encore ? (1,5 pt)"),
               p(r"Un TCI par solide, avec un axe dans le sens de son mouvement, puis tu ajoutes."),
               p(r"1. \(m_2g=10\ \mathrm N\gt m_1g\sin\alpha+f=6\ \mathrm N\). (0,5 pt)",
                 r"2. \(T-m_1g\sin\alpha-f=m_1a\) ; \(m_2g-T=m_2a\). <u>\(a=\dfrac{m_2g-m_1g\sin\alpha-f}{m_1+m_2}\)</u>, <u>\(a=2\mss\)</u>. (1,5 pt)",
                 r"3. \(T=m_2(g-a)\), <u>\(T=8\ \mathrm N\)</u>. (0,75 pt)", r"4. <u>\(v=\sqrt{2ad}\)</u> \(=\sqrt{2\times2\times1}\), <u>\(v=2\ms\)</u>. (0,75 pt)",
                 r"5. \(-m_1g\sin\alpha-f=m_1a'\), donc <u>\(a'=-\left(g\sin\alpha+\dfrac{f}{m_1}\right)\)</u> \(=-6\mss\). <u>\(d'=-\dfrac{v^2}{2a'}\)</u> \(=\dfrac{4}{12}\), <u>\(d'\approx0{,}33\ \mathrm m\)</u> ; <u>\(t'=-\dfrac{v}{a'}\)</u> \(=\dfrac26\), "
                 r"<u>\(t'\approx0{,}33\ \mathrm s\)</u>. (1,5 pt)"))
    + exercice(2, "5 points",
               p(r"<strong>Le pendule et la boule.</strong> Une boule \(B_1\) (\(m_1=200\ \mathrm g\)), au bout d'un fil de \(L=0{,}9\ \mathrm m\), est lâchée sans vitesse, le fil "
                 r"faisant \(60^\circ\) avec la verticale. En bas, elle heurte une boule \(B_2\) (\(m_2=400\ \mathrm g\)) immobile sur un sol horizontal. Le choc est parfaitement "
                 r"élastique.", r"1. Calcule la vitesse de \(B_1\) juste avant le choc, puis la tension du fil. (1,5 pt)", r"2. Établis, puis calcule les vitesses juste après le choc. (1,5 pt)",
                 r"3. Vérifie la conservation de l'énergie cinétique. (0,5 pt)", r"4. De quel angle le fil s'écarte-t-il après le choc, et de quel côté ? (0,75 pt)",
                 r"5. \(B_2\) s'arrête après \(2\ \mathrm m\). Calcule le frottement, supposé constant. (0,75 pt)"),
               p(r"TEC, puis choc, puis TEC. Attention au signe de \(v_1'\)."),
               p(r"1. TEC : <u>\(v_1=\sqrt{2gL(1-\cos60^\circ)}\)</u> \(=\sqrt9\), <u>\(v_1=3\ms\)</u>. TCI sur \(\vec n\) : <u>\(T=m_1g+m_1\dfrac{v_1^2}L\)</u> \(=2+2\), <u>\(T=4\ \mathrm N\)</u>. (1,5 pt)",
                 r"2. \(m_1(v_1-v_1')=m_2v_2'\) et \(m_1(v_1^2-v_1'^2)=m_2v_2'^2\) donnent \(v_1+v_1'=v_2'\), puis \(v_1'=\dfrac{m_1-m_2}{m_1+m_2}v_1\) et "
                 r"\(v_2'=\dfrac{2m_1}{m_1+m_2}v_1\). <u>\(v_1'=-1\ms\) et \(v_2'=2\ms\)</u>. (1,5 pt)",
                 r"3. Avant : \(0{,}9\ \mathrm J\). Après : \(0{,}1+0{,}8=0{,}9\ \mathrm J\). (0,5 pt)",
                 r"4. \(h'=\dfrac{v_1'^2}{2g}=0{,}05\ \mathrm m\) et \(h'=L(1-\cos\beta)\), donc <u>\(\cos\beta=1-\dfrac{v_1'^2}{2gL}\)</u> \(=1-\dfrac{0{,}05}{0{,}9}\), <u>\(\beta\approx19^\circ\), du côté d'où elle venait</u>. (0,75 pt)",
                 r"5. \(0-\frac12m_2v_2'^2=-f\,d\), donc <u>\(f=\dfrac{m_2v_2'^2}{2d}\)</u> \(=\dfrac{0{,}8}{2}\), <u>\(f=0{,}4\ \mathrm N\)</u>. (0,75 pt)"))
    + exercice(3, "6 points",
               p(r"<strong>Un faisceau d'électrons.</strong> Des électrons sont accélérés, sans vitesse initiale, par une tension \(U_0\) et atteignent "
                 r"\(v_0=3{,}0\times10^7\ms\). Ils entrent en \(O\), au milieu de deux plaques horizontales : \(\ell=5\ \mathrm{cm}\), \(d=2\ \mathrm{cm}\), tension "
                 r"\(U=150\ \mathrm V\). L'écran est à \(L=20\ \mathrm{cm}\) du centre \(C\) des plaques. \(e=1{,}6\times10^{-19}\ \mathrm C\), "
                 r"\(m=9{,}1\times10^{-31}\ \mathrm{kg}\). On néglige le poids.")
               + figure("part-deviation", alt="Le faisceau d'électrons, dévié vers le haut, et l'écran.")
               + p(r"1. Calcule la tension \(U_0\). (1 pt)", r"2. Le faisceau est dévié vers le haut. Donne, en justifiant, le signe des plaques. (0,75 pt)",
                   r"3. Établis l'équation de la trajectoire entre les plaques. (1,5 pt)", r"4. Montre que les électrons sortent sans toucher les plaques. (1 pt)",
                   r"5. Calcule la déviation \(Y\) sur l'écran. (1 pt)", r"6. On double \(U_0\) sans changer \(U\). Comment \(Y\) varie-t-elle ? (0,75 pt)"),
               p(r"Question 6 : exprime \(Y\) en fonction de \(U\) et \(U_0\), sans \(v_0\)."),
               p(r"1. \(eU_0=\frac12mv_0^2\), donc <u>\(U_0=\dfrac{mv_0^2}{2e}\)</u>, <u>\(U_0\approx2{,}56\times10^3\ \mathrm V\)</u>. (1 pt)",
                 r"2. \(\vec F\) vers le haut, \(q\lt0\), donc \(\vec E\) vers le bas : <u>plaque du haut positive</u>. (0,75 pt)",
                 r"3. TCI : \(a_x=0\), \(a_y=\dfrac{eU}{md}\). Primitives, avec \(\vec v=\vec v_0\) et départ en \(O\) à \(t=0\) : \(v_x=v_0\), \(v_y=a_yt\), puis \(x=v_0t\), \(y=\frac12a_yt^2\). On chasse \(t\) : <u>\(y=\dfrac{eU}{2mdv_0^2}x^2\)</u>. (1,5 pt)",
                 r"4. <u>\(y_S=\dfrac{eU\ell^2}{2mdv_0^2}\)</u> ; \(y_S\approx1{,}8\ \mathrm{mm}\lt\dfrac d2=10\ \mathrm{mm}\) : <u>ils sortent</u>. (1 pt)",
                 r"5. \(\tan\alpha=\dfrac{eU\ell}{mdv_0^2}\approx0{,}073\) ; \(Y=L\tan\alpha\), <u>\(Y\approx1{,}5\ \mathrm{cm}\)</u>. (1 pt)",
                 r"6. \(Y=\dfrac{U\ell L}{2dU_0}\) : <u>elle est divisée par 2</u>. (0,75 pt)"))
    + exercice(4, "4 points",
               p(r"<strong>Une voiture, trois routes.</strong> Une voiture de \(1000\ \mathrm{kg}\) roule à la vitesse constante de \(15\ms\).",
                 r"1. Elle passe au sommet d'une bosse de rayon \(40\ \mathrm m\). Calcule la réaction de la route. (1 pt)", r"2. À partir de quelle vitesse décollerait-elle ? (1 pt)",
                 r"3. Elle prend un virage plat de rayon \(50\ \mathrm m\). Quelle force la fait tourner ? Calcule-la. (1 pt)",
                 r"4. De quel angle faudrait-il relever ce virage pour se passer de cette force ? (1 pt)"),
               p(r"Dans les quatre cas : TCI, avec un axe dirigé vers le centre du cercle."),
               p(r"1. Vers le centre, en bas : \(mg-R_N=m\dfrac{v^2}R\), donc <u>\(R_N=m\left(g-\dfrac{v^2}R\right)\)</u> \(=1000\,(10-5{,}625)\), <u>\(R_N=4375\ \mathrm N\)</u>. (1 pt)",
                 r"2. \(R_N=0\) : \(v=\sqrt{gR}\), <u>\(20\ms\)</u>, soit \(72\ \mathrm{km/h}\). (1 pt)",
                 r"3. <u>Le frottement des pneus</u>, vers le centre : <u>\(f_n=m\dfrac{v^2}R\)</u> \(=1000\times4{,}5\), <u>\(4500\ \mathrm N\)</u>. (1 pt)",
                 r"4. \(R_N\cos\beta=mg\) et \(R_N\sin\beta=m\dfrac{v^2}R\) : <u>\(\tan\beta=\dfrac{v^2}{Rg}\)</u> \(=\dfrac{225}{500}=0{,}45\), <u>\(\beta\approx24^\circ\)</u>. (1 pt)"))
    + r"<h4>Et maintenant ?</h4>"
    + p(r"14 ou plus : la dynamique est acquise. Entre 10 et 14 : refais seulement les fiches des exercices ratés. En dessous de 10 : reprends l'étape concernée, puis refais "
        r"cette évaluation dans une semaine."))
