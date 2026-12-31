"""Partie 3 · Mouvements circulaires (1) et (2).

Calculs contrôlés par outils/verif_dynamique_suite.py. Sources d'inspiration : cours et séries de Wahab Diop (pendule, pistes
circulaires), fascicules TS2, bac S2 ; énoncés réécrits. Programme S2 : pas de dynamique de rotation.
"""
from moteur.blocs import a_retenir, etape, exercice, qcm, retenir, video

from _fiches import copie, en_plus, guide, p, variante, volet
from _figures import figure

CORPS = {}

CORPS["circulaires-1"] = etape(
    qcm("entree", [
        (r"Dans un mouvement circulaire de rayon \(R\), l'accélération normale vaut :",
         [r"\(vR\)", r"\(\dfrac{v^2}{R}\)", r"\(\dfrac{dv}{dt}\)"], 1, r"\(\dfrac{dv}{dt}\) est l'accélération tangentielle."),
        (r"Une boule au bout d'un fil de longueur \(L\) passe de l'angle \(\theta_0\) à la verticale. Elle descend de :",
         [r"\(L(1-\cos\theta_0)\)", r"\(L\cos\theta_0\)", r"\(L\sin\theta_0\)"], 0,
         r"En bas, elle est à \(L\) sous le point d'attache ; au départ, à \(L\cos\theta_0\)."),
        (r"Le travail de la tension d'un fil sur la boule d'un pendule est nul, car :",
         [r"la tension est faible", r"le fil est léger", r"la tension est perpendiculaire à la trajectoire"], 2,
         r"Le fil est un rayon du cercle ; la vitesse est tangente."),
    ]),

    # 1. Comprendre : une seule situation, le pendule
    r"""<h4>Une boule au bout d'un fil</h4>
<p>On écarte la boule, on la lâche. <strong>Quelle vitesse a-t-elle en bas ? Avec quelle force le fil la retient-il ?</strong></p>
<p>Ce sont les deux questions de tous les exercices sur un cercle, toujours dans cet ordre. La vidéo explique d'où vient chaque terme, puis remplace le fil
par une piste creuse : on descend, on remonte, on ajoute un frottement. Le texte en dessous garde l'essentiel.</p>
"""
    + video("dyn-cercle-creux.mp4", "Le pendule, puis la piste creuse : la vitesse, puis la force", "10 min 23")
    + r"""<h4>Ce que le cercle change</h4>"""
    + figure("circ-frenet", alt="Un arc de cercle de centre O et de rayon R ; au point M, le vecteur tau est tangent et le vecteur n est "
             "dirigé vers le centre.")
    + p(r"La direction de la vitesse tourne sans arrêt. Changer de direction, c'est déjà accélérer. On projette donc sur deux axes qui <strong>suivent l'objet</strong> :",
        r"\(\vec\tau\), tangent au cercle, dans le sens du mouvement ;", r"\(\vec n\), toujours dirigé <strong>vers le centre</strong>.")
    + retenir(corps=r"\[a_n=\frac{v^2}{R}\]<p>la <strong>direction</strong> de la vitesse change ;</p>\[a_\tau=\frac{dv}{dt}\]<p>sa <strong>valeur</strong> change.</p>",
              label="Les deux accélérations")
    + r"""<h4>L'essentiel à l'écrit</h4>"""
    + figure("circ-pendule", alt="Un pendule lâché de A avec l'angle theta zéro, vu en M à l'angle theta : la tension le long du fil et "
             "le poids vertical.", legende=r"On lâche en \(A\) sans vitesse. \(B\) est le point le plus bas.")
    + p(r"\(m=100\ \mathrm g\), \(L=0{,}9\ \mathrm m\), \(\theta_0=60^\circ\), \(g=10\mss\).")
    + figure("circ-pendule-h", alt="Le pendule en A : A est à L cosinus thêta zéro sous O, B est à L sous O ; h est la différence.",
             legende=r"La hauteur \(h\) : \(B\) est à \(L\) sous \(O\), \(A\) est à \(L\cos\theta_0\) sous \(O\). Donc \(h=L-L\cos\theta_0\).")
    + copie(p(r"<strong>La vitesse en \(B\).</strong> Pas de durée dans la question : TEC entre \(A\) et \(B\).",
              r"\(\frac12mv_B^2-\frac12mv_A^2=W(\vec P)+W(\vec T)\)",
              r"\(v_A=0\) : on la lâche sans vitesse. \(W(\vec T)=0\) : le fil est un rayon, la vitesse est tangente, donc \(\vec T\) est perpendiculaire au mouvement.",
              r"\(W(\vec P)=mgh\). \(B\) est à \(L\) sous \(O\), \(A\) est à \(L\cos\theta_0\) sous \(O\) : \(h=L(1-\cos\theta_0)\).",
              r"<u>\(v_B=\sqrt{2gL(1-\cos\theta_0)}\)</u>",
              r"Application numérique : \(v_B=\sqrt{2\times10\times0{,}9\times0{,}5}=\sqrt9\), <u>\(v_B=3\ms\)</u>."),
            "La vitesse, sur la copie")
    + copie(p(r"<strong>La tension en \(B\).</strong> TCI : \(\vec P+\vec T=m\vec a\).",
              r"Sur \(\vec\tau\) (horizontal) : \(0+0=ma_\tau\).",
              r"Sur \(\vec n\) (vers le haut) : \(-mg+T=m\dfrac{v_B^2}{L}\).",
              r"Donc <u>\(T=mg+m\dfrac{v_B^2}{L}\)</u>, soit, en remplaçant \(v_B^2\) : <u>\(T=mg\,(3-2\cos\theta_0)\)</u>.",
              r"Application numérique : \(T=1\times(3-1)\), <u>\(T=2\ \mathrm N\)</u>.",
              r"C'est le double du poids : le fil porte la boule <strong>et</strong> la fait tourner."),
            "La force, sur la copie")
    + copie(p(r"<strong>En un point \(M\) quelconque.</strong> TEC de \(A\) à \(M\) : \(h=L\cos\theta-L\cos\theta_0\), donc \(v^2=2gL(\cos\theta-\cos\theta_0)\).",
              r"TCI : \(\vec P+\vec T=m\vec a\).",
              r"Sur \(\vec\tau\) : \(mg\sin\theta+0=ma_\tau\).",
              r"Sur \(\vec n\) : \(-mg\cos\theta+T=m\dfrac{v^2}{L}\).",
              r"On remplace \(v^2\) : <u>\(T=mg\,(3\cos\theta-2\cos\theta_0)\)</u>. Contrôle en \(B\) : \(1\times(3-1)=2\ \mathrm N\)."),
            "Avec un angle quelconque, sur la copie")
    + p(r"<strong>Quel outil je prends ?</strong>", r"Une vitesse, une hauteur : <strong>TEC</strong>.",
        r"La tension ou la réaction : <strong>TCI sur \(\vec n\)</strong>, puis je remplace \(v^2\).",
        r"<strong>Interdit ici</strong> : \(a=\dfrac{\Delta(v^2)}{2d}\) et \(v=at+v_0\). L'accélération change à chaque instant."),

    # 2. Les cas voisins
    p(r"<strong>On remplace le fil par une piste creuse.</strong> La réaction \(\vec R_N\) joue le rôle de la tension : dirigée vers le centre, elle ne travaille pas. "
      r"À chaque schéma, on refait la routine : TEC, puis TCI, \(\vec\tau\), \(\vec n\).")
    + variante("Descendre un quart de cercle",
            figure("circ-quart-h", alt="La hauteur h descendue de A à M est en face de l'angle thêta, compté depuis l'horizontale.",
                   legende=r"<strong>La hauteur.</strong> \(h\) est en face de l'angle \(\theta\), et \(R\) est l'hypoténuse : \(h=R\sin\theta\).")
            + figure("circ-quart", alt="Un solide descend l'intérieur d'un quart de cercle, du point A à la hauteur du centre jusqu'au point le "
                   "plus bas B.", legende=r"<strong>Les forces.</strong> Ici, \(\theta\) est compté depuis l'horizontale \(OA\)."),
            r"L'angle part de l'<strong>horizontale</strong>. La hauteur descendue est en face de l'angle : \(h=R\sin\theta\).",
            r"<br>TEC : \(\frac12mv^2-0=mgR\sin\theta+0\), donc \(v^2=2gR\sin\theta\).<br>TCI : \(\vec P+\vec R_N=m\vec a\).<br>Sur \(\vec\tau\) : \(mg\cos\theta+0=ma_\tau\).<br>"
            r"Sur \(\vec n\) : \(-mg\sin\theta+R_N=m\dfrac{v^2}{R}\).<br>Donc \(R_N=3mg\sin\theta\).<br>En bas : \(v_B=\sqrt{2gR}\) et \(R_N=3mg\).",
            r"Réciter la formule du pendule. Regarde toujours <strong>d'où part l'angle</strong> : de la verticale, un cosinus ; de l'horizontale, un sinus.",
            p(r"\(m=200\ \mathrm g\), \(R=0{,}8\ \mathrm m\), départ de \(A\) sans vitesse, sans frottement.",
              r"<strong>En \(B\)</strong>, \(\theta=90^\circ\) et \(\sin\theta=1\).",
              r"TEC : \(\frac12mv_B^2=mgR\), donc <u>\(v_B=\sqrt{2gR}\)</u> \(=\sqrt{2\times10\times0{,}8}\), <u>\(v_B=4\ms\)</u>.",
              r"TCI sur \(\vec n\), vers le haut : \(-mg+R_N=m\dfrac{v_B^2}{R}\), donc <u>\(R_N=mg+m\dfrac{2gR}{R}=3mg\)</u> \(=3\times2\), <u>\(R_N=6\ \mathrm N\)</u> : trois fois le poids."))
    + variante("Monter sur un arc",
            figure("circ-montee-h", alt="La hauteur h de M au-dessus de B : R moins R cosinus thêta.",
                   legende=r"<strong>La hauteur.</strong> \(O\) est à \(R\) au-dessus de \(B\), et à \(R\cos\theta\) au-dessus de \(M\). Donc \(h=R-R\cos\theta\).")
            + figure("circ-montee", alt="Un solide arrive en B avec la vitesse v_B et monte sur un arc de cercle ; en M le rayon fait l'angle "
                   "theta avec la verticale.", legende=r"<strong>Les forces.</strong> On cherche la vitesse \(v_M\) et la réaction \(R_N\)."),
            r"Il arrive en \(B\) avec de la vitesse, et il monte : le travail du poids est négatif. L'angle part de la verticale : \(h=R(1-\cos\theta)\).",
            r"<br>TEC : \(\frac12mv_M^2-\frac12mv_B^2=-mgh+0\).<br>Donc \(v_M=\sqrt{v_B^2-2gR(1-\cos\theta)}\).<br>TCI : \(\vec P+\vec R_N=m\vec a\).<br>Sur \(\vec\tau\), vers le haut : \(-mg\sin\theta+0=ma_\tau\) : il ralentit.<br>"
            r"Sur \(\vec n\) : \(-mg\cos\theta+R_N=m\dfrac{v_M^2}{R}\).<br>On remplace \(v_M^2\) : \(R_N=mg\,(3\cos\theta-2)+m\dfrac{v_B^2}{R}\).<br>Il s'arrête (\(v_M=0\)) à la hauteur \(h_{\max}=\dfrac{v_B^2}{2g}\).",
            r"Oublier la vitesse de départ. En \(B\), l'objet est lancé : \(\frac12mv_B^2\) n'est pas nul.",
            p(r"\(m=200\ \mathrm g\), \(R=1\ \mathrm m\), \(v_B=4\ms\), sans frottement. Que se passe-t-il à \(\theta=60^\circ\) ?",
              r"<strong>Hauteur</strong> : \(h=R(1-\cos\theta)=1\times(1-0{,}5)=0{,}5\ \mathrm m\).",
              r"<strong>Vitesse</strong> : <u>\(v_M=\sqrt{v_B^2-2gh}\)</u> \(=\sqrt{16-10}\), <u>\(v_M\approx2{,}4\ms\)</u>.",
              r"<strong>Réaction</strong>, TCI sur \(\vec n\) : <u>\(R_N=mg\cos\theta+m\dfrac{v_M^2}{R}\)</u> \(=1+1{,}2\), <u>\(R_N=2{,}2\ \mathrm N\)</u>.",
              r"<strong>Jusqu'où monte-t-il ?</strong> \(v_M=0\) : <u>\(h_{\max}=\dfrac{v_B^2}{2g}\)</u> \(=\dfrac{16}{20}=0{,}8\ \mathrm m\). Et \(\cos\theta_{\max}=1-\dfrac{h_{\max}}{R}=0{,}2\), "
              r"<u>\(\theta_{\max}\approx78^\circ\)</u>. Il s'arrête, puis redescend."))
    + variante("La piste frotte",
            figure("circ-quart", alt="Le même quart de cercle, cette fois avec un frottement.",
                   legende=r"Même piste. On mesure cette fois \(v_B=3\ms\) au lieu de \(4\ms\)."),
            r"Une force de plus, \(\vec f\), opposée au mouvement tout le long de l'arc. Elle travaille.",
            r"<br>\(W(\vec f)=-f\times\) longueur de l'arc.<br>Quart de cercle : \(\dfrac{\pi R}{2}\). Arc d'angle \(\theta\) en radians : \(R\theta\).<br>"
            r"TEC de \(A\) à \(B\) : \(\frac12mv_B^2-0=mgR+0-f\,\dfrac{\pi R}{2}\).<br>Donc \(f=\dfrac{m\,(2gR-v_B^2)}{\pi R}\).",
            r"Prendre la hauteur, ou la corde \(AB\), à la place de la longueur de l'arc.",
            p(r"\(m=200\ \mathrm g\), \(R=0{,}8\ \mathrm m\), \(v_A=0\), \(v_B=3\ms\).",
              r"<u>\(f=\dfrac{m\,(2gR-v_B^2)}{\pi R}\)</u> \(=\dfrac{0{,}2\times(16-9)}{\pi\times0{,}8}\), <u>\(f\approx0{,}56\ \mathrm N\)</u>.",
              r"Réaction en \(B\), sur \(\vec n\) : <u>\(R_N=mg+m\dfrac{v_B^2}{R}\)</u> \(=2+2{,}25\), <u>\(R_N=4{,}25\ \mathrm N\)</u>. La formule \(3mg\) ne marche "
              r"plus : elle supposait l'absence de frottement.")),

    # 3. Exercice guidé
    p(r"Une balançoire : c'est un pendule. À chaque question, demande-toi : une <strong>vitesse</strong> (TEC) ou une "
      r"<strong>force</strong> (TCI sur \(\vec n\)) ?")
    + guide(p(r"Une enfant de \(25\ \mathrm{kg}\) est assise sur une balançoire. On remplace les deux cordes par un seul fil de longueur "
              r"\(L=2\ \mathrm m\). On la lâche sans vitesse, le fil faisant avec la verticale un angle \(\theta_0\) tel que "
              r"\(\cos\theta_0=0{,}8\) et \(\sin\theta_0=0{,}6\). On néglige l'air et on prend \(g=10\mss\).")
            + figure("circ-pendule-h", alt="Le pendule lâché de A ; la hauteur h descendue jusqu'en B.", legende=r"La hauteur descendue \(h\) donne la vitesse en \(B\)."),
            [(r"Calcule sa vitesse au point le plus bas \(B\).", p(r"TEC. De quelle hauteur descend-elle ? \(h=L-L\cos\theta_0\)."),
              p(r"\(h=L(1-\cos\theta_0)\). TEC : \(\frac12mv_B^2-0=mgh+0\), donc <u>\(v_B=\sqrt{2gL(1-\cos\theta_0)}\)</u>.",
                r"Application numérique : \(h=0{,}4\ \mathrm m\), \(v_B=\sqrt8\), <u>\(v_B\approx2{,}8\ms\)</u>.")),
             (r"Calcule la tension du fil en \(B\).", p(r"TCI sur \(\vec n\), vers le haut. Utilise \(v_B^2=8\)."),
              p(r"\(T-mg=m\dfrac{v_B^2}{L}\), donc <u>\(T=mg+m\dfrac{v_B^2}{L}\)</u> \(=250+25\times4\), <u>\(T=350\ \mathrm N\)</u>.")),
             (r"Calcule la tension juste au moment du lâcher.", p(r"Quelle est la vitesse à cet instant ? Que devient \(\dfrac{v^2}{L}\) ?"),
              p(r"\(v=0\), donc \(a_n=0\) : \(T-mg\cos\theta_0=0\), donc <u>\(T=mg\cos\theta_0\)</u>, <u>\(T=200\ \mathrm N\)</u>."))])
    + volet("Pour aller plus loin (facultatif) : trois questions de plus sur la balançoire",
            "".join(p("<strong>" + q + "</strong>") + '<details class="indice"><summary>Un indice</summary><div class="prof">' + i + "</div></details>"
                    + volet("Voir la réponse", copie(r, "Réponse")) for q, i, r in [
             (r"Calcule l'accélération au lâcher, puis en \(B\). Donne sa direction.", p(r"Au lâcher : projette sur \(\vec\tau\). En \(B\), le poids "
              r"et la tension sont sur \(\vec n\)."),
              p(r"Au lâcher : \(ma_\tau=mg\sin\theta_0\), donc <u>\(a=g\sin\theta_0\)</u>, <u>\(a=6\mss\)</u>, tangente au cercle.",
                r"En \(B\) : \(a_\tau=0\) et <u>\(a_n=\dfrac{v_B^2}{L}\)</u> \(=\dfrac{8}{2}\), <u>\(a=4\mss\)</u>, verticale vers \(O\).")),
             (r"Établis l'expression de \(T\) pour un angle \(\theta\) quelconque. Où est-elle maximale ?",
              p(r"Refais les questions 1 et 2 avec des lettres : \(h=L(\cos\theta-\cos\theta_0)\)."),
              p(r"\(v^2=2gL(\cos\theta-\cos\theta_0)\) et \(T-mg\cos\theta=m\dfrac{v^2}{L}\), donc "
                r"<u>\(T=mg\,(3\cos\theta-2\cos\theta_0)\)</u>. Elle est maximale quand \(\cos\theta=1\) : en \(B\). Contrôle : "
                r"\(250\times(3-1{,}6)=350\ \mathrm N\).")),
             (r"La corde casse au-dessus de \(400\ \mathrm N\). Quel angle de départ ne faut-il pas dépasser ?",
              p(r"Écris \(T\) en \(B\) avec l'angle inconnu, puis \(T\leq400\)."),
              p(r"\(mg\,(3-2\cos\theta_0)\leq T_{\max}\), donc <u>\(\cos\theta_0\geq\dfrac12\left(3-\dfrac{T_{\max}}{mg}\right)\)</u> \(=0{,}7\), <u>\(\theta_0\leq45{,}6^\circ\)</u>."))])),

    # 4. Seul : un moyen, un type bac ; le reste est facultatif
    exercice(1, "★★",
               p(r"<strong>La bille dans le bol.</strong> Une bille de \(20\ \mathrm g\) est lâchée sans vitesse du bord d'un bol en forme de "
                 r"demi-sphère, de rayon \(R=45\ \mathrm{cm}\). Pas de frottement, \(g=10\mss\).",
                 r"a) Calcule sa vitesse au fond.", r"b) Calcule la réaction du bol au fond. Compare-la au poids.",
                 r"c) Pour quel angle \(\theta\), compté depuis l'horizontale, la réaction vaut-elle la moitié de cette valeur ?"),
               p(r"C'est la descente d'un quart de cercle. Refais la routine : TEC, puis TCI sur \(\vec n\)."),
               p(r"a) TEC : \(\frac12mv^2=mgR\), donc <u>\(v=\sqrt{2gR}\)</u>, <u>\(v=3\ms\)</u>.",
                 r"b) TCI sur \(\vec n\) : \(R_N=mg+m\dfrac{v^2}{R}\), donc <u>\(R_N=3mg\)</u>, <u>\(R_N=0{,}6\ \mathrm N\)</u>, trois fois le poids.",
                 r"c) \(R_N=3mg\sin\theta\). La moitié : \(\sin\theta=0{,}5\), <u>\(\theta=30^\circ\)</u>."))
    + exercice(2, "★★★ type bac",
               p(r"<strong>La piste poussée.</strong> Un solide de masse \(m=0{,}5\ \mathrm{kg}\), au repos en \(A\), est poussé par une force "
                 r"horizontale constante \(F=5\ \mathrm N\) sur \(AB=2\ \mathrm m\). En \(B\), on cesse de pousser. Il monte alors sur un quart de "
                 r"cercle \(BC\) de rayon \(R=1\ \mathrm m\). Pas de frottement, \(g=10\mss\).")
               + figure("circ-bac", alt="Une piste horizontale AB où agit la force F, puis un quart de cercle BC qui monte, de centre O.")
               + p(r"1. Énonce le théorème de l'énergie cinétique. Calcule \(v_B\).",
                   r"2. Exprime la vitesse en un point \(M\) de l'arc en fonction de \(v_B\), \(g\), \(R\) et "
                   r"\(\theta=(\overrightarrow{OB},\overrightarrow{OM})\).",
                   r"3. Montre que la réaction de la piste en \(M\) est \(R_N=m\dfrac{v_B^2}{R}+mg\,(3\cos\theta-2)\).",
                   r"4. Calcule la vitesse et la réaction en \(C\).",
                   r"5. Que fait le solide après \(C\) ? Quelle hauteur maximale atteint-il au-dessus de \(AB\) ?",
                   r"6. Quelle est la plus petite force \(F\) qui permet d'atteindre \(C\) ?"),
               p(r"Question 5 : en \(C\), la tangente à la piste est verticale. Question 6 : au minimum, il arrive en \(C\) avec une vitesse nulle."),
               p(r"1. La variation d'énergie cinétique d'un solide entre deux points est égale à la somme des travaux des forces extérieures. "
                 r"Entre \(A\) et \(B\), seule \(\vec F\) travaille : \(\frac12mv_B^2=F\,AB\), donc <u>\(v_B=\sqrt{\dfrac{2F\,AB}{m}}\)</u> \(=\sqrt{40}\), "
                 r"<u>\(v_B\approx6{,}3\ms\)</u>.",
                 r"2. Entre \(B\) et \(M\) : \(\frac12mv^2-\frac12mv_B^2=-mgR(1-\cos\theta)\), donc "
                 r"<u>\(v=\sqrt{v_B^2-2gR(1-\cos\theta)}\)</u>.",
                 r"3. TCI en \(M\) : \(\vec P+\vec R_N=m\vec a\). Sur \(\vec n\), vers \(O\) : \(R_N-mg\cos\theta=m\dfrac{v^2}{R}\). On remplace "
                 r"\(v^2\) : \(R_N=mg\cos\theta+m\dfrac{v_B^2}{R}-2mg+2mg\cos\theta\), d'où le résultat.",
                 r"4. En \(C\), \(\theta=90^\circ\) : <u>\(v_C=\sqrt{v_B^2-2gR}\)</u> \(=\sqrt{20}\), <u>\(v_C\approx4{,}5\ms\)</u>. <u>\(R_N=m\dfrac{v_B^2}{R}-2mg\)</u> \(=20-10\), <u>\(R_N=10\ \mathrm N\)</u>.",
                 r"5. Sa vitesse est verticale : il monte en ligne droite, soumis à son seul poids. \(h'=\dfrac{v_C^2}{2g}=1\ \mathrm m\) au-dessus de "
                 r"\(C\), soit <u>\(2\ \mathrm m\) au-dessus de \(AB\)</u>.",
                 r"6. Il faut \(v_C^2\geq0\), donc \(v_B^2\geq2gR\), soit \(\dfrac{2F\,AB}{m}\geq2gR\) : <u>\(F_{\min}=\dfrac{mgR}{AB}\)</u>, "
                 r"<u>\(F_{\min}=2{,}5\ \mathrm N\)</u>."),
               p(r"« Montre que » : le résultat est donné. Ce qui est noté, c'est le chemin : schéma, TCI en vecteurs, projection, remplacement."))
    + en_plus("la voiture dans le virage (★)",
              p(r"<strong>La voiture dans le virage.</strong> Une voiture roule sur une route circulaire de rayon \(R=100\ \mathrm m\).",
               r"a) Elle roule à vitesse constante, \(20\ms\). Son accélération est-elle nulle ? Calcule-la.",
               r"b) À un instant, elle roule à \(20\ms\) et sa vitesse augmente de \(3\ms\) par seconde. Calcule l'accélération totale."),
             p(r"Vitesse « constante » veut dire : la valeur ne change pas. Et la direction ?"),
             p(r"a) Non : la direction de la vitesse change. \(a_\tau=0\) et \(a_n=\dfrac{v^2}{R}=\dfrac{20^2}{100}\), <u>\(a=4\mss\), vers le centre</u>.",
               r"b) \(a_\tau=3\mss\) et \(a_n=4\mss\) : \(a=\sqrt{a_\tau^2+a_n^2}=\sqrt{9+16}\), <u>\(a=5\mss\)</u>."))
    + en_plus("le clou (★★)",
              p(r"<strong>Le clou.</strong> Une boule de \(100\ \mathrm g\), au bout d'un fil de \(L=1{,}6\ \mathrm m\), est lâchée sans vitesse "
                 r"quand le fil fait \(60^\circ\) avec la verticale. Un clou est planté en \(C\), à \(0{,}8\ \mathrm m\) sous \(O\). Quand le fil "
                 r"devient vertical, il touche le clou, et la boule continue sur un cercle plus petit. \(g=10\mss\).")
               + figure("circ-clou", alt="Le pendule lâché de A ; le fil heurte un clou C au milieu, la boule remonte jusqu'en D.")
               + p(r"a) Calcule la vitesse en \(B\).", r"b) Calcule la tension juste avant, puis juste après le contact avec le clou.",
                   r"c) Jusqu'où la boule remonte-t-elle ?"),
               p(r"Le clou ne change pas la vitesse : la force qu'il exerce sur le fil ne travaille pas. Qu'est-ce qui change dans "
                 r"\(\dfrac{v^2}{R}\) ?"),
               p(r"a) \(h=L(1-\cos60^\circ)=0{,}8\ \mathrm m\). TEC : <u>\(v_B=\sqrt{2gh}\)</u> \(=\sqrt{16}\), <u>\(v_B=4\ms\)</u>.",
                 r"b) Avant, rayon \(1{,}6\ \mathrm m\) : \(T=mg+m\dfrac{v_B^2}{L}=1+0{,}1\times\dfrac{16}{1{,}6}\), <u>\(T=2\ \mathrm N\)</u>. Après, rayon "
                 r"\(0{,}8\ \mathrm m\) : \(T'=mg+m\dfrac{v_B^2}{r}=1+0{,}1\times\dfrac{16}{0{,}8}\), <u>\(T'=3\ \mathrm N\)</u>. La tension augmente d'un coup.",
                 r"c) TEC jusqu'à l'arrêt : \(h'=\dfrac{v_B^2}{2g}=0{,}8\ \mathrm m\), la même hauteur qu'au départ. C'est aussi le nouveau rayon : "
                 r"<u>la boule monte jusqu'en \(D\), à la hauteur du clou</u>, fil horizontal.")),

    qcm("sortie", [
        (r"Une voiture tourne à vitesse constante. Son accélération est :",
         [r"nulle", r"dirigée vers le centre", r"dirigée vers l'avant"], 1, r"\(a_n=\dfrac{v^2}{R}\) n'est pas nulle."),
        (r"Pour trouver la tension du fil d'un pendule, on projette le TCI sur :",
         [r"la verticale", r"la tangente", r"la normale"], 2, r"Sur la tangente, la tension disparaît."),
        (r"Un pendule est lâché sans vitesse. En bas, la tension est :",
         [r"plus grande que le poids", r"égale au poids", r"plus petite que le poids"], 0, r"\(T=mg+m\dfrac{v^2}{L}\)."),
        (r"Sur un arc de cercle, pour calculer une vitesse, on utilise :",
         [r"\(v=at+v_0\)", r"le TEC", r"\(v^2-v_0^2=2ax\)"], 1, r"L'accélération n'est pas constante."),
        (r"Un solide descend un quart de cercle de rayon \(R\) avec un frottement constant \(f\). Le travail de \(\vec f\) est :",
         [r"\(-fR\)", r"\(0\)", r"\(-f\,\dfrac{\pi R}{2}\)"], 2, r"C'est la longueur de l'arc qui compte."),
    ]),
    a_retenir([
        r"Cercle : <strong>TEC pour la vitesse, puis TCI sur \(\vec n\) pour la force</strong>.",
        r"\(\vec n\) est toujours dirigé vers le centre, et \(a_n=\dfrac{v^2}{R}\).",
        r"Je regarde d'où part l'angle avant d'écrire la hauteur.",
        r"La tension et la réaction normale ne travaillent pas : elles sont perpendiculaires à la trajectoire.",
        r"Frottement sur un arc : \(W(\vec f)=-f\times\) longueur de l'arc.",
    ]),
)

