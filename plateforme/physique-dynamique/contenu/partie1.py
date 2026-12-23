"""Partie 1 · Les outils : inertie, TCI et actions réciproques, TEC, énergie mécanique, quantité de mouvement.

Toutes les valeurs numériques sont contrôlées par outils/verif_dynamique_outils.py. Script de la vidéo :
videos/outils-script.md. Espaces insécables devant ? : ; dans le texte. Sources d'inspiration : cours et TD de Wahab Diop, fascicules TS2, bac S2 2024 (exercice 3),
étapes de physique-p2-dynamique ; énoncés réécrits.
"""
from moteur.blocs import a_retenir, etape, examen, exercice, methode, qcm, video_attente

from _fiches import copie, fiche, guide, volet
from _figures import figure

CORPS = {}

CORPS["outils"] = etape(
    qcm("entree", [
        (r"\(54\ \mathrm{km/h}\) font :", [r"\(194{,}4\ms\)", r"\(15\ms\)", r"\(5{,}4\ms\)"], 1,
         r"On divise par \(3{,}6\) : \(54/3{,}6=15\)."),
        (r"Dans un mouvement rectiligne uniformément varié, la relation sans le temps est :",
         [r"\(v^2-v_0^2=2a\,(x-x_0)\)", r"\(v=at+v_0\)", r"\(x=vt+x_0\)"], 0,
         r"C'est la seule des trois qui ne contient pas \(t\) et qui utilise \(a\)."),
        (r"Une force \(\vec F\) fait un angle \(\alpha\) avec l'axe \((Ox)\). Sa projection sur \((Ox)\) vaut :",
         [r"\(F\sin\alpha\)", r"\(F\tan\alpha\)", r"\(F\cos\alpha\)"], 2,
         r"Le côté qui touche l'angle, c'est le cosinus."),
        (r"Un solide de masse \(m\) descend d'une hauteur \(h\). Le travail de son poids est :",
         [r"\(-mgh\)", r"\(mgh\)", r"\(0\)"], 1,
         r"Le poids tire dans le sens de la descente : son travail est positif."),
    ]),

    # 1. Comprendre
    r"""<p>Plan incliné, pendule, choc, projectile : les exercices de dynamique semblent tous différents. Pourtant,
<strong>cinq outils</strong> suffisent pour les résoudre. Dans cette étape, tu apprends à quoi sert chacun, et surtout
<strong>comment choisir</strong>. Ensuite, le parcours traite les situations une par une.</p>
"""
    + video_attente("les cinq outils de la dynamique, sur le trajet d'un chariot")
    + r"""
<h4>L'idée : une histoire, plusieurs outils</h4>
<p>Un chariot descend une pente, roule, accroche un autre chariot, puis s'arrête sur un sol rugueux. À chaque morceau du
trajet, un outil est plus rapide que les autres.</p>
"""
    + figure("outils-fil-rouge",
             alt="Un chariot de 2 kg descend un plan incliné de 30 degrés de A à B (2,5 m), roule jusqu'en C où il "
                 "accroche un chariot de 3 kg, puis l'ensemble s'arrête en E sur une zone rugueuse qui commence en D, "
                 "où f = 5 N.",
             legende="Le trajet du chariot. Il est résolu en entier dans « Avec un guide ».")
    + r"""
<h4>Quel outil choisir ?</h4>
<p>Ne regarde pas l'objet (caisse, bille, voiture). Regarde <strong>ce que la question demande</strong>.</p>
"""
    + figure("outils-choisir",
             alt="Repos ou vitesse constante : principe de l'inertie. Accélération, force ou durée : théorème du centre "
                 "d'inertie. Vitesse ou distance sans durée : théorème de l'énergie cinétique. Vitesse ou hauteur sans "
                 "frottement : énergie mécanique. Choc, recul ou séparation : quantité de mouvement.",
             legende="Le tableau de choix. C'est lui qu'il faut retenir en priorité.")
    + methode("la dynamique en cinq temps", [
        r"<strong>Système</strong> : je nomme l'objet étudié. « Système : le chariot. »",
        r"<strong>Référentiel</strong> : « Référentiel terrestre, supposé galiléen. »",
        r"<strong>Bilan des forces</strong> : je liste les forces <strong>extérieures</strong> et je les dessine.",
        r"<strong>Loi</strong> : je nomme l'outil et j'écris la relation, avec des <strong>vecteurs</strong> si c'est "
        r"une relation vectorielle.",
        r"<strong>Projection</strong> sur des axes choisis, puis calcul. (Avec l'énergie, pas de projection : on calcule "
        r"les travaux.)",
    ])
    + r"""
<h4>Le bilan des forces, sans en oublier</h4>
<p>Pose-toi deux questions : <strong>qui agit à distance ?</strong> (la Terre : le poids) et <strong>qui touche
l'objet ?</strong> (le sol, un fil, une main, l'air).</p>
"""
    + figure("outils-forces",
             alt="Solide qui descend un plan incliné d'angle alpha : le poids P est vertical vers le bas, la réaction "
                 "normale R_N est perpendiculaire au plan, le frottement f est parallèle au plan et opposé à la vitesse.",
             legende=r"\(\vec P\) vertical ; \(\vec R_N\) perpendiculaire au plan ; \(\vec f\) opposé à \(\vec v\).")
    + examen(r"<p>Le système, le référentiel et le bilan des forces rapportent des points, même si le calcul est faux. "
             r"Écris-les toujours, avec le schéma.</p>", label="Au bac"),

    # 2. Les fiches
    fiche(1, "Le principe de l'inertie",
          figure("outils-caisse",
                 alt="Caisse tirée sur un sol horizontal : force F vers la droite, frottement f vers la gauche, "
                     "réaction normale vers le haut, poids vers le bas.",
                 legende=r"Ici \(F\gt f\) : la caisse accélère. Si \(F=f\), sa vitesse reste constante."),
          r"Une force inconnue, quand l'objet est au repos ou va tout droit à vitesse constante.",
          r"Dans un référentiel galiléen, si les forces extérieures se compensent, le centre d'inertie \(G\) est au repos ou "
          r"en mouvement rectiligne uniforme. La réciproque est vraie.",
          r"\[\sum\vec F_{\text{ext}}=\vec 0\iff\vec v_G=\overrightarrow{\text{constante}}\]",
          r"Croire qu'il faut une force « vers l'avant » plus grande pour avancer. À vitesse constante, \(F=f\).",
          r"<p>Une caisse de \(20\ \mathrm{kg}\) avance en ligne droite à \(2\ms\), vitesse constante. Le frottement vaut "
          r"\(40\ \mathrm N\). Quelle force horizontale faut-il ?</p>"
          r"<p>Mouvement rectiligne uniforme : \(\vec P+\vec R_N+\vec F+\vec f=\vec 0\). Sur l'horizontale : \(F-f=0\), "
          r"donc <u>\(F=40\ \mathrm N\)</u>. La vitesse \(2\ms\) ne sert pas.</p>")
    + fiche(2, "Le théorème du centre d'inertie (TCI)",
            figure("outils-projection",
                   alt="Projection du poids sur les axes du plan incliné : mg sin alpha le long du plan, "
                       "moins mg cos alpha perpendiculairement au plan.",
                   legende=r"L'angle \(\alpha\) du plan se retrouve entre \(\vec P\) et la perpendiculaire au plan."),
            r"Une accélération, une force ou une durée.",
            r"Dans un référentiel galiléen, la somme des forces extérieures est égale à la masse multipliée par "
            r"l'accélération du centre d'inertie. On projette ensuite sur les axes.",
            r"\[\sum\vec F_{\text{ext}}=m\,\vec a_G\]<p>Plan incliné, axe vers le bas du plan : "
            r"\(a=g\sin\alpha-\dfrac fm\) et \(R_N=mg\cos\alpha\).</p>",
            r"Écrire \(R_N=mg\) partout. C'est faux sur un plan incliné.",
            r"<p>Un solide de \(2\ \mathrm{kg}\) glisse sur un plan incliné de \(30^\circ\), avec \(f=4\ \mathrm N\) "
            r"(\(g=10\mss\)). Accélération et réaction normale ?</p>"
            r"<p>TCI : \(\vec P+\vec R_N+\vec f=m\vec a\). Sur \((Ox)\) : \(mg\sin\alpha-f=ma\), donc "
            r"\(a=10\times0{,}5-\dfrac42\), <u>\(a=3\mss\)</u>. Sur \((Oy)\) : \(R_N-mg\cos\alpha=0\), donc "
            r"<u>\(R_N\approx17{,}3\ \mathrm N\)</u>.</p>",
            volet("Le lien avec le principe de l'inertie",
                  r"<p>Si \(\sum\vec F_{\text{ext}}=\vec 0\), alors \(m\vec a_G=\vec 0\), donc \(\vec a_G=\vec 0\) : la "
                  r"vitesse de \(G\) est un vecteur constant. Le principe de l'inertie est le cas particulier du TCI où "
                  r"les forces se compensent.</p>"))
    + fiche("2 bis", "Les actions réciproques",
            figure("outils-reciproques",
                   alt="Deux patineurs A (60 kg) et B (40 kg) se poussent : la force de B sur A est vers la gauche, "
                       "la force de A sur B est vers la droite, de même longueur.",
                   legende="Deux forces de même valeur, mais chacune agit sur un corps différent."),
            r"La force que l'objet exerce sur son support, sur un fil, sur un autre objet.",
            r"Si \(A\) exerce une force sur \(B\), alors \(B\) exerce sur \(A\) une force de même direction, de même valeur et "
            r"de sens contraire. C'est vrai au repos comme en mouvement.",
            r"\[\vec F_{A/B}=-\vec F_{B/A}\]",
            r"Dire que ces deux forces « se compensent ». Elles n'agissent pas sur le même corps : elles ne sont jamais dans "
            r"le même bilan.",
            r"<p>Un livre de \(0{,}5\ \mathrm{kg}\) est posé sur une table (\(g=10\mss\)). Quelle force exerce-t-il sur la "
            r"table ?</p><p>Système : le livre, au repos : \(\vec P+\vec R=\vec 0\), donc \(R=mg=5\ \mathrm N\) (table sur "
            r"livre, vers le haut). Par réciprocité, <u>le livre pousse la table avec \(5\ \mathrm N\), vers le "
            r"bas</u>.</p>")
    + fiche(3, "Le théorème de l'énergie cinétique (TEC)",
            figure("outils-travail",
                   alt="Trois cas : une force inclinée vers l'avant a un travail moteur, positif ; la réaction normale, "
                       "perpendiculaire au déplacement, a un travail nul ; le frottement, opposé au déplacement, a un "
                       "travail résistant, négatif.",
                   legende="Le signe du travail se lit sur le dessin."),
            r"Une vitesse ou une distance, quand la question ne parle pas de durée.",
            r"Entre \(A\) et \(B\), la variation de l'énergie cinétique d'un solide est égale à la somme des travaux des "
            r"forces extérieures.",
            r"\[\tfrac12mv_B^2-\tfrac12mv_A^2=\sum W_{AB}(\vec F_{\text{ext}})\]"
            r"<p>\(W_{AB}(\vec F)=F\times AB\times\cos\theta\) (force constante, trajet rectiligne)</p>"
            r"<p>Poids : \(+mgh\) en descente, \(-mgh\) en montée. Réaction normale : \(0\). "
            r"Frottement constant sur une longueur \(\ell\) : \(-f\ell\).</p>",
            r"Oublier le signe moins du frottement, ou oublier \(\frac12mv_A^2\) quand l'objet est lancé.",
            r"<p>Une voiture de \(1000\ \mathrm{kg}\) roule à \(20\ms\) sur une route horizontale. Elle freine avec une "
            r"force constante de \(8000\ \mathrm N\). Distance d'arrêt ?</p>"
            r"<p>\(\vec P\) et \(\vec R_N\) ne travaillent pas. TEC : \(0-\frac12\times1000\times20^2=-8000\,d\), donc "
            r"\(d=\dfrac{200\,000}{8000}\), <u>\(d=25\ \mathrm m\)</u>.</p>",
            volet("Démonstration : du TCI au TEC (forces constantes, trajet rectiligne)",
                  r"<p>Sur l'axe du mouvement, le TCI donne \(\sum F_x=ma\), avec \(a\) constante.</p>"
                  r"<p>Le mouvement est uniformément varié : \(v_B^2-v_A^2=2a\,AB\).</p>"
                  r"<p>On multiplie par \(\dfrac m2\) : \(\frac12mv_B^2-\frac12mv_A^2=ma\,AB=\sum F_x\,AB\).</p>"
                  r"<p>Or \(F_x\,AB\) est le travail de \(\vec F\) entre \(A\) et \(B\). C'est le TEC. On admet qu'il "
                  r"reste vrai sur un trajet courbe.</p>"))
    + fiche(4, "L'énergie mécanique",
            figure("outils-energie",
                   alt="Balle lancée vers le haut : au départ toute l'énergie est cinétique, à mi-hauteur elle est "
                       "partagée en deux moitiés, au sommet (3,2 m) toute l'énergie est potentielle ; la somme est "
                       "constante.",
                   legende="L'énergie change de forme, la somme ne change pas."),
            r"Une vitesse ou une hauteur sans frottement ; ou l'énergie perdue à cause des frottements.",
            r"\(E_m=E_c+E_p\), avec \(E_p=mgz\) (axe \((Oz)\) vers le haut). On écrit toujours où l'on prend \(E_p=0\).",
            r"<p>Sans frottement : \(E_m(A)=E_m(B)\).</p><p>Avec frottement : "
            r"\(E_m(B)-E_m(A)=W_{AB}(\vec f)\lt0\).</p>",
            r"Écrire que \(E_m\) se conserve alors que l'énoncé donne une force de frottement.",
            r"<p>Une balle est lancée verticalement vers le haut à \(8\ms\). On néglige l'air (\(g=10\mss\)). Hauteur "
            r"maximale ?</p><p>On prend \(E_p=0\) au point de lancement. \(E_m\) se conserve : "
            r"\(\frac12mv_0^2=mgh\), donc \(h=\dfrac{v_0^2}{2g}=\dfrac{64}{20}\), <u>\(h=3{,}2\ \mathrm m\)</u>.</p>",
            volet("Démonstration : du TEC à l'énergie mécanique",
                  r"<p>On sépare le poids des autres forces. Son travail est \(W_{AB}(\vec P)=mg(z_A-z_B)=E_p(A)-E_p(B)\)."
                  r"</p><p>La réaction normale ne travaille pas. Le TEC devient : "
                  r"\(E_c(B)-E_c(A)=E_p(A)-E_p(B)+W_{AB}(\vec f)\).</p>"
                  r"<p>On regroupe : \(E_m(B)-E_m(A)=W_{AB}(\vec f)\). Sans frottement, la différence est nulle : "
                  r"\(E_m\) se conserve.</p>"))
    + fiche(5, "La quantité de mouvement",
            figure("outils-choc",
                   alt="Avant : un wagon de 2 tonnes à 3 mètres par seconde va vers un wagon de 1 tonne immobile. "
                       "Après : les deux wagons accrochés roulent ensemble à la vitesse v prime.",
                   legende="On compare juste avant et juste après le choc."),
            r"Une vitesse juste après un choc, un recul ou une séparation.",
            r"La quantité de mouvement d'un solide est \(\vec p=m\,\vec v_G\) (en \(\mathrm{kg\cdot m\cdot s^{-1}}\)). "
            r"Celle d'un système est la somme \(\vec p=m_1\vec v_1+m_2\vec v_2\). Si le système est isolé ou pseudo-isolé, "
            r"elle ne change pas.",
            r"\[m_1\vec v_1+m_2\vec v_2=m_1\vec v_1\,'+m_2\vec v_2\,'\]",
            r"Appliquer le TEC à travers un choc. On ne connaît pas les forces de contact, et de l'énergie cinétique peut se "
            r"perdre.",
            r"<p>Un wagon de \(2\ \mathrm t\) à \(3\ms\) heurte un wagon de \(1\ \mathrm t\) immobile. Ils restent accrochés. "
            r"Vitesse commune ?</p><p>Système {deux wagons}, pseudo-isolé pendant le choc. Sur l'axe du mouvement : "
            r"\(2000\times3+0=3000\,v'\), donc <u>\(v'=2\ms\)</u>.</p>",
            volet("Démonstration : pourquoi la quantité de mouvement se conserve",
                  r"<p>Deux solides se heurtent. On suppose que les forces extérieures se compensent sur chacun : il reste la "
                  r"force que chacun exerce sur l'autre.</p>"
                  r"<p>TCI pour chacun : \(\dfrac{d\vec p_1}{dt}=\vec F_{2/1}\) et \(\dfrac{d\vec p_2}{dt}=\vec F_{1/2}\) "
                  r"(car \(m\vec a=\dfrac{d(m\vec v)}{dt}\)).</p>"
                  r"<p>On additionne : \(\dfrac{d(\vec p_1+\vec p_2)}{dt}=\vec F_{2/1}+\vec F_{1/2}=\vec 0\), d'après les "
                  r"actions réciproques.</p><p>La somme \(\vec p_1+\vec p_2\) est donc constante.</p>")),

    # 3. Avec un guide : le trajet du chariot, puis l'exercice guidé
    r"""<h4>Exemple corrigé : le trajet du chariot</h4>
"""
    + figure("outils-fil-rouge",
             alt="Le trajet du chariot : descente de A à B, roulement de B à C, choc en C, zone rugueuse de D à E.",
             legende=r"\(AB=2{,}5\ \mathrm m\), \(\alpha=30^\circ\), \(g=10\mss\). Frottement seulement après \(D\).")
    + r"""
<p>Un chariot de \(m_1=2\ \mathrm{kg}\) part de \(A\) sans vitesse. En \(C\), il s'accroche à un chariot de
\(m_2=3\ \mathrm{kg}\), immobile. Après \(D\), le frottement vaut \(f=5\ \mathrm N\).</p>
<p><strong>a) Vitesse en \(B\) et durée de la descente ?</strong> Une durée est demandée : TCI.</p>
"""
    + copie(r"""<p>Système : le chariot. Référentiel terrestre supposé galiléen. Forces : \(\vec P\), \(\vec R_N\).</p>
<p>TCI : \(\vec P+\vec R_N=m_1\vec a\). Sur l'axe du plan, vers le bas : \(m_1g\sin\alpha=m_1a\), donc
\(a=g\sin\alpha=5\mss\).</p>
<p>\(v_B^2=2a\,AB=25\), donc <u>\(v_B=5\ms\)</u>. Et \(v_B=a\,t\), donc <u>\(t=1\ \mathrm s\)</u>.</p>""")
    + volet("La même vitesse avec le TEC, puis avec l'énergie mécanique",
            r"<p>TEC : \(\frac12m_1v_B^2-0=m_1g\,AB\sin\alpha\), donc \(v_B=\sqrt{2\times10\times1{,}25}=5\ms\).</p>"
            r"<p>\(E_m\), avec \(E_p=0\) en \(B\) : \(m_1g\times1{,}25=\frac12m_1v_B^2\), donc \(v_B=5\ms\).</p>"
            r"<p>Ces deux outils sont plus courts, mais ils ne donnent pas la durée.</p>")
    + r"""
<p><strong>b) Vitesse en \(C\), juste avant le choc ?</strong> Sol horizontal, sans frottement : principe de l'inertie.</p>
"""
    + copie(r"""<p>\(\vec P+\vec R_N=\vec 0\) : le mouvement est rectiligne uniforme. <u>\(v_C=5\ms\).</u></p>""")
    + r"""
<p><strong>c) Vitesse juste après le choc ?</strong> Un choc : quantité de mouvement.</p>
"""
    + copie(r"""<p>Système {deux chariots}, pseudo-isolé. \(m_1v_C=(m_1+m_2)\,v'\), donc
\(v'=\dfrac{2\times5}{5}\), <u>\(v'=2\ms\)</u>.</p>
<p>Énergie cinétique : \(25\ \mathrm J\) avant, \(10\ \mathrm J\) après. \(15\ \mathrm J\) sont perdus dans le choc.</p>""")
    + r"""
<p><strong>d) Distance \(DE\) avant l'arrêt ?</strong> Une distance, sans durée : TEC.</p>
"""
    + copie(r"""<p>Système {deux chariots}. TEC entre \(D\) et \(E\) : \(0-\frac12\times5\times2^2=-5\times DE\), donc
<u>\(DE=2\ \mathrm m\)</u>.</p>""")
    + guide(
        r"<p>Une caisse de \(20\ \mathrm{kg}\), au repos en \(A\) sur un sol horizontal, est tirée par une force horizontale "
        r"constante \(F=80\ \mathrm N\). Le frottement vaut \(f=40\ \mathrm N\). On prend \(g=10\mss\).</p>"
        + figure("outils-caisse",
                 alt="La caisse et les quatre forces : F vers la droite, f vers la gauche, R_N vers le haut, P vers le bas.",
                 legende="Refais ce schéma sur ta feuille avant de commencer."),
        [
            (r"Calcule la réaction normale \(R_N\).",
             r"<p>Il n'y a aucun mouvement vertical. Projette le TCI sur la verticale.</p>",
             r"<p>Système : la caisse. Référentiel terrestre supposé galiléen. "
             r"TCI : \(\vec P+\vec R_N+\vec F+\vec f=m\vec a\).</p><p>Sur la verticale : \(R_N-mg=0\), donc "
             r"<u>\(R_N=200\ \mathrm N\)</u>.</p>"),
            (r"Calcule l'accélération de la caisse.",
             r"<p>Même relation, projetée sur l'horizontale. \(\vec F\) compte en plus, \(\vec f\) en moins.</p>",
             r"<p>\(F-f=ma\), donc \(a=\dfrac{80-40}{20}\), <u>\(a=2\mss\)</u>.</p>"),
            (r"La caisse arrive en \(B\), avec \(AB=4\ \mathrm m\). Calcule sa vitesse \(v_B\) avec le TEC.",
             r"<p>Quatre forces, mais deux ne travaillent pas. Lesquelles sont perpendiculaires au déplacement ?</p>",
             r"<p>\(\frac12mv_B^2-0=F\,AB-f\,AB\), donc \(\frac12mv_B^2=(80-40)\times4=160\ \mathrm J\).</p>"
             r"<p>\(v_B^2=16\), donc <u>\(v_B=4\ms\)</u>. Vérification avec le TCI : \(v_B^2=2\times2\times4=16\).</p>"),
            (r"Combien de temps a duré le trajet \(AB\) ?",
             r"<p>Une durée : le TEC ne suffit plus. Sers-toi de l'accélération.</p>",
             r"<p>\(v_B=a\,t\), donc \(t=\dfrac42\), <u>\(t=2\ \mathrm s\)</u>.</p>"),
            (r"En \(B\), on lâche la corde. Quelle distance \(BC\) la caisse parcourt-elle encore ?",
             r"<p>Refais le bilan des forces : \(\vec F\) a disparu. Puis demande-toi si l'on parle de durée.</p>",
             r"<p>TEC entre \(B\) et \(C\) : \(0-\frac12\times20\times4^2=-40\times BC\), donc "
             r"\(BC=\dfrac{160}{40}\), <u>\(BC=4\ \mathrm m\)</u>.</p>"),
            (r"Quelle force faudrait-il pour garder une vitesse constante de \(4\ms\) après \(B\) ?",
             r"<p>Vitesse constante en ligne droite : quel principe ?</p>",
             r"<p>Principe de l'inertie : les forces se compensent, donc \(F'=f\), <u>\(F'=40\ \mathrm N\)</u>.</p>"),
        ]),

    # 4. Seul
    exercice(1, "★",
             r"<p><strong>Quel outil ?</strong> Sans calculer, choisis l'outil le plus direct et justifie en une phrase.</p>"
             r"<p>a) Un parachutiste descend à vitesse constante. Valeur de la force de l'air ?</p>"
             r"<p>b) Une bille part du repos en haut d'un toboggan sans frottement. Vitesse en bas ?</p>"
             r"<p>c) Même toboggan, avec une force de frottement connue. Vitesse en bas ?</p>"
             r"<p>d) Une voiture démarre. Combien de temps met-elle pour atteindre \(20\ms\), la force motrice étant "
             r"connue ?</p>"
             r"<p>e) Une balle s'enfonce dans un bloc de bois posé sur la glace. Vitesse de l'ensemble juste après ?</p>"
             r"<p>f) Un camion exerce une force sur sa remorque. Quelle force la remorque exerce-t-elle sur le camion ?</p>",
             r"<p>Reprends le tableau de choix. Cherche les mots « vitesse constante », « sans frottement », "
             r"« combien de temps », « juste après ».</p>",
             r"""<p>a) <strong>Principe de l'inertie</strong> : vitesse constante en ligne droite, les forces se compensent.</p>
<p>b) <strong>Énergie mécanique</strong> : pas de frottement, elle se conserve. Le TEC marche aussi.</p>
<p>c) <strong>TEC</strong> : une vitesse, pas de durée, un frottement connu.</p>
<p>d) <strong>TCI</strong> : on demande une durée, il faut l'accélération.</p>
<p>e) <strong>Quantité de mouvement</strong> : c'est un choc.</p>
<p>f) <strong>Actions réciproques</strong> : même valeur, même direction, sens contraire.</p>""")
    + exercice(2, "★★",
               r"<p><strong>L'ascenseur.</strong> Un ascenseur de \(500\ \mathrm{kg}\) monte, tiré par un câble. On néglige "
               r"les frottements et on prend \(g=10\mss\).</p>"
               + figure("outils-ascenseur",
                        alt="Trois phases de la montée : au démarrage l'accélération est vers le haut ; à vitesse "
                            "constante elle est nulle ; au freinage elle est vers le bas.",
                        legende="La vitesse est toujours vers le haut. L'accélération change.")
               + r"<p>Calcule la tension \(T\) du câble dans chaque phase :</p>"
               r"<p>a) démarrage, accélération de valeur \(2\mss\) ;</p>"
               r"<p>b) vitesse constante ;</p>"
               r"<p>c) freinage, accélération de valeur \(2\mss\).</p>",
               r"<p>Prends un axe vertical vers le haut et garde-le pour les trois questions. Au freinage, "
               r"\(\vec a\) est vers le bas : sa projection est négative.</p>",
               r"""<p>Système : l'ascenseur. Référentiel terrestre supposé galiléen. Forces : \(\vec P\) et \(\vec T\).</p>
<p>TCI : \(\vec P+\vec T=m\vec a\). Sur l'axe vers le haut : \(T-mg=ma_z\), donc \(T=m(g+a_z)\).</p>
<p>a) \(a_z=2\mss\) : <u>\(T=500\times12=6000\ \mathrm N\)</u>.</p>
<p>b) \(a_z=0\) : <u>\(T=5000\ \mathrm N\)</u>, égale au poids.</p>
<p>c) \(a_z=-2\mss\) : <u>\(T=500\times8=4000\ \mathrm N\)</u>.</p>""",
               r"<p>L'ascenseur monte dans les trois cas. La tension dépend de l'accélération, pas de la vitesse.</p>")
    + exercice(3, "★★",
               r"<p><strong>Les deux patineurs.</strong> \(A\) (\(60\ \mathrm{kg}\)) et \(B\) (\(40\ \mathrm{kg}\)), immobiles "
               r"sur la glace, se poussent. \(B\) part à \(3\ms\). On néglige les frottements.</p>"
               + figure("outils-reciproques",
                        alt="Les patineurs A et B se poussent : forces de même valeur et de sens contraires.")
               + r"<p>a) Calcule la vitesse de \(A\) juste après.</p>"
               r"<p>b) La poussée dure \(0{,}5\ \mathrm s\) et on suppose la force constante. Calcule la force exercée par "
               r"\(A\) sur \(B\), puis celle exercée par \(B\) sur \(A\).</p>"
               r"<p>c) Les forces ont la même valeur. Pourquoi les vitesses sont-elles différentes ?</p>",
               r"<p>a) Avant, tout est immobile : la quantité de mouvement totale est nulle. "
               r"b) Calcule d'abord l'accélération de \(B\) pendant la poussée.</p>",
               r"""<p>a) Système {A + B}, pseudo-isolé. Sur un axe dans le sens de \(B\) : \(0=60\,v_A+40\times3\), donc
\(v_A=-2\ms\). <u>\(A\) part à \(2\ms\), dans l'autre sens.</u></p>
<p>b) Pour \(B\) : \(a_B=\dfrac{3}{0{,}5}=6\mss\). TCI : \(F_{A/B}=40\times6\), <u>\(F_{A/B}=240\ \mathrm N\)</u>.</p>
<p>Par les actions réciproques, <u>\(F_{B/A}=240\ \mathrm N\)</u>, en sens contraire. Vérification :
\(a_A=\dfrac{2}{0{,}5}=4\mss\) et \(60\times4=240\ \mathrm N\).</p>
<p>c) \(a=\dfrac Fm\) : à force égale, le plus léger prend la plus grande accélération, donc la plus grande vitesse.</p>""")
    + exercice(4, "★★★ type bac",
               r"<p><strong>La piste \(ABC\)</strong> (dans l'esprit du bac S2 2024, exercice 3).</p>"
               r"<p>Un solide \((S)\) de masse \(m=0{,}5\ \mathrm{kg}\) part sans vitesse du point \(A\) d'un plan incliné "
               r"d'angle \(\alpha=30^\circ\). Il glisse sans frottement sur \(AB=3{,}6\ \mathrm m\). Il continue sur un plan "
               r"horizontal \(BC=2\ \mathrm m\), où le frottement équivaut à une force constante \(f=2{,}5\ \mathrm N\). "
               r"On prend \(g=10\mss\).</p>"
               + figure("outils-bac",
                        alt="Plan incliné AB d'angle alpha, puis partie horizontale BC avec frottements ; un solide S "
                            "prime est immobile en C.")
               + r"<p>1. Énonce le théorème du centre d'inertie.</p>"
               r"<p>2. Établis l'expression de l'accélération sur \(AB\), puis calcule-la. Quelle est la nature du "
               r"mouvement ?</p>"
               r"<p>3. Calcule la durée du trajet \(AB\) et la vitesse \(v_B\).</p>"
               r"<p>4. Par le théorème de l'énergie cinétique, exprime \(v_C\) en fonction de \(v_B\), \(f\), \(BC\) et "
               r"\(m\), puis calcule-la.</p>"
               r"<p>5. On prend \(E_p=0\) sur \(BC\). Calcule l'énergie mécanique en \(A\) et en \(C\). Interprète la "
               r"différence.</p>"
               r"<p>6. En \(C\), \((S)\) heurte un solide \((S')\) de même masse, immobile, et y reste accroché. Calcule la "
               r"vitesse de l'ensemble juste après le choc, puis l'énergie cinétique perdue.</p>",
               r"<p>Un outil par question. Question 5 : la hauteur de \(A\) est \(AB\sin\alpha\).</p>",
               r"""<p>1. Dans un référentiel galiléen, la somme des forces extérieures appliquées à un système est égale au
produit de sa masse par l'accélération de son centre d'inertie : \(\sum\vec F_{\text{ext}}=m\,\vec a_G\).</p>
<p>2. Système : \((S)\). Référentiel terrestre supposé galiléen. Forces : \(\vec P\), \(\vec R_N\). TCI :
\(\vec P+\vec R_N=m\vec a\). Sur l'axe du plan, vers le bas : \(mg\sin\alpha=ma\), donc \(a=g\sin\alpha\),
<u>\(a=5\mss\)</u>. L'accélération est constante et dans le sens du mouvement : il est <strong>rectiligne uniformément
accéléré</strong>.</p>
<p>3. \(AB=\frac12at^2\), donc \(t=\sqrt{\dfrac{2\times3{,}6}{5}}\), <u>\(t=1{,}2\ \mathrm s\)</u>. \(v_B=at\), donc
<u>\(v_B=6\ms\)</u>.</p>
<p>4. Entre \(B\) et \(C\), \(\vec P\) et \(\vec R_N\) ne travaillent pas : \(\frac12mv_C^2-\frac12mv_B^2=-f\,BC\), donc
\(v_C=\sqrt{v_B^2-\dfrac{2f\,BC}{m}}=\sqrt{36-20}\), <u>\(v_C=4\ms\)</u>.</p>
<p>5. \(E_m(A)=mg\,AB\sin\alpha=0{,}5\times10\times1{,}8\), <u>\(E_m(A)=9\ \mathrm J\)</u>. \(E_m(C)=\frac12mv_C^2\),
<u>\(E_m(C)=4\ \mathrm J\)</u>. La perte, \(5\ \mathrm J\), est égale à \(f\,BC=2{,}5\times2\) : c'est l'énergie transformée
en chaleur par le frottement.</p>
<p>6. Système {\(S+S'\)}, pseudo-isolé pendant le choc : \(m\,v_C=2m\,v'\), donc <u>\(v'=2\ms\)</u>. Avant :
\(4\ \mathrm J\). Après : \(\frac12\times1\times2^2=2\ \mathrm J\). <u>Le choc fait perdre \(2\ \mathrm J\).</u></p>""",
               r"<p>Garde l'expression littérale jusqu'au bout, puis remplace. Le barème note souvent l'expression à "
               r"part.</p>"),

    qcm("sortie", [
        (r"Une voiture roule en ligne droite à vitesse constante. La somme des forces extérieures est :",
         [r"dirigée vers l'avant", r"dirigée vers l'arrière", r"nulle"], 2,
         r"Mouvement rectiligne uniforme : c'est le principe de l'inertie."),
        (r"On cherche la durée d'une descente avec frottement connu. L'outil est :",
         [r"le TCI", r"le TEC", r"la quantité de mouvement"], 0,
         r"Il faut l'accélération, puis les équations horaires."),
        (r"On cherche la vitesse en bas d'une pente, avec frottement connu et sans parler de durée. Le plus direct est :",
         [r"la conservation de \(E_m\)", r"le TEC", r"le principe de l'inertie"], 1,
         r"Avec frottement, \(E_m\) ne se conserve pas. Le TEC donne la vitesse en une ligne."),
        (r"La table exerce une force sur le livre. La force réciproque est :",
         [r"le poids du livre", r"la force de la Terre sur la table", r"la force du livre sur la table"], 2,
         r"On échange les deux corps : table/livre devient livre/table. Le poids, lui, vient de la Terre."),
        (r"Sur un plan incliné d'angle \(\alpha\), sans autre force que \(\vec P\), \(\vec R_N\) et \(\vec f\), la réaction "
         r"normale vaut :",
         [r"\(mg\cos\alpha\)", r"\(mg\)", r"\(mg\sin\alpha\)"], 0,
         r"Projection sur la perpendiculaire au plan : \(R_N-mg\cos\alpha=0\)."),
        (r"Pendant un choc entre deux solides (système pseudo-isolé), on est sûr que se conserve :",
         [r"l'énergie cinétique", r"la quantité de mouvement", r"la vitesse de chaque solide"], 1,
         r"L'énergie cinétique ne se conserve que si le choc est élastique."),
    ]),

    a_retenir([
        r"Je choisis l'outil d'après <strong>ce que la question demande</strong>, pas d'après l'objet.",
        r"Vitesse constante en ligne droite : \(\sum\vec F=\vec 0\). Accélération, force, durée : \(\sum\vec F=m\vec a_G\).",
        r"Vitesse ou distance sans durée : TEC. Sans frottement : \(E_m\) se conserve.",
        r"Choc, recul, séparation : la quantité de mouvement se conserve.",
        r"Cinq temps : système, référentiel, bilan des forces, loi, projection.",
    ]),
)
