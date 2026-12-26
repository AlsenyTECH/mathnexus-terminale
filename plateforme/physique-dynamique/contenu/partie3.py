"""Partie 3 · Mouvements circulaires (1) et (2).

Calculs contrôlés par outils/verif_dynamique_suite.py. Sources d'inspiration : cours et séries de Wahab Diop (pendule, pistes
circulaires), fascicules TS2, bac S2 ; énoncés réécrits. Programme S2 : pas de dynamique de rotation.
"""
from moteur.blocs import a_retenir, etape, examen, exercice, qcm, retenir, video

from _fiches import fiche, guide, objectif, p, tableau, volet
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

    objectif(r"On étudie un objet qui se déplace sur un arc de cercle : une boule au bout d'un fil, un solide dans une piste creuse.",
             r"On demande presque toujours deux choses : la <strong>vitesse</strong> en un point, puis la <strong>force</strong> qui tient "
             r"l'objet sur le cercle (la tension du fil ou la réaction de la piste).",
             r"En deux temps, toujours dans cet ordre : <strong>TEC pour la vitesse, puis TCI pour la force</strong>.")
    + video("dyn-circulaires-1.mp4", "Pendule et piste creuse : la vitesse, puis la force", "4 min 23")
    + r"""<h4>Un nouveau repère : la base de Frenet</h4>
<p>Sur une ligne droite, les axes ne bougent pas. Sur un cercle, la direction du mouvement change à chaque instant. On prend donc deux
axes <strong>qui suivent l'objet</strong> :</p>
<ul>
<li>\(\vec\tau\), <strong>tangent</strong> au cercle, dans le sens du mouvement ;</li>
<li>\(\vec n\), <strong>normal</strong>, toujours dirigé <strong>vers le centre</strong>.</li>
</ul>
"""
    + figure("circ-frenet", alt="Un arc de cercle de centre O et de rayon R ; au point M, le vecteur tau est tangent et le vecteur n est "
             "dirigé vers le centre.")
    + r"""
<p>L'accélération a une composante sur chacun. \(a_\tau\) dit si la <strong>valeur</strong> de la vitesse change. \(a_n\) dit que sa
<strong>direction</strong> change : dans un cercle, elle n'est jamais nulle tant que l'objet avance.</p>
"""
    + retenir(corps=r"\[a_\tau=\frac{dv}{dt}\qquad a_n=\frac{v^2}{R}\qquad a=\sqrt{a_\tau^2+a_n^2}\]"
              r"<p>TCI projeté sur \(\vec n\) :</p>\[\sum F_n=m\,\frac{v^2}{R}\]", label="La base de Frenet")
    + r"""
<h4>Que me demande-t-on, et quel outil je prends ?</h4>"""
    + tableau(["Je cherche", "Je fais"],
              [["La vitesse en un point", "<strong>TEC</strong> depuis le départ"],
               ["La tension ou la réaction", "<strong>TCI projeté sur \\(\\vec n\\)</strong>, puis je remplace \\(v^2\\)"],
               ["L'accélération tangentielle", "<strong>TCI projeté sur \\(\\vec\\tau\\)</strong>"]])
    + p(r"Pourquoi le TEC et pas les équations horaires ? Parce que l'accélération change tout le temps : le mouvement n'est pas "
        r"uniformément varié. <strong>Les formules \(v=at+v_0\) et \(v^2-v_0^2=2ax\) sont interdites ici.</strong>")
    + examen(p(r"Garde \(v^2\) dans tes calculs, sans prendre la racine : c'est lui qui entre dans \(\dfrac{v^2}{R}\)."), label="Au bac"),

    fiche(1, "Le pendule simple",
          figure("circ-pendule", alt="Un pendule lâché de A avec l'angle theta zéro, vu en M à l'angle theta : la tension le long du fil et "
                 "le poids vertical.", legende=r"On lâche en \(A\) sans vitesse. \(B\) est le point le plus bas."),
          r"La vitesse \(v\) et la tension \(T\) quand le fil fait l'angle \(\theta\).",
          r"TEC entre \(A\) et \(M\), puis TCI sur \(\vec n\) (vers \(O\)).",
          r"\[v^2=2gL(\cos\theta-\cos\theta_0)\]\[T=mg\,(3\cos\theta-2\cos\theta_0)\]"
          r"<p>\(T\) est maximale en bas : \(\theta=0\).</p>",
          r"Écrire \(T=mg\) en bas. La boule y passe vite : le fil doit la porter <strong>et</strong> la faire tourner.",
          p(r"\(m=100\ \mathrm g\), \(L=0{,}9\ \mathrm m\), \(\theta_0=60^\circ\), \(g=10\mss\). Vitesse et tension en \(B\) ?",
            r"<strong>TEC</strong> entre \(A\) et \(B\) : \(\frac12mv_B^2-0=W(\vec P)+W(\vec T)\). \(W(\vec T)=0\), car \(\vec T\) est "
            r"perpendiculaire à la trajectoire. \(W(\vec P)=mgh\), avec \(h=L(1-\cos60^\circ)=0{,}45\ \mathrm m\).",
            r"\(v_B^2=2gh=9\), <u>\(v_B=3\ms\)</u>.",
            r"<strong>TCI</strong> en \(B\) : \(\vec P+\vec T=m\vec a\). Sur \(\vec n\), vers le haut : \(T-mg=m\dfrac{v_B^2}{L}\).",
            r"\(T=1+0{,}1\times\dfrac{9}{0{,}9}\), <u>\(T=2\ \mathrm N\)</u> : deux fois le poids."),
          volet("Démonstration, pour un angle quelconque",
                p(r"En \(A\), la boule est à \(L\cos\theta_0\) sous \(O\). En \(M\), à \(L\cos\theta\). Elle est donc descendue de "
                  r"\(h=L(\cos\theta-\cos\theta_0)\).",
                  r"TEC : \(\frac12mv^2=mgh\), donc \(v^2=2gL(\cos\theta-\cos\theta_0)\).",
                  r"TCI sur \(\vec n\) (de \(M\) vers \(O\)). Le poids fait l'angle \(\theta\) avec le prolongement du fil : sa projection est "
                  r"\(-mg\cos\theta\). Donc \(T-mg\cos\theta=m\dfrac{v^2}{L}\).",
                  r"\(T=mg\cos\theta+2mg(\cos\theta-\cos\theta_0)=mg\,(3\cos\theta-2\cos\theta_0)\)."))
          + volet("Et l'accélération ?",
                  p(r"Sur \(\vec\tau\), pendant la descente : \(mg\sin\theta=ma_\tau\), donc \(a_\tau=g\sin\theta\).",
                    r"Au départ : \(v=0\), donc \(a_n=0\), et \(a=g\sin\theta_0\), tangente. En bas : \(a_\tau=0\), et "
                    r"\(a=\dfrac{v_B^2}{L}\), vers \(O\).")))
    + fiche(2, "Descendre un quart de cercle",
            figure("circ-quart", alt="Un solide descend l'intérieur d'un quart de cercle, du point A à la hauteur du centre jusqu'au point le "
                   "plus bas B.", legende=r"Ici, \(\theta\) est compté depuis l'horizontale \(OA\)."),
            r"La vitesse et la réaction en \(M\), puis en \(B\).", r"TEC, puis TCI sur \(\vec n\).",
            r"\[v^2=2gR\sin\theta\qquad R_N=3mg\sin\theta\]<p>En bas : \(v_B=\sqrt{2gR}\) et \(R_N=3mg\).</p>",
            r"Réciter la formule du pendule. Ici l'angle part de l'horizontale : c'est un sinus. Regarde toujours <strong>d'où part "
            r"l'angle</strong> sur le schéma.",
            p(r"\(m=200\ \mathrm g\), \(R=0{,}8\ \mathrm m\), départ de \(A\) sans vitesse, sans frottement.",
              r"<strong>TEC</strong> de \(A\) à \(M\) : \(\frac12mv^2=mgh+0\). La hauteur descendue est \(h=R\sin\theta\) (dans le triangle rectangle "
              r"d'hypoténuse \(OM=R\)). Donc \(v^2=2gR\sin\theta\).",
              r"<strong>TCI</strong> sur \(\vec n\), vers \(O\) : \(R_N-mg\sin\theta=m\dfrac{v^2}{R}=2mg\sin\theta\), donc \(R_N=3mg\sin\theta\).",
              r"<strong>En \(B\)</strong>, \(\sin90^\circ=1\) : \(v_B=\sqrt{16}\), <u>\(v_B=4\ms\)</u> et <u>\(R_N=6\ \mathrm N\)</u>."))
    + fiche(3, "Monter sur un arc",
            figure("circ-montee", alt="Un solide arrive en B avec la vitesse v_B et monte sur un arc de cercle ; en M le rayon fait l'angle "
                   "theta avec la verticale."),
            r"La vitesse et la réaction en \(M\), puis la hauteur atteinte.", r"TEC depuis \(B\), puis TCI sur \(\vec n\).",
            r"\[v^2=v_B^2-2gR(1-\cos\theta)\]\[R_N=m\,\frac{v_B^2}{R}+mg\,(3\cos\theta-2)\]",
            r"Oublier la vitesse de départ. En \(B\), l'objet est lancé : \(\frac12mv_B^2\) n'est pas nul.",
            p(r"\(m=200\ \mathrm g\), \(R=1\ \mathrm m\), \(v_B=4\ms\), sans frottement. Que se passe-t-il à \(\theta=60^\circ\) ?",
              r"<strong>TEC</strong> : \(\frac12mv^2-\frac12mv_B^2=-mgh\), négatif car il monte, avec \(h=R(1-\cos\theta)=0{,}5\ \mathrm m\).",
              r"\(v^2=16-10=6\), <u>\(v\approx2{,}4\ms\)</u>.",
              r"<strong>TCI</strong> sur \(\vec n\) : \(R_N-mg\cos\theta=m\dfrac{v^2}{R}\), donc \(R_N=1+1{,}2\), <u>\(R_N=2{,}2\ \mathrm N\)</u>.",
              r"<strong>Jusqu'où monte-t-il ?</strong> \(v=0\) : \(h=\dfrac{v_B^2}{2g}=0{,}8\ \mathrm m\). \(\cos\theta=1-\dfrac{0{,}8}{1}=0{,}2\), "
              r"<u>\(\theta\approx78^\circ\)</u>. Il s'arrête, puis redescend."),
            volet("Démonstration de \\(R_N\\)",
                  p(r"\(R_N=mg\cos\theta+m\dfrac{v^2}{R}=mg\cos\theta+m\dfrac{v_B^2}{R}-2mg(1-\cos\theta)\). On regroupe les termes en \(mg\) : "
                    r"\(\cos\theta-2+2\cos\theta=3\cos\theta-2\).")))
    + fiche(4, "L'arc avec frottement",
            figure("circ-quart", alt="Le même quart de cercle, cette fois avec un frottement.",
                   legende=r"Même piste. On mesure cette fois \(v_B=3\ms\) au lieu de \(4\ms\)."),
            r"La valeur \(f\) du frottement, supposée constante.", r"Le TEC, avec le travail de \(\vec f\).",
            r"<p>\(\vec f\) est opposé au déplacement tout le long de l'arc :</p>\[W(\vec f)=-f\times\text{longueur de l'arc}\]"
            r"<p>Arc d'angle \(\theta\) en radians : \(R\theta\). Quart de cercle : \(\dfrac{\pi R}{2}\).</p>",
            r"Prendre la hauteur, ou la corde \(AB\), à la place de la longueur de l'arc.",
            p(r"\(m=200\ \mathrm g\), \(R=0{,}8\ \mathrm m\), \(v_A=0\), \(v_B=3\ms\).",
              r"TEC de \(A\) à \(B\) : \(\frac12mv_B^2-0=mgR+0-f\,\dfrac{\pi R}{2}\).",
              r"\(0{,}9=1{,}6-1{,}257\,f\), donc \(f=\dfrac{0{,}7}{1{,}257}\), <u>\(f\approx0{,}56\ \mathrm N\)</u>.",
              r"Réaction normale en \(B\) : \(R_N=mg+m\dfrac{v_B^2}{R}=2+2{,}25\), <u>\(R_N=4{,}25\ \mathrm N\)</u>. La formule \(3mg\) ne marche "
              r"plus : elle supposait l'absence de frottement.")),

    p(r"Une balançoire : c'est un pendule. À chaque question, demande-toi : une <strong>vitesse</strong> (TEC) ou une "
      r"<strong>force</strong> (TCI) ?")
    + guide(p(r"Une enfant de \(25\ \mathrm{kg}\) est assise sur une balançoire. On remplace les deux cordes par un seul fil de longueur "
              r"\(L=2\ \mathrm m\). On la lâche sans vitesse, le fil faisant avec la verticale un angle \(\theta_0\) tel que "
              r"\(\cos\theta_0=0{,}8\) et \(\sin\theta_0=0{,}6\). On néglige l'air et on prend \(g=10\mss\).")
            + figure("circ-pendule", alt="Le pendule lâché de A, qui passe en M puis en B."),
            [(r"Calcule sa vitesse au point le plus bas \(B\).", p(r"TEC. De quelle hauteur descend-elle ? \(h=L-L\cos\theta_0\)."),
              p(r"\(h=2\,(1-0{,}8)=0{,}4\ \mathrm m\). TEC : \(\frac12mv_B^2-0=mgh+0\), donc \(v_B^2=8\), <u>\(v_B\approx2{,}8\ms\)</u>.")),
             (r"Calcule la tension du fil en \(B\).", p(r"TCI sur \(\vec n\), vers le haut. Utilise \(v_B^2=8\)."),
              p(r"\(T-mg=m\dfrac{v_B^2}{L}\), donc \(T=250+25\times4\), <u>\(T=350\ \mathrm N\)</u>.")),
             (r"Calcule la tension juste au moment du lâcher.", p(r"Quelle est la vitesse à cet instant ? Que devient \(\dfrac{v^2}{L}\) ?"),
              p(r"\(v=0\), donc \(a_n=0\) : \(T-mg\cos\theta_0=0\), <u>\(T=200\ \mathrm N\)</u>.")),
             (r"Calcule l'accélération au lâcher, puis en \(B\). Donne sa direction.", p(r"Au lâcher : projette sur \(\vec\tau\). En \(B\), le poids "
              r"et la tension sont sur \(\vec n\)."),
              p(r"Au lâcher : \(ma_\tau=mg\sin\theta_0\), <u>\(a=6\mss\)</u>, tangente au cercle.",
                r"En \(B\) : \(a_\tau=0\) et \(a_n=\dfrac{8}{2}\), <u>\(a=4\mss\)</u>, verticale vers \(O\).")),
             (r"Établis l'expression de \(T\) pour un angle \(\theta\) quelconque. Où est-elle maximale ?",
              p(r"Refais les questions 1 et 2 avec des lettres : \(h=L(\cos\theta-\cos\theta_0)\)."),
              p(r"\(v^2=2gL(\cos\theta-\cos\theta_0)\) et \(T-mg\cos\theta=m\dfrac{v^2}{L}\), donc "
                r"<u>\(T=mg\,(3\cos\theta-2\cos\theta_0)\)</u>. Elle est maximale quand \(\cos\theta=1\) : en \(B\). Contrôle : "
                r"\(250\times(3-1{,}6)=350\ \mathrm N\).")),
             (r"La corde casse au-dessus de \(400\ \mathrm N\). Quel angle de départ ne faut-il pas dépasser ?",
              p(r"Écris \(T\) en \(B\) avec l'angle inconnu, puis \(T\leq400\)."),
              p(r"\(250\,(3-2\cos\theta_0)\leq400\), donc \(\cos\theta_0\geq0{,}7\), <u>\(\theta_0\leq45{,}6^\circ\)</u>."))]),

    exercice(1, "★",
             p(r"<strong>La voiture dans le virage.</strong> Une voiture roule sur une route circulaire de rayon \(R=100\ \mathrm m\).",
               r"a) Elle roule à vitesse constante, \(20\ms\). Son accélération est-elle nulle ? Calcule-la.",
               r"b) À un instant, elle roule à \(20\ms\) et sa vitesse augmente de \(3\ms\) par seconde. Calcule l'accélération totale."),
             p(r"Vitesse « constante » veut dire : la valeur ne change pas. Et la direction ?"),
             p(r"a) Non : la direction de la vitesse change. \(a_\tau=0\) et \(a_n=\dfrac{20^2}{100}\), <u>\(a=4\mss\), vers le centre</u>.",
               r"b) \(a_\tau=3\mss\) et \(a_n=4\mss\) : \(a=\sqrt{9+16}\), <u>\(a=5\mss\)</u>."))
    + exercice(2, "★★",
               p(r"<strong>La bille dans le bol.</strong> Une bille de \(20\ \mathrm g\) est lâchée sans vitesse du bord d'un bol en forme de "
                 r"demi-sphère, de rayon \(R=45\ \mathrm{cm}\). Pas de frottement, \(g=10\mss\).",
                 r"a) Calcule sa vitesse au fond.", r"b) Calcule la réaction du bol au fond. Compare-la au poids.",
                 r"c) Pour quel angle \(\theta\), compté depuis l'horizontale, la réaction vaut-elle la moitié de cette valeur ?"),
               p(r"C'est la fiche 2. Refais la démonstration : elle tient en quatre lignes."),
               p(r"a) TEC : \(v^2=2gR=9\), <u>\(v=3\ms\)</u>.",
                 r"b) TCI sur \(\vec n\) : \(R_N=mg+m\dfrac{v^2}{R}=0{,}2+0{,}4\), <u>\(R_N=0{,}6\ \mathrm N\)</u>, trois fois le poids.",
                 r"c) \(R_N=3mg\sin\theta\). La moitié : \(\sin\theta=0{,}5\), <u>\(\theta=30^\circ\)</u>."))
    + exercice(3, "★★",
               p(r"<strong>Le clou.</strong> Une boule de \(100\ \mathrm g\), au bout d'un fil de \(L=1{,}6\ \mathrm m\), est lâchée sans vitesse "
                 r"quand le fil fait \(60^\circ\) avec la verticale. Un clou est planté en \(C\), à \(0{,}8\ \mathrm m\) sous \(O\). Quand le fil "
                 r"devient vertical, il touche le clou, et la boule continue sur un cercle plus petit. \(g=10\mss\).")
               + figure("circ-clou", alt="Le pendule lâché de A ; le fil heurte un clou C au milieu, la boule remonte jusqu'en D.")
               + p(r"a) Calcule la vitesse en \(B\).", r"b) Calcule la tension juste avant, puis juste après le contact avec le clou.",
                   r"c) Jusqu'où la boule remonte-t-elle ?"),
               p(r"Le clou ne change pas la vitesse : la force qu'il exerce sur le fil ne travaille pas. Qu'est-ce qui change dans "
                 r"\(\dfrac{v^2}{R}\) ?"),
               p(r"a) \(h=1{,}6\,(1-0{,}5)=0{,}8\ \mathrm m\). TEC : \(v_B^2=2gh=16\), <u>\(v_B=4\ms\)</u>.",
                 r"b) Avant, rayon \(1{,}6\ \mathrm m\) : \(T=1+0{,}1\times\dfrac{16}{1{,}6}\), <u>\(T=2\ \mathrm N\)</u>. Après, rayon "
                 r"\(0{,}8\ \mathrm m\) : \(T'=1+0{,}1\times\dfrac{16}{0{,}8}\), <u>\(T'=3\ \mathrm N\)</u>. La tension augmente d'un coup.",
                 r"c) TEC jusqu'à l'arrêt : \(h'=\dfrac{v_B^2}{2g}=0{,}8\ \mathrm m\), la même hauteur qu'au départ. C'est aussi le nouveau rayon : "
                 r"<u>la boule monte jusqu'en \(D\), à la hauteur du clou</u>, fil horizontal."))
    + exercice(4, "★★★ type bac",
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
                 r"Entre \(A\) et \(B\), seule \(\vec F\) travaille : \(\frac12mv_B^2=F\,AB=10\ \mathrm J\), donc \(v_B^2=40\), "
                 r"<u>\(v_B\approx6{,}3\ms\)</u>.",
                 r"2. Entre \(B\) et \(M\) : \(\frac12mv^2-\frac12mv_B^2=-mgR(1-\cos\theta)\), donc "
                 r"<u>\(v=\sqrt{v_B^2-2gR(1-\cos\theta)}\)</u>.",
                 r"3. TCI en \(M\) : \(\vec P+\vec R_N=m\vec a\). Sur \(\vec n\), vers \(O\) : \(R_N-mg\cos\theta=m\dfrac{v^2}{R}\). On remplace "
                 r"\(v^2\) : \(R_N=mg\cos\theta+m\dfrac{v_B^2}{R}-2mg+2mg\cos\theta\), d'où le résultat.",
                 r"4. En \(C\), \(\theta=90^\circ\) : \(v_C^2=40-20=20\), <u>\(v_C\approx4{,}5\ms\)</u>. \(R_N=20-10\), <u>\(R_N=10\ \mathrm N\)</u>.",
                 r"5. Sa vitesse est verticale : il monte en ligne droite, soumis à son seul poids. \(h'=\dfrac{v_C^2}{2g}=1\ \mathrm m\) au-dessus de "
                 r"\(C\), soit <u>\(2\ \mathrm m\) au-dessus de \(AB\)</u>.",
                 r"6. Il faut \(v_C^2\geq0\), donc \(v_B^2\geq2gR=20\). \(F\,AB=\frac12\times0{,}5\times20=5\ \mathrm J\), "
                 r"<u>\(F_{\min}=2{,}5\ \mathrm N\)</u>."),
               p(r"« Montre que » : le résultat est donné. Ce qui est noté, c'est le chemin : schéma, TCI en vecteurs, projection, remplacement.")),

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
        (r"Dans un mouvement circulaire uniforme de rayon \(r\) et de vitesse angulaire \(\omega\) :",
         [r"\(a_n=r\omega^2\)", r"\(a_n=r\omega\)", r"\(a_n=0\)"], 0, r"\(v=r\omega\), donc \(\dfrac{v^2}{r}=r\omega^2\)."),
    ]),
    objectif(r"On étudie les cas où l'objet <strong>peut quitter sa trajectoire</strong> : la bosse, le looping. Puis les cercles horizontaux : le "
             r"pendule conique et le virage.",
             r"Les questions sont : à quel endroit décolle-t-il ? De quelle hauteur faut-il partir pour réussir le tour ? À quelle vitesse prendre "
             r"le virage ?",
             r"Avec les mêmes outils que l'étape précédente. Une seule idée nouvelle : <strong>l'objet touche la piste tant que "
             r"\(R_N\geq0\)</strong>.")
    + video("dyn-circulaires-2.mp4", "La bosse, le looping et le virage", "4 min 15")
    + r"""
<h4>Que me demande-t-on, et quel outil je prends ?</h4>"""
    + tableau(["La question", "Ce que j'écris"],
              [["« Quitte la piste », « décolle »", "TEC, TCI sur \\(\\vec n\\), puis <strong>\\(R_N=0\\)</strong>"],
               ["« Fait le tour complet »", "Au sommet : <strong>\\(R_N\\geq0\\)</strong> (ou \\(T\\geq0\\))"],
               ["Cercle horizontal, vitesse constante", "TCI sur la <strong>verticale</strong> et sur <strong>\\(\\vec n\\)</strong>. Pas de TEC : la "
                "hauteur et la vitesse ne changent pas"]])
    + p(r"<strong>Pourquoi \(R_N\geq0\) ?</strong> Une piste peut pousser l'objet, jamais le tirer. Si le calcul donne \(R_N\lt0\), cela veut dire que "
        r"la piste devrait le retenir. Elle ne le peut pas : l'objet est déjà parti.",
        r"<strong>Une vitesse nulle au sommet du looping ne suffit pas.</strong> C'est l'erreur la plus fréquente. Bien avant d'arriver là, l'objet "
        r"serait tombé.")
    + retenir(corps=p(r"Contact avec une piste : \(R_N\geq0\). Fil tendu : \(T\geq0\).", r"À la limite, on écrit l'égalité : \(R_N=0\) ou \(T=0\)."),
              label="La condition de contact"),

    fiche(1, "La bosse et le décollage",
          figure("circ-dome", alt="Un solide glisse sur l'extérieur d'un dôme depuis le sommet S ; en M la réaction est vers l'extérieur, le centre O "
                 "est en bas.", legende=r"Il part de \(S\) avec une vitesse presque nulle. Pas de frottement."),
          r"L'angle où il quitte le dôme.", r"TEC, TCI sur \(\vec n\) (vers \(O\), donc vers l'intérieur), puis \(R_N=0\).",
          r"\[v^2=2gR(1-\cos\theta)\qquad R_N=mg\,(3\cos\theta-2)\]"
          r"<p>Décollage : \(\cos\theta=\dfrac23\), soit \(\theta\approx48^\circ\), <strong>quels que soient \(m\) et \(R\)</strong>.</p>",
          r"Le signe. Sur une bosse, c'est le poids qui est vers le centre : \(mg\cos\theta-R_N=m\dfrac{v^2}{R}\). Dans un creux, c'était l'inverse.",
          p(r"\(R=0{,}9\ \mathrm m\).",
            r"<strong>TEC</strong> de \(S\) à \(M\) : \(\frac12mv^2-0=mgh+0\), avec \(h=R-R\cos\theta\). Donc \(v^2=2gR(1-\cos\theta)\).",
            r"<strong>TCI</strong> sur \(\vec n\) : \(mg\cos\theta-R_N=m\dfrac{v^2}{R}=2mg(1-\cos\theta)\), donc \(R_N=mg\,(3\cos\theta-2)\).",
            r"<strong>Décollage</strong> : \(R_N=0\), \(\cos\theta=\dfrac23\), <u>\(\theta\approx48{,}2^\circ\)</u>.",
            r"Vitesse à cet instant : \(v^2=2\times10\times0{,}9\times\dfrac13=6\), <u>\(v\approx2{,}4\ms\)</u>. Ensuite, c'est un projectile."),
          volet("La voiture sur un pont en dos d'âne",
                p(r"Au sommet, à la vitesse \(v\) : \(mg-R_N=m\dfrac{v^2}{R}\), donc \(R_N=m\left(g-\dfrac{v^2}{R}\right)\) : elle pèse moins sur la route.",
                  r"Elle décolle si \(v\geq\sqrt{gR}\). Pour \(R=40\ \mathrm m\) : \(20\ms\), soit \(72\ \mathrm{km/h}\).")))
    + fiche(2, "Le looping",
            figure("circ-looping", alt="Un solide part de A, à la hauteur h, et fait le tour d'un cercle vertical de rayon R. Au sommet S, le poids et la "
                   "réaction sont tous les deux vers le bas."),
            r"La hauteur de départ minimale pour faire le tour.", r"TEC de \(A\) à \(S\), TCI sur \(\vec n\) en \(S\), puis \(R_N\geq0\).",
            r"\[v_S^2=2g(h-2R)\qquad R_N=m\left(\frac{v_S^2}{R}-g\right)\]\[h\geq\tfrac52R\]",
            r"Croire que \(h=2R\) suffit. Il arriverait au sommet sans vitesse, or il lui faut au moins \(v_S=\sqrt{gR}\).",
            p(r"\(m=100\ \mathrm g\), \(R=0{,}4\ \mathrm m\), \(h=1{,}2\ \mathrm m\), sans frottement.",
              r"<strong>TEC</strong> de \(A\) à \(S\) : il est descendu de \(h-2R=0{,}4\ \mathrm m\). \(v_S^2=2\times10\times0{,}4=8\), "
              r"<u>\(v_S\approx2{,}8\ms\)</u>.",
              r"<strong>TCI</strong> en \(S\). Le centre est en dessous, \(\vec n\) est vers le bas, et les deux forces aussi : "
              r"\(mg+R_N=m\dfrac{v_S^2}{R}\).",
              r"\(R_N=0{,}1\times(20-10)\), <u>\(R_N=1\ \mathrm N\)</u>. C'est positif : il touche la piste, il fait le tour.",
              r"<strong>Hauteur minimale</strong> : \(R_N\geq0\) donne \(v_S^2\geq gR\), soit \(2g(h-2R)\geq gR\), donc \(h\geq\dfrac52R\). Ici, "
              r"<u>\(h_{\min}=1\ \mathrm m\)</u>."),
            volet("Avec un fil à la place de la piste",
                  p(r"Une boule au bout d'un fil lancée du bas avec \(v_B\) : au sommet, \(mg+T=m\dfrac{v_S^2}{L}\) et \(T\geq0\) donne encore "
                    r"\(v_S^2\geq gL\).", r"TEC du bas au sommet : \(v_B^2=v_S^2+4gL\), donc \(v_B\geq\sqrt{5gL}\).")))
    + fiche(3, "Le pendule conique",
            figure("circ-conique", alt="Une boule au bout d'un fil de longueur L décrit un cercle horizontal ; le fil fait l'angle alpha avec la "
                   "verticale.", legende=r"La boule tourne à la vitesse angulaire \(\omega\), à hauteur constante."),
            r"L'angle \(\alpha\) et la tension.", r"TCI, projeté sur la <strong>verticale</strong> et sur \(\vec n\) (horizontal, vers \(C\)).",
            r"\[\cos\alpha=\frac{g}{L\omega^2}\qquad T=\frac{mg}{\cos\alpha}=mL\omega^2\]"
            r"<p>Le fil ne s'écarte que si \(\omega\gt\sqrt{\dfrac gL}\).</p>",
            r"Prendre \(L\) pour rayon. Le cercle a pour centre \(C\), pas \(O\) : son rayon est \(r=L\sin\alpha\).",
            p(r"\(m=200\ \mathrm g\), \(L=0{,}5\ \mathrm m\), \(\omega=5\ \mathrm{rad\cdot s^{-1}}\).",
              r"TCI : \(\vec P+\vec T=m\vec a\). Le mouvement est circulaire uniforme : \(\vec a\) est horizontale, vers \(C\).",
              r"Sur la verticale : \(T\cos\alpha-mg=0\). \((1)\)",
              r"Sur \(\vec n\) : \(T\sin\alpha=mr\omega^2=mL\sin\alpha\,\omega^2\), donc \(T=mL\omega^2\). \((2)\)",
              r"\((2)\) : \(T=0{,}2\times0{,}5\times25\), <u>\(T=2{,}5\ \mathrm N\)</u>. \((1)\) : \(\cos\alpha=\dfrac{2}{2{,}5}=0{,}8\), "
              r"<u>\(\alpha\approx37^\circ\)</u>.",
              r"Rayon : \(r=0{,}5\times0{,}6=0{,}3\ \mathrm m\). Vitesse : \(v=r\omega\), <u>\(v=1{,}5\ms\)</u>."),
            volet("Pourquoi une vitesse minimale ?",
                  p(r"Un cosinus est plus petit que 1 : il faut \(\dfrac{g}{L\omega^2}\lt1\), donc \(\omega\gt\sqrt{\dfrac gL}\).",
                    r"En dessous, on a simplifié par \(\sin\alpha\) alors qu'il est nul : le fil reste vertical. Ici, la limite est "
                    r"\(\sqrt{20}\approx4{,}5\ \mathrm{rad\cdot s^{-1}}\).")))
    + fiche(4, "Le virage",
            figure("circ-virage", alt="À gauche, un virage plat : le frottement f_n vers le centre fait tourner la voiture. À droite, un virage relevé : la "
                   "réaction inclinée fait tourner la voiture."),
            r"La force qui fait tourner, ou l'angle à donner à la route.", r"TCI sur la verticale et sur \(\vec n\), horizontal, vers le centre.",
            r"<p>Virage plat : c'est le frottement des pneus, \(f_n=m\dfrac{v^2}{R}\).</p>"
            r"<p>Virage relevé, sans compter sur le frottement :</p>\[\tan\alpha=\frac{v^2}{Rg}\]",
            r"Prendre les axes le long de la pente. L'accélération est <strong>horizontale</strong> : les axes doivent être l'horizontale et la verticale. "
            r"C'est pour cela qu'ici \(R_N\neq mg\cos\alpha\).",
            p(r"Une voiture de \(1000\ \mathrm{kg}\) prend un virage de rayon \(100\ \mathrm m\) à \(20\ms\).",
              r"<strong>Plat.</strong> Sur \(\vec n\) : \(f_n=1000\times\dfrac{400}{100}\), <u>\(f_n=4000\ \mathrm N\)</u>. Sur une route mouillée, les pneus "
              r"peuvent ne pas y arriver : la voiture part tout droit.",
              r"<strong>Relevé.</strong> Sur la verticale : \(R_N\cos\alpha-mg=0\). Sur \(\vec n\) : \(R_N\sin\alpha=m\dfrac{v^2}{R}\). On divise la seconde "
              r"par la première : \(\tan\alpha=\dfrac{400}{100\times10}=0{,}4\), <u>\(\alpha\approx21{,}8^\circ\)</u>.")),

    p(r"Un wagonnet de manège. Le schéma est celui de la fiche 2.")
    + guide(p(r"Un wagonnet de \(200\ \mathrm{kg}\) part sans vitesse d'une hauteur \(H=15\ \mathrm m\). Il arrive au bas \(B\) d'un looping de rayon "
              r"\(R=4\ \mathrm m\) et de sommet \(S\). On néglige d'abord les frottements. \(g=10\mss\).")
            + figure("circ-looping", alt="Le wagonnet part de A, passe en B puis au sommet S du looping."),
            [(r"Calcule \(v_B^2\), puis \(v_B\).", p(r"TEC entre le départ et \(B\)."),
              p(r"\(\frac12mv_B^2-0=mgH\), donc \(v_B^2=300\), <u>\(v_B\approx17{,}3\ms\)</u>.")),
             (r"Calcule la réaction en \(B\), juste à l'entrée du looping. Combien de fois le poids ?", p(r"En \(B\), le centre est au-dessus : \(\vec n\) vers "
              r"le haut."), p(r"\(R_N-mg=m\dfrac{v_B^2}{R}\), donc \(R_N=2000+200\times75\), <u>\(R_N=17\,000\ \mathrm N\)</u>, soit \(8{,}5\) fois le poids.")),
             (r"Calcule la vitesse au sommet \(S\).", p(r"\(S\) est à la hauteur \(2R\)."),
              p(r"\(v_S^2=2g(H-2R)=20\times7=140\), <u>\(v_S\approx11{,}8\ms\)</u>.")),
             (r"Calcule la réaction en \(S\). Le wagonnet reste-t-il sur la piste ?", p(r"En \(S\), \(\vec n\) est vers le bas, comme les deux forces."),
              p(r"\(mg+R_N=m\dfrac{v_S^2}{R}\), donc \(R_N=200\times(35-10)\), <u>\(R_N=5000\ \mathrm N\)</u>. Elle est positive : oui.")),
             (r"Quelle est la plus petite hauteur \(H\) qui permet de faire le tour ?", p(r"Écris \(R_N\geq0\) avec des lettres."),
              p(r"\(v_S^2\geq gR\), donc \(2g(H-2R)\geq gR\) et \(H\geq\dfrac52R\), <u>\(H_{\min}=10\ \mathrm m\)</u>.")),
             (r"En réalité, on mesure \(v_S=10\ms\). Quelle énergie les frottements ont-ils fait perdre ? Fait-il quand même le tour ?",
              p(r"Compare les énergies cinétiques en \(S\), avec et sans frottement."),
              p(r"\(\frac12\times200\times(140-100)\), <u>\(4000\ \mathrm J\) perdus</u>. \(v_S^2=100\gt gR=40\) : <u>oui</u>."))]),

    exercice(1, "★",
             p(r"<strong>Le pont.</strong> Une voiture de \(1200\ \mathrm{kg}\) passe à \(10\ms\) au sommet d'un pont en bosse de rayon \(50\ \mathrm m\). "
               r"\(g=10\mss\).", r"a) Calcule la réaction de la route.", r"b) À partir de quelle vitesse décollerait-elle ? Donne-la en \(\mathrm{km/h}\).",
               r"c) Elle passe ensuite au fond d'un creux de même rayon, à la même vitesse. Calcule la réaction."),
             p(r"Bosse : le centre est en bas. Creux : le centre est en haut. L'accélération normale est la même, son sens change."),
             p(r"\(\dfrac{v^2}{R}=\dfrac{100}{50}=2\mss\).", r"a) \(mg-R_N=m\dfrac{v^2}{R}\), donc \(R_N=1200\times(10-2)\), <u>\(R_N=9600\ \mathrm N\)</u>.",
               r"b) \(R_N=0\) : \(v=\sqrt{gR}=\sqrt{500}\approx22{,}4\ms\), <u>environ \(80\ \mathrm{km/h}\)</u>.",
               r"c) \(R_N-mg=m\dfrac{v^2}{R}\), donc \(R_N=1200\times12\), <u>\(R_N=14\,400\ \mathrm N\)</u>."))
    + exercice(2, "★★",
               p(r"<strong>Le dôme, avec élan.</strong> Un solide glisse sans frottement sur un dôme de rayon \(R=1\ \mathrm m\). Il part du sommet avec une "
                 r"vitesse horizontale \(v_0\). \(g=10\mss\).",
                 r"a) Montre qu'il quitte le dôme quand \(\cos\theta=\dfrac23+\dfrac{v_0^2}{3gR}\).", r"b) Calcule l'angle pour \(v_0=1\ms\).",
                 r"c) À partir de quelle vitesse \(v_0\) quitte-t-il le dôme dès le sommet ?"),
               p(r"Refais la fiche 1, avec \(\frac12mv_0^2\) au départ. c) Que vaut \(\theta\) au sommet ?"),
               p(r"a) TEC : \(v^2=v_0^2+2gR(1-\cos\theta)\). TCI sur \(\vec n\) : \(mg\cos\theta-R_N=m\dfrac{v^2}{R}\). Avec \(R_N=0\) : "
                 r"\(g\cos\theta=\dfrac{v_0^2}{R}+2g-2g\cos\theta\), donc \(3\cos\theta=2+\dfrac{v_0^2}{gR}\). On divise par 3.",
                 r"b) \(\cos\theta=\dfrac{2{,}1}{3}=0{,}7\), <u>\(\theta\approx45{,}6^\circ\)</u>.",
                 r"c) \(\cos\theta=1\) donne \(v_0^2=gR\), <u>\(v_0\approx3{,}2\ms\)</u>."))
    + exercice(3, "★★",
               p(r"<strong>L'avion au bout du fil.</strong> Un petit avion de \(100\ \mathrm g\), attaché au plafond par un fil de \(L=1\ \mathrm m\), tourne en "
                 r"cercle horizontal. Le fil fait \(60^\circ\) avec la verticale. On ne tient compte que du poids et de la tension. \(g=10\mss\).",
                 r"a) Calcule la tension du fil.", r"b) Calcule la vitesse angulaire et la durée d'un tour.",
                 r"c) Le fil casse à \(4\ \mathrm N\). Quelle vitesse angulaire ne faut-il pas dépasser ?"),
               p(r"Verticale, puis \(\vec n\). Le rayon est \(L\sin\alpha\). La durée d'un tour est \(\dfrac{2\pi}{\omega}\)."),
               p(r"a) Verticale : \(T\cos60^\circ=mg\), <u>\(T=2\ \mathrm N\)</u>.",
                 r"b) Sur \(\vec n\) : \(T\sin\alpha=mL\sin\alpha\,\omega^2\), donc \(\omega^2=\dfrac{T}{mL}=20\), "
                 r"<u>\(\omega\approx4{,}5\ \mathrm{rad\cdot s^{-1}}\)</u>. Un tour : \(\dfrac{2\pi}{4{,}47}\), <u>environ \(1{,}4\ \mathrm s\)</u>.",
                 r"c) \(mL\omega^2\leq4\), donc \(\omega^2\leq40\), <u>\(\omega\leq6{,}3\ \mathrm{rad\cdot s^{-1}}\)</u>."))
    + exercice(4, "★★★ type bac",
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
                 r"3. En \(S\), \(\theta=180^\circ\) et \(\cos\theta=-1\) : \(v_S^2=20\,(1{,}5-1)=10\), <u>\(v_S\approx3{,}2\ms\)</u>. "
                 r"\(R_N=2\,(6-3-2)\), <u>\(R_N=2\ \mathrm N\)</u>. Elle est positive : la voiturette fait le tour.",
                 r"4. Au sommet, \(R_N\geq0\) : \(\dfrac{2h}{R}-5\geq0\), donc \(h\geq\dfrac52R\), <u>\(h_{\min}=1{,}25\ \mathrm m\)</u>.",
                 r"5. En \(B\), à la sortie : \(\frac12mv_B^2=mgh=3\ \mathrm J\). TEC sur le sol : \(0-3=-0{,}4\,d\), <u>\(d=7{,}5\ \mathrm m\)</u>.",
                 r"6. \(h=1\ \mathrm m\lt1{,}25\ \mathrm m\) : elle ne peut pas faire le tour. \(R_N=0\) : \(4+3\cos\theta-2=0\), donc \(\cos\theta=-\dfrac23\), "
                 r"<u>\(\theta\approx132^\circ\)</u>. Elle quitte la piste après le point à la hauteur du centre, avant le sommet."),
               p(r"Contrôle rapide de la question 2 : en \(B\), \(\theta=0\), et \(R_N=mg+\dfrac{2mgh}{R}\), c'est bien \(mg+m\dfrac{v_B^2}{R}\).")),

    qcm("sortie", [
        (r"Pour faire un looping de rayon \(R\) sans frottement, il faut partir d'au moins :", [r"\(2R\)", r"\(\dfrac52R\)", r"\(3R\)"], 1,
         r"Il faut encore de la vitesse au sommet : \(v_S^2\geq gR\)."),
        (r"Au sommet d'une bosse, la réaction de la route sur une voiture qui roule est :",
         [r"plus petite que le poids", r"égale au poids", r"plus grande que le poids"], 0, r"\(R_N=m\left(g-\dfrac{v^2}{R}\right)\)."),
        (r"Pour un pendule conique, le rayon du cercle est :", [r"\(L\)", r"\(L\cos\alpha\)", r"\(L\sin\alpha\)"], 2, r"Le centre du cercle est sous le point d'attache."),
        (r"Dans un virage relevé, on projette le TCI sur :", [r"la pente et sa perpendiculaire", r"l'horizontale et la verticale"], 1,
         r"L'accélération est horizontale, vers le centre du virage."),
        (r"Le calcul donne \(R_N=-3\ \mathrm N\) en un point de la piste. Cela veut dire :",
         [r"que la réaction est vers le bas", r"qu'il y a sûrement une erreur de calcul", r"que l'objet a déjà quitté la piste"], 2, r"Une piste ne peut pas tirer."),
    ]),
    a_retenir([
        r"Contact : \(R_N\geq0\). Décollage : \(R_N=0\).",
        r"Bosse : \(\vec n\) est vers le bas, \(mg\cos\theta-R_N=m\dfrac{v^2}{R}\).",
        r"Looping : au sommet, \(v_S^2\geq gR\), donc \(h\geq\dfrac52R\).",
        r"Cercle horizontal : je projette sur la verticale et sur \(\vec n\), et le rayon est celui du cercle décrit.",
        r"Virage relevé : \(\tan\alpha=\dfrac{v^2}{Rg}\).",
    ]),
)