# ---------------------------------------------------------------- Étape 5 : circulaires (2)
CORPS["circulaires-2"] = etape(
    qcm("entree", [
        (r"Un objet posé perd le contact avec son support quand :",
         [r"sa vitesse est nulle", r"la réaction \(R_N\) s'annule", r"son poids s'annule"], 1, r"Plus de contact, plus de réaction."),
        (r"Au sommet d'une bosse, le centre du cercle est :", [r"au-dessus de l'objet", r"devant l'objet", r"au-dessous de l'objet"], 2,
         r"\(\vec n\) est donc dirigé vers le bas."),
        (r"Un solide descend sans frottement d'une hauteur \(h\), sans vitesse au départ. Sa vitesse vérifie :",
         [r"\(v^2=2gh\)", r"\(v=2gh\)", r"\(v^2=gh\)"], 0, r"TEC : \(\frac12mv^2=mgh\)."),
    ]),
    # 1. Comprendre : une seule situation, le dôme
    r"""<h4>Un solide sur un dôme lisse</h4>
<p>Il part du sommet, presque sans vitesse. Il glisse, puis il décolle. <strong>À quel endroit ?</strong></p>
<p>Une seule idée nouvelle : <strong>une piste peut pousser, elle ne peut jamais tirer</strong>. La vidéo explique le dôme à fond, puis le looping.
Le texte en dessous garde l'essentiel.</p>
"""
    + video("dyn-cercle-bosse.mp4", "Le dôme et le looping : quand l'objet peut quitter le cercle", "6 min 49")
    + retenir(corps=p(r"Contact avec une piste : \(R_N\geq0\). Fil tendu : \(T\geq0\).", r"Au moment où il décolle : \(R_N=0\)."),
              label="La condition de contact")
    + r"""<h4>L'essentiel à l'écrit</h4>"""
    + figure("circ-dome", alt="Un solide glisse sur l'extérieur d'un dôme depuis le sommet S ; en M la réaction est vers l'extérieur, le centre O "
             "est en bas.", legende=r"Il part de \(S\) avec une vitesse presque nulle. Pas de frottement.")
    + figure("circ-dome-h", alt="La hauteur h descendue de S à M : R moins R cosinus thêta.",
             legende=r"La hauteur descendue \(h\) : \(S\) est à \(R\) au-dessus de \(O\), \(M\) à \(R\cos\theta\). Donc \(h=R-R\cos\theta\).")
    + copie(p(r"<strong>La vitesse en \(M\).</strong> TEC de \(S\) à \(M\) : \(\frac12mv^2-0=mgh+0\).",
              r"\(\vec R_N\) ne travaille pas : elle est perpendiculaire à la piste.",
              r"\(S\) est à la hauteur \(R\), \(M\) à la hauteur \(R\cos\theta\) : \(h=R(1-\cos\theta)\).",
              r"<u>\(v^2=2gR(1-\cos\theta)\)</u>."),
            "La vitesse, sur la copie")
    + copie(p(r"<strong>La réaction en \(M\).</strong> TCI : \(\vec P+\vec R_N=m\vec a\).",
              r"Le centre est en bas : \(\vec n\) est vers le bas, comme le poids.",
              r"Sur \(\vec\tau\) : \(mg\sin\theta+0=ma_\tau\).",
              r"Sur \(\vec n\) : \(mg\cos\theta-R_N=m\dfrac{v^2}{R}\).",
              r"On remplace \(v^2\) : <u>\(R_N=mg\,(3\cos\theta-2)\)</u>."),
            "La réaction, sur la copie")
    + copie(p(r"<strong>Le décollage.</strong> \(R_N=0\) : \(3\cos\theta-2=0\), donc \(\cos\theta=\dfrac23\), <u>\(\theta\approx48^\circ\)</u>. Ni la masse, ni le rayon n'interviennent.",
              r"<strong>Sa vitesse à cet instant</strong> : \(v^2=2gR\left(1-\dfrac23\right)\), donc <u>\(v=\sqrt{\dfrac{2gR}{3}}\)</u>. Pour \(R=0{,}9\ \mathrm m\) : \(v=\sqrt6\), <u>\(v\approx2{,}4\ms\)</u>. Ensuite, c'est un projectile."),
            "Le décollage, sur la copie")
    + p(r"<strong>Quel outil je prends ?</strong>", r"« Quitte la piste », « décolle » : TEC, TCI sur \(\vec n\), puis <strong>\(R_N=0\)</strong>.",
        r"« Fait le tour complet » : au sommet, <strong>\(R_N\geq0\)</strong>.",
        r"Les signes ? Regarde où est le <strong>centre</strong> : \(\vec n\) va toujours vers lui."),

    # 2. Les cas voisins
    p(r"<strong>La routine ne change pas</strong> : TEC pour la vitesse, TCI sur \(\vec\tau\) et \(\vec n\) pour la réaction, puis la condition de contact.")
    + variante("Le looping",
            figure("circ-looping", alt="Un solide part de A, à la hauteur h, et fait le tour d'un cercle vertical de rayon R. Au sommet S, le poids et la "
                   "réaction sont tous les deux vers le bas."),
            r"Au sommet, la piste est <strong>au-dessus</strong> : elle pousse vers le bas. Le centre est en bas aussi. Les deux forces sont donc vers \(\vec n\).",
            r"<br>TEC de \(A\) à \(S\) : \(\frac12mv_S^2-0=mg(h-2R)+0\).<br>TCI en \(S\) : \(\vec P+\vec R_N=m\vec a\).<br>Sur \(\vec\tau\) : \(0+0=ma_\tau\).<br>"
            r"Sur \(\vec n\) : \(mg+R_N=m\dfrac{v_S^2}{R}\).<br>\(R_N\geq0\) donne \(v_S^2\geq gR\).<br>Donc \(2g(h-2R)\geq gR\), soit \(h\geq\dfrac52R\).",
            r"Croire que \(h=2R\) suffit. Il arriverait au sommet sans vitesse, or il lui faut au moins \(v_S=\sqrt{gR}\).",
            p(r"\(m=100\ \mathrm g\), \(R=0{,}4\ \mathrm m\), \(h=1{,}2\ \mathrm m\), sans frottement.",
              r"<strong>TEC</strong> : il est descendu de \(h-2R\) : <u>\(v_S=\sqrt{2g(h-2R)}\)</u> \(=\sqrt{2\times10\times0{,}4}\), <u>\(v_S\approx2{,}8\ms\)</u>.",
              r"<strong>TCI</strong> en \(S\), sur \(\vec n\) : \(mg+R_N=m\dfrac{v_S^2}{R}\), donc <u>\(R_N=m\left(\dfrac{v_S^2}{R}-g\right)\)</u> \(=0{,}1\times(20-10)\), <u>\(R_N=1\ \mathrm N\)</u>. "
              r"C'est positif : il fait le tour.",
              r"<strong>Hauteur minimale</strong> : <u>\(h_{\min}=\dfrac52R\)</u> \(=\dfrac52\times0{,}4\), <u>\(h_{\min}=1\ \mathrm m\)</u>."))
    + variante("La voiture sur un pont en bosse", "",
            r"On connaît la vitesse : pas besoin du TEC. Au sommet, le centre est en bas, comme sur le dôme.",
            r"<br>TCI au sommet : \(\vec P+\vec R_N=m\vec a\).<br>Sur \(\vec\tau\) : \(0+0=ma_\tau\) (moteur coupé, sans frottement).<br>Sur \(\vec n\) : \(mg-R_N=m\dfrac{v^2}{R}\).<br>"
            r"Donc \(R_N=m\left(g-\dfrac{v^2}{R}\right)\) : elle pèse moins sur la route.",
            r"Écrire \(R_N=mg\) au sommet. C'est vrai seulement à l'arrêt.",
            p(r"À partir de quelle vitesse décolle-t-elle, pour \(R=40\ \mathrm m\) ?",
              r"\(R_N=0\) : <u>\(v=\sqrt{gR}\)</u> \(=\sqrt{400}\), <u>\(v=20\ms\)</u>, soit \(72\ \mathrm{km/h}\)."))
    + variante("Une boule au bout d'un fil fait le tour", "",
            r"Un fil peut tirer, il ne peut pas pousser. La condition devient \(T\geq0\) au sommet.",
            r"<br>TCI au sommet : \(\vec P+\vec T=m\vec a\).<br>Sur \(\vec n\), vers le bas : \(mg+T=m\dfrac{v_S^2}{L}\).<br>\(T\geq0\) donne \(v_S^2\geq gL\).",
            r"Chercher la vitesse au sommet et oublier la question : on la lance d'<strong>en bas</strong>. Il reste un TEC à faire.",
            p(r"Quelle vitesse \(v_B\) lui donner en bas ?",
              r"TEC du bas au sommet : \(\frac12mv_S^2-\frac12mv_B^2=-mg\times2L\), donc \(v_B^2=v_S^2+4gL\).",
              r"Avec \(v_S^2\geq gL\) : <u>\(v_B\geq\sqrt{5gL}\)</u>."))
    + volet("Pour aller plus loin (facultatif) : le pendule conique",
            figure("circ-conique", alt="Une boule au bout d'un fil de longueur L décrit un cercle horizontal ; le fil fait l'angle alpha avec la "
                   "verticale.", legende=r"La boule tourne à la vitesse angulaire \(\omega\), à hauteur constante.")
            + p(r"La boule tourne sur un cercle <strong>horizontal</strong>, à vitesse constante. Sa hauteur ne change pas : pas de TEC. On projette le TCI sur la "
                r"<strong>verticale</strong> et sur \(\vec n\), horizontal, vers \(C\).", r"Le piège : le rayon est \(r=L\sin\alpha\), pas \(L\).")
            + copie(p(r"\(m=200\ \mathrm g\), \(L=0{,}5\ \mathrm m\), \(\omega=5\ \mathrm{rad\cdot s^{-1}}\).",
              r"TCI : \(\vec P+\vec T=m\vec a\). Le mouvement est circulaire uniforme : \(\vec a\) est horizontale, vers \(C\).",
              r"Sur la verticale : \(T\cos\alpha-mg=0\). \((1)\)",
              r"Sur \(\vec n\) : \(T\sin\alpha=mr\omega^2=mL\sin\alpha\,\omega^2\), donc \(T=mL\omega^2\). \((2)\)",
              r"\((1)\) : <u>\(\cos\alpha=\dfrac{mg}{T}=\dfrac{g}{L\omega^2}\)</u>.",
              r"Application numérique : \(T=0{,}2\times0{,}5\times25\), <u>\(T=2{,}5\ \mathrm N\)</u>. \(\cos\alpha=\dfrac{2}{2{,}5}=0{,}8\), "
              r"<u>\(\alpha\approx37^\circ\)</u>.",
              r"Rayon : \(r=L\sin\alpha=0{,}5\times0{,}6=0{,}3\ \mathrm m\). Vitesse : \(v=r\omega\), <u>\(v=1{,}5\ms\)</u>."), "Exemple corrigé"))
    + volet("Pour aller plus loin (facultatif) : le virage",
            figure("circ-virage", alt="À gauche, un virage plat : le frottement f_n vers le centre fait tourner la voiture. À droite, un virage relevé : la "
                   "réaction inclinée fait tourner la voiture.")
            + p(r"L'accélération est <strong>horizontale</strong>, vers le centre du virage. On projette donc sur l'horizontale et la verticale, pas le long de la pente.")
            + copie(p(r"Une voiture de \(1000\ \mathrm{kg}\) prend un virage de rayon \(100\ \mathrm m\) à \(20\ms\).",
              r"<strong>Plat.</strong> Sur \(\vec n\) : <u>\(f_n=m\dfrac{v^2}{R}\)</u> \(=1000\times\dfrac{400}{100}\), <u>\(f_n=4000\ \mathrm N\)</u>. Sur une route mouillée, les pneus "
              r"peuvent ne pas y arriver : la voiture part tout droit.",
              r"<strong>Relevé.</strong> Sur la verticale : \(R_N\cos\alpha-mg=0\). Sur \(\vec n\) : \(R_N\sin\alpha=m\dfrac{v^2}{R}\). On divise la seconde "
              r"par la première : <u>\(\tan\alpha=\dfrac{v^2}{Rg}\)</u> \(=\dfrac{400}{100\times10}=0{,}4\), <u>\(\alpha\approx21{,}8^\circ\)</u>."), "Exemple corrigé")),

    # 3. Exercice guidé
    p(r"Un wagonnet de manège. Le schéma est celui du looping.")
    + guide(p(r"Un wagonnet de \(200\ \mathrm{kg}\) part sans vitesse d'une hauteur \(H=15\ \mathrm m\). Il arrive au bas \(B\) d'un looping de rayon "
              r"\(R=4\ \mathrm m\) et de sommet \(S\). On néglige d'abord les frottements. \(g=10\mss\).")
            + figure("circ-looping", alt="Le wagonnet part de A, passe en B puis au sommet S du looping."),
            [(r"Calcule \(v_B^2\), puis \(v_B\).", p(r"TEC entre le départ et \(B\)."),
              p(r"\(\frac12mv_B^2-0=mgH\), donc <u>\(v_B=\sqrt{2gH}\)</u> \(=\sqrt{300}\), <u>\(v_B\approx17{,}3\ms\)</u>.")),
             (r"Calcule la vitesse au sommet \(S\).", p(r"\(S\) est à la hauteur \(2R\)."),
              p(r"\(\frac12mv_S^2-0=mg(H-2R)\), donc <u>\(v_S=\sqrt{2g(H-2R)}\)</u> \(=\sqrt{140}\), <u>\(v_S\approx11{,}8\ms\)</u>.")),
             (r"Calcule la réaction en \(S\). Le wagonnet reste-t-il sur la piste ?", p(r"En \(S\), \(\vec n\) est vers le bas, comme les deux forces."),
              p(r"\(mg+R_N=m\dfrac{v_S^2}{R}\), donc <u>\(R_N=m\left(\dfrac{v_S^2}{R}-g\right)\)</u> \(=200\times(35-10)\), <u>\(R_N=5000\ \mathrm N\)</u>. Elle est positive : oui."))])
    + volet("Pour aller plus loin (facultatif) : trois questions de plus sur le wagonnet",
            "".join(p("<strong>" + q + "</strong>") + '<details class="indice"><summary>Un indice</summary><div class="prof">' + i + "</div></details>"
                    + volet("Voir la réponse", copie(r, "Réponse")) for q, i, r in [
             (r"Calcule la réaction en \(B\), juste à l'entrée du looping. Combien de fois le poids ?", p(r"En \(B\), le centre est au-dessus : \(\vec n\) vers "
              r"le haut."), p(r"\(R_N-mg=m\dfrac{v_B^2}{R}\), donc <u>\(R_N=mg+m\dfrac{v_B^2}{R}\)</u> \(=2000+200\times75\), <u>\(R_N=17\,000\ \mathrm N\)</u>, soit \(8{,}5\) fois le poids.")),
             (r"Quelle est la plus petite hauteur \(H\) qui permet de faire le tour ?", p(r"Écris \(R_N\geq0\) avec des lettres."),
              p(r"\(v_S^2\geq gR\), donc \(2g(H-2R)\geq gR\) et \(H\geq\dfrac52R\), <u>\(H_{\min}=10\ \mathrm m\)</u>.")),
             (r"En réalité, on mesure \(v_S=10\ms\). Quelle énergie les frottements ont-ils fait perdre ? Fait-il quand même le tour ?",
              p(r"Compare les énergies cinétiques en \(S\), avec et sans frottement."),
              p(r"\(\frac12m\,(v_S^2-v_S'^2)=\frac12\times200\times(140-100)\), <u>\(4000\ \mathrm J\) perdus</u>. \(v_S^2=100\gt gR=40\) : <u>oui</u>."))])),

    # 4. Seul : un moyen, un type bac ; le reste est facultatif
    exercice(1, "★★",
             p(r"<strong>Le pont.</strong> Une voiture de \(1200\ \mathrm{kg}\) passe à \(10\ms\) au sommet d'un pont en bosse de rayon \(50\ \mathrm m\). "
               r"\(g=10\mss\).", r"a) Calcule la réaction de la route.", r"b) À partir de quelle vitesse décollerait-elle ? Donne-la en \(\mathrm{km/h}\).",
               r"c) Elle passe ensuite au fond d'un creux de même rayon, à la même vitesse. Calcule la réaction."),
             p(r"Bosse : le centre est en bas. Creux : le centre est en haut. L'accélération normale est la même, son sens change."),
             p(r"\(\dfrac{v^2}{R}=\dfrac{100}{50}=2\mss\).", r"a) \(mg-R_N=m\dfrac{v^2}{R}\), donc <u>\(R_N=m\left(g-\dfrac{v^2}{R}\right)\)</u> \(=1200\times(10-2)\), <u>\(R_N=9600\ \mathrm N\)</u>.",
               r"b) \(R_N=0\) : <u>\(v=\sqrt{gR}\)</u> \(=\sqrt{500}\approx22{,}4\ms\), <u>environ \(80\ \mathrm{km/h}\)</u>.",
               r"c) \(R_N-mg=m\dfrac{v^2}{R}\), donc <u>\(R_N=m\left(g+\dfrac{v^2}{R}\right)\)</u> \(=1200\times12\), <u>\(R_N=14\,400\ \mathrm N\)</u>."))
    + exercice(2, "★★★ type bac",
               p(r"<strong>Le jouet à looping.</strong> Une voiturette de \(m=200\ \mathrm g\) est lâchée sans vitesse de \(A\), à la hauteur \(h=1{,}5\ \mathrm m\) "
                 r"au-dessus du sol. Elle fait un looping de rayon \(R=0{,}5\ \mathrm m\) (entrée et sortie en \(B\), au niveau du sol), puis roule sur un sol "
                 r"horizontal rugueux où le frottement vaut \(f=0{,}4\ \mathrm N\). Pas de frottement avant. \(g=10\mss\).")
               + figure("circ-looping", alt="La voiturette part de A à la hauteur h, fait le looping de rayon R, puis roule sur le sol.")
               + p(r"1. Exprime la vitesse en un point \(M\) du looping en fonction de \(g\), \(h\), \(R\) et \(\theta\), angle entre la verticale "
                   r"\(\overrightarrow{OB}\) et \(\overrightarrow{OM}\).",
                   r"2. Établis l'expression de la réaction \(R_N\) en \(M\).", r"3. Calcule la vitesse et la réaction au sommet \(S\). Conclus.",
                   r"4. Détermine la hauteur minimale pour faire le tour.", r"5. Sur quelle distance la voiturette s'arrête-t-elle sur le sol rugueux ?",
                   r"6. On la lâche maintenant de \(h=1\ \mathrm m\). Montre qu'elle quitte la piste avant le sommet, et calcule l'angle."),
               p(r"La hauteur de \(M\) est \(R(1-\cos\theta)\). Question 6 : cherche \(\theta\) tel que \(R_N=0\) dans l'expression de la question 2."),
               p(r"1. TEC de \(A\) à \(M\) : \(\frac12mv^2=mg\,[h-R(1-\cos\theta)]\), donc <u>\(v=\sqrt{2g\,[h-R(1-\cos\theta)]}\)</u>.",
                 r"2. TCI sur \(\vec n\) : \(R_N-mg\cos\theta=m\dfrac{v^2}{R}\). On remplace : <u>\(R_N=mg\left(\dfrac{2h}{R}+3\cos\theta-2\right)\)</u>.",
                 r"3. En \(S\), \(\theta=180^\circ\) et \(\cos\theta=-1\) : \(v_S=\sqrt{2g(h-2R)}=\sqrt{10}\), <u>\(v_S\approx3{,}2\ms\)</u>. "
                 r"\(R_N=mg\left(\dfrac{2h}{R}-5\right)=2\,(6-5)\), <u>\(R_N=2\ \mathrm N\)</u>. Elle est positive : la voiturette fait le tour.",
                 r"4. Au sommet, \(R_N\geq0\) : \(\dfrac{2h}{R}-5\geq0\), donc \(h\geq\dfrac52R\), <u>\(h_{\min}=1{,}25\ \mathrm m\)</u>.",
                 r"5. En \(B\), à la sortie : \(\frac12mv_B^2=mgh\). TEC sur le sol : \(0-mgh=-f\,d\), donc <u>\(d=\dfrac{mgh}{f}\)</u> \(=\dfrac{3}{0{,}4}\), <u>\(d=7{,}5\ \mathrm m\)</u>.",
                 r"6. \(h=1\ \mathrm m\lt1{,}25\ \mathrm m\) : elle ne peut pas faire le tour. \(R_N=0\) : \(\cos\theta=\dfrac23\left(1-\dfrac hR\right)=-\dfrac23\), "
                 r"<u>\(\theta\approx132^\circ\)</u>. Elle quitte la piste après le point à la hauteur du centre, avant le sommet."),
               p(r"Contrôle rapide de la question 2 : en \(B\), \(\theta=0\), et \(R_N=mg+\dfrac{2mgh}{R}\), c'est bien \(mg+m\dfrac{v_B^2}{R}\)."))
    + en_plus("le dôme, avec élan (★★)",
              p(r"<strong>Le dôme, avec élan.</strong> Un solide glisse sans frottement sur un dôme de rayon \(R=1\ \mathrm m\). Il part du sommet avec une "
                 r"vitesse horizontale \(v_0\). \(g=10\mss\).",
                 r"a) Montre qu'il quitte le dôme quand \(\cos\theta=\dfrac23+\dfrac{v_0^2}{3gR}\).", r"b) Calcule l'angle pour \(v_0=1\ms\).",
                 r"c) À partir de quelle vitesse \(v_0\) quitte-t-il le dôme dès le sommet ?"),
               p(r"Refais le calcul du dôme, avec \(\frac12mv_0^2\) au départ. c) Que vaut \(\theta\) au sommet ?"),
               p(r"a) TEC : \(v^2=v_0^2+2gR(1-\cos\theta)\). TCI sur \(\vec n\) : \(mg\cos\theta-R_N=m\dfrac{v^2}{R}\). Avec \(R_N=0\) : "
                 r"\(g\cos\theta=\dfrac{v_0^2}{R}+2g-2g\cos\theta\), donc \(3\cos\theta=2+\dfrac{v_0^2}{gR}\). On divise par 3.",
                 r"b) \(\cos\theta=\dfrac{2{,}1}{3}=0{,}7\), <u>\(\theta\approx45{,}6^\circ\)</u>.",
                 r"c) \(\cos\theta=1\) donne \(v_0^2=gR\), <u>\(v_0\approx3{,}2\ms\)</u>."))
    + en_plus("l'avion au bout du fil (★★)",
              p(r"<strong>L'avion au bout du fil.</strong> Un petit avion de \(100\ \mathrm g\), attaché au plafond par un fil de \(L=1\ \mathrm m\), tourne en "
                 r"cercle horizontal. Le fil fait \(60^\circ\) avec la verticale. On ne tient compte que du poids et de la tension. \(g=10\mss\).",
                 r"a) Calcule la tension du fil.", r"b) Calcule la vitesse angulaire et la durée d'un tour.",
                 r"c) Le fil casse à \(4\ \mathrm N\). Quelle vitesse angulaire ne faut-il pas dépasser ?"),
               p(r"Verticale, puis \(\vec n\). Le rayon est \(L\sin\alpha\). La durée d'un tour est \(\dfrac{2\pi}{\omega}\)."),
               p(r"a) Verticale : \(T\cos\alpha=mg\), donc <u>\(T=\dfrac{mg}{\cos\alpha}\)</u>, <u>\(T=2\ \mathrm N\)</u>.",
                 r"b) Sur \(\vec n\) : \(T\sin\alpha=mL\sin\alpha\,\omega^2\), donc \(\omega^2=\dfrac{T}{mL}=20\), "
                 r"<u>\(\omega\approx4{,}5\ \mathrm{rad\cdot s^{-1}}\)</u>. Un tour : \(\dfrac{2\pi}{4{,}47}\), <u>environ \(1{,}4\ \mathrm s\)</u>.",
                 r"c) \(mL\omega^2\leq T_{\max}\), donc \(\omega\leq\sqrt{\dfrac{T_{\max}}{mL}}=\sqrt{40}\), <u>\(\omega\leq6{,}3\ \mathrm{rad\cdot s^{-1}}\)</u>.")),

    qcm("sortie", [
        (r"Pour faire un looping de rayon \(R\) sans frottement, il faut partir d'au moins :", [r"\(2R\)", r"\(\dfrac52R\)", r"\(3R\)"], 1,
         r"Il faut encore de la vitesse au sommet : \(v_S^2\geq gR\)."),
        (r"Au sommet d'une bosse, la réaction de la route sur une voiture qui roule est :",
         [r"plus petite que le poids", r"égale au poids", r"plus grande que le poids"], 0, r"\(R_N=m\left(g-\dfrac{v^2}{R}\right)\)."),
        (r"Au sommet d'un looping, la réaction de la piste est dirigée :", [r"vers le haut", r"vers le bas", r"vers l'avant"], 1,
         r"La piste est au-dessus de l'objet, et elle ne peut que pousser."),
        (r"Un solide glisse sans frottement depuis le sommet d'un dôme. Si on double sa masse, l'angle de décollage :",
         [r"augmente", r"diminue", r"ne change pas"], 2, r"\(\cos\theta=\dfrac23\) : ni la masse, ni le rayon."),
        (r"Le calcul donne \(R_N=-3\ \mathrm N\) en un point de la piste. Cela veut dire :",
         [r"que la réaction est vers le bas", r"qu'il y a sûrement une erreur de calcul", r"que l'objet a déjà quitté la piste"], 2, r"Une piste ne peut pas tirer."),
    ]),
    a_retenir([
        r"Contact : \(R_N\geq0\). Décollage : \(R_N=0\).",
        r"Bosse : \(\vec n\) est vers le bas, \(mg\cos\theta-R_N=m\dfrac{v^2}{R}\).",
        r"Looping : au sommet, \(v_S^2\geq gR\), donc \(h\geq\dfrac52R\).",
        r"Les signes : je regarde où est le centre. \(\vec n\) va toujours vers lui.",
    ]),
)
