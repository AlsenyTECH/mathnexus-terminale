"""Partie 1 · Les outils de la cinématique, puis le mouvement dans le plan.

Calculs contrôlés par outils/verif_cinematique.py. Sources d'inspiration : cours et TD de cinématique de Wahab Diop (2024 à 2026), fascicule du
lycée de Thiaroye, étapes de physique-p1-cinematique ; énoncés réécrits.
"""
from moteur.blocs import a_retenir, etape, examen, exercice, qcm, retenir, video

from _fiches import copie, fiche, guide, memo, objectif, p, tableau, volet
from _figures import figure

CORPS = {}

CORPS["outils"] = etape(
    qcm("entree", [
        (r"\(36\ \mathrm{km/h}\) font :", [r"\(129{,}6\ms\)", r"\(3{,}6\ms\)", r"\(10\ms\)"], 2, r"On divise par \(3{,}6\)."),
        (r"La dérivée de \(t^2\) par rapport à \(t\) est :", [r"\(2t\)", r"\(t\)", r"\(\dfrac{t^3}{3}\)"], 0, r"\((t^n)'=n\,t^{n-1}\)."),
        (r"Une primitive de \(2t\) est :", [r"\(2\)", r"\(t^2\)", r"\(2t^2\)"], 1, r"On cherche une fonction dont la dérivée est \(2t\)."),
    ]),

    r"""<h4>L'objectif : où va-t-on, pourquoi, comment ?</h4>
<p><strong>Où va-t-on ?</strong> La cinématique <strong>décrit</strong> un mouvement : où est l'objet, à quelle vitesse il va, comment sa vitesse change.
Elle ne cherche pas encore <strong>pourquoi</strong> il bouge : les forces, c'est la dynamique, juste après.</p>
<p><strong>Pourquoi ?</strong> Toute la dynamique s'appuie dessus. Une fois l'accélération trouvée avec les forces, ce sont les outils d'ici qui donnent la
durée, la vitesse et la distance.</p>
<p><strong>Comment ?</strong> Avec une seule histoire : le trajet d'une moto-taxi, et cinq questions. Chaque outil arrive quand on en a besoin.</p>
<p>À la fin, tu sauras quels sont les outils, à quoi ils servent, et <strong>lequel choisir</strong> devant une question.</p>
"""
    + video("cin-outils.mp4", "Le trajet d'une moto : cinq questions, cinq outils", "4 min 31")
    + figure("cin-trajet", alt="Une moto démarre en A, atteint B en 5 secondes, roule à 10 mètres par seconde jusqu'en C, prend un virage de rayon 20 mètres jusqu'en D, "
             "puis freine et s'arrête en E.",
             legende=r"\(AB\) : elle démarre. \(BC\) : vitesse constante. \(CD\) : virage. \(DE\) : elle freine et s'arrête.")
    + r"""
<h4>Question 1. Où est la moto ?</h4>
<p>« Elle est à 25 mètres » ne veut rien dire tant qu'on n'a pas dit <strong>à partir d'où</strong>, et <strong>quand</strong>. Il faut un repère : une origine, un
axe, et une origine des dates.</p>
<p>On prend l'origine en \(A\), l'axe \((Ax)\) vers \(C\), et \(t=0\) au démarrage. Pendant qu'elle démarre, la position de la moto est \(x=t^2\).</p>
"""
    + retenir(corps=p(r"L'<strong>équation horaire</strong> \(x(t)\) donne la position à chaque date."), label="Outil 1. L'équation horaire")
    + copie(p(r"À \(t=0\) : \(x=0\), elle est en \(A\).", r"À \(t=2\ \mathrm s\) : \(x=4\ \mathrm m\).", r"En \(B\), à \(t=5\ \mathrm s\) : \(x_B=25\), <u>\(AB=25\ \mathrm m\)</u>."))
    + r"""
<h4>Question 2. À quelle vitesse va-t-elle ?</h4>
<p>Première idée : diviser la distance par la durée. \(\dfrac{25}{5}=5\ms\). C'est la <strong>vitesse moyenne</strong>. Mais la moto partait de zéro : au début elle
allait moins vite, à la fin plus vite. Ce que montre le compteur à un instant donné, c'est la <strong>vitesse instantanée</strong>.</p>
<p>Pour la trouver, on prend une durée de plus en plus petite autour de cet instant. En maths, cela s'appelle une <strong>dérivée</strong>.</p>
"""
    + retenir(corps=r"\[v=\frac{dx}{dt}\]<p>Vitesse positive : elle avance dans le sens de l'axe. Négative : dans l'autre sens.</p>", label="Outil 2. La vitesse, dérivée de la position")
    + copie(p(r"\(x=t^2\), donc \(v=2t\).", r"En \(B\), à \(t=5\ \mathrm s\) : <u>\(v_B=10\ms\)</u>, soit \(36\ \mathrm{km/h}\)."))
    + r"""
<h4>Question 3. Comment sa vitesse change-t-elle ?</h4>
<p>Au démarrage, la vitesse gagne \(2\ms\) chaque seconde. C'est cela, une accélération : <strong>ce que la vitesse gagne ou perd en une seconde</strong>. D'où son
unité : des \(\mathrm{m\cdot s^{-1}}\) par seconde, soit \(\mathrm{m\cdot s^{-2}}\).</p>
"""
    + retenir(corps=r"\[a=\frac{dv}{dt}\]<p>\(a\cdot v\gt0\) : <strong>accéléré</strong>. \(a\cdot v\lt0\) : <strong>retardé</strong>. \(a=0\) : vitesse constante.</p>",
              label="Outil 3. L'accélération, dérivée de la vitesse")
    + copie(p(r"De \(A\) à \(B\) : \(v=2t\), donc <u>\(a=2\mss\)</u>. Mouvement rectiligne uniformément accéléré.", r"De \(B\) à \(C\) : \(v=10\ms\) constante, donc <u>\(a=0\)</u>. "
              r"Mouvement rectiligne uniforme.", r"En \(10\ \mathrm s\), elle parcourt \(BC=10\times10\), <u>\(BC=100\ \mathrm m\)</u>."))
    + figure("cin-graphe-moto", alt="La vitesse de la moto en fonction du temps : elle monte de 0 à 10 en 5 s, reste à 10 jusqu'à 18,1 s, puis descend à 0 à 22,1 s.",
             legende=r"Sur ce graphe, la <strong>pente</strong> est l'accélération, et l'<strong>aire</strong> sous la courbe est la distance.")
    + r"""
<h4>Question 4. Sur quelle distance s'arrête-t-elle ?</h4>
<p>En \(D\), le conducteur freine avec \(a=-2{,}5\mss\). Cette fois, on connaît l'accélération et on cherche la position. On fait donc le chemin <strong>à l'envers</strong> :
au lieu de dériver, on cherche des <strong>primitives</strong>.</p>
<p>Une primitive est connue à une constante près. Cette constante, c'est la valeur au départ : la vitesse \(v_0\), puis la position \(x_0\). On les appelle les
<strong>conditions initiales</strong>.</p>
"""
    + retenir(corps=r"<p>Si \(a\) est constante :</p>\[v=at+v_0\qquad x=\tfrac12at^2+v_0t+x_0\]<p>En éliminant \(t\) : \(v^2-v_0^2=2a\,(x-x_0)\).</p>", label="Outil 4. Le chemin inverse : les primitives")
    + copie(p(r"Nouvelle origine en \(D\), et \(t=0\) au début du freinage : \(v_0=10\ms\), \(x_0=0\).", r"\(v=-2{,}5t+10\) et \(x=-1{,}25t^2+10t\).",
              r"<strong>Façon 1, avec le temps.</strong> Elle s'arrête quand \(v=0\) : \(t=4\ \mathrm s\). Alors \(x=-20+40\), <u>\(DE=20\ \mathrm m\)</u>.",
              r"<strong>Façon 2, sans le temps.</strong> \(0-10^2=2\times(-2{,}5)\times DE\), donc \(DE=\dfrac{100}{5}=20\ \mathrm m\)."))
    + r"""
<h4>Question 5. Dans le virage, a-t-elle une accélération ?</h4>
<p>De \(C\) à \(D\), le compteur reste à \(10\ms\). On a envie de répondre non. Et pourtant, le conducteur se sent poussé sur le côté.</p>
<p>La vitesse est un <strong>vecteur</strong>. Sa valeur ne change pas, mais sa <strong>direction</strong> tourne. Donc le vecteur change, et il y a une accélération : elle est
dirigée <strong>vers le centre</strong> du virage.</p>
"""
    + figure("cin-virage", alt="Dans le virage, le vecteur vitesse est tangent à la route et l'accélération est dirigée vers le centre O.")
    + retenir(corps=r"<p>Sur une trajectoire de rayon \(R\), l'accélération a deux morceaux :</p>\[a_\tau=\frac{dv}{dt}\qquad a_n=\frac{v^2}{R}\]"
              r"<p>\(a_\tau\), le long de la vitesse : la valeur change. \(a_n\), vers le centre : la direction change.</p>", label="Outil 5. Les accélérations tangentielle et normale")
    + copie(p(r"\(v\) constante : \(a_\tau=0\). \(a_n=\dfrac{10^2}{20}\), <u>\(a=5\mss\), vers \(O\)</u>.", r"Quart de cercle : \(CD=\dfrac{\pi R}{2}\approx31{,}4\ \mathrm m\), parcouru en "
              r"\(\dfrac{31{,}4}{10}\), <u>environ \(3{,}1\ \mathrm s\)</u>."))
    + r"""
<h4>Le bilan : quel outil choisir ?</h4>
<p>Le réflexe de tout le parcours : <strong>« Que me donne-t-on, que me demande-t-on, et quel outil je prends ? »</strong></p>"""
    + tableau(["Je connais", "Je cherche", "L'outil"],
              [["\\(x(t)\\)", "la vitesse, puis l'accélération", "<strong>je dérive</strong>"], ["\\(a\\), et les conditions initiales", "la vitesse, puis la position", "<strong>je prends les primitives</strong>"],
               ["\\(a\\) constante, pas de durée", "une vitesse ou une distance", "\\(v^2-v_0^2=2a\\,(x-x_0)\\)"], ["une trajectoire courbe", "l'accélération", "<strong>\\(a_\\tau\\) et \\(a_n\\)</strong>"],
               ["le graphe de \\(v(t)\\)", "l'accélération ou la distance", "la pente ou l'aire"]])
    + examen(p(r"Avant toute équation horaire, écris ton choix : origine des positions, sens de l'axe, origine des dates. Sans cela, tes équations ne veulent rien dire."), label="Au bac"),

    p(r"L'aide-mémoire des outils. <strong>Tu n'as pas à l'apprendre d'un bloc</strong> : reviens-y quand un exercice te le demande.")
    + memo("Dériver", r"On donne \(x(t)\), on demande \(v\) ou \(a\).", r"\[v=\frac{dx}{dt}\qquad a=\frac{dv}{dt}\]", r"Remplacer \(t\) par sa valeur <strong>avant</strong> de dériver. On dérive d'abord, on "
           r"remplace ensuite.")
    + memo("Remonter par les primitives", r"On donne \(a\), on demande \(v\) ou \(x\).", r"\[v=at+v_0\qquad x=\tfrac12at^2+v_0t+x_0\]", r"Oublier \(v_0\) ou \(x_0\), ou utiliser ces formules quand \(a\) change avec le temps.",
           volet("Démonstration", p(r"\(a\) est constante. Une fonction dont la dérivée est \(a\) s'écrit \(v=at+C_1\). À \(t=0\), \(v=v_0\), donc \(C_1=v_0\).",
                                    r"Une fonction dont la dérivée est \(at+v_0\) s'écrit \(x=\frac12at^2+v_0t+C_2\). À \(t=0\), \(x=x_0\), donc \(C_2=x_0\).")))
    + memo("La relation sans le temps", r"Ni donnée ni demandée : la durée n'apparaît pas dans la question.", r"\[v^2-v_0^2=2a\,(x-x_0)\]", r"L'utiliser quand \(a\) n'est pas constante.",
           volet("Démonstration", p(r"De \(v=at+v_0\), on tire \(t=\dfrac{v-v_0}{a}\).", r"\(x-x_0=\frac12at^2+v_0t=\dfrac{(v-v_0)^2}{2a}+\dfrac{v_0(v-v_0)}{a}=\dfrac{(v-v_0)(v-v_0+2v_0)}{2a}=\dfrac{v^2-v_0^2}{2a}\).")))
    + memo("Accéléré ou retardé ?", r"On demande la nature du mouvement.", r"<p>Le signe de \(a\cdot v\) : positif, accéléré ; négatif, retardé.</p>",
           r"Dire « \(a\lt0\), donc il ralentit ». Un mobile qui recule (\(v\lt0\)) avec \(a\lt0\) va de plus en plus vite.")
    + memo("Vitesse moyenne", r"On demande une vitesse sur tout un trajet.", r"\[v_m=\frac{\text{distance totale}}{\text{durée totale}}\]", r"Faire la moyenne des vitesses. Ici, toute la course de la moto : "
           r"\(\dfrac{176{,}4}{22{,}1}\approx8\ms\)."),

    p(r"Une équation horaire, et un mobile qui fait demi-tour. <strong>Avant de calculer</strong>, écris l'outil à côté de chaque question.")
    + volet("Vérifier mes choix d'outils", p(r"Questions 1 et 2 : je connais \(x(t)\) → je dérive.", r"Question 3 : une date où \(v=0\).", r"Question 4 : le signe de \(a\cdot v\).", r"Question 5 : la position, avec l'équation "
              r"horaire.", r"Question 6 : je découpe au demi-tour."))
    + guide(p(r"Un robot se déplace sur un axe \((Ox)\). Son équation horaire est \(x=-t^2+8t+5\) (\(x\) en mètres, \(t\) en secondes, \(t\geq0\))."),
            [(r"Où est-il à \(t=0\) ? Établis l'expression de sa vitesse.", p(r"Remplace \(t\) par 0, puis dérive."), p(r"<u>\(x_0=5\ \mathrm m\)</u>. \(v=\dfrac{dx}{dt}\), <u>\(v=-2t+8\)</u>.")),
             (r"Calcule son accélération, puis sa vitesse initiale.", p(r"Dérive encore. Ou compare avec \(\frac12at^2+v_0t+x_0\)."),
              p(r"<u>\(a=-2\mss\)</u>, constante. <u>\(v_0=8\ms\)</u>. L'autre façon : \(\frac12a=-1\), donc \(a=-2\).")),
             (r"À quelle date s'arrête-t-il ? Où est-il alors ?", p(r"« S'arrête » : \(v=0\)."), p(r"\(-2t+8=0\), <u>\(t=4\ \mathrm s\)</u>. \(x=-16+32+5\), <u>\(x=21\ \mathrm m\)</u>.")),
             (r"Quelle est la nature du mouvement avant et après cette date ?", p(r"\(a\) est négative tout le temps. Et \(v\) ?"),
              p(r"Avant : \(v\gt0\), \(a\cdot v\lt0\), <u>retardé</u>. Après : \(v\lt0\), \(a\cdot v\gt0\), <u>accéléré</u>, dans l'autre sens.")),
             (r"À quelle date repasse-t-il à son point de départ ?", p(r"\(x=5\)."), p(r"\(-t^2+8t=0\), donc \(t=0\) ou <u>\(t=8\ \mathrm s\)</u>.")),
             (r"Quelle distance a-t-il parcourue entre \(0\) et \(6\ \mathrm s\) ?", p(r"Ce n'est pas \(x(6)-x(0)\) : il a fait demi-tour."),
              p(r"Aller : \(21-5=16\ \mathrm m\). \(x(6)=-36+48+5=17\) : retour de \(4\ \mathrm m\). <u>Distance : \(20\ \mathrm m\)</u>, alors que \(x(6)-x(0)=12\ \mathrm m\)."))]),

    exercice(1, "★",
             p(r"<strong>Accéléré ou retardé ?</strong> Voici, à un instant, la vitesse et l'accélération de quatre mobiles sur un axe (en unités SI).")
             + tableau(["Mobile", "\\(v\\)", "\\(a\\)"], [["A", "\\(5\\)", "\\(2\\)"], ["B", "\\(5\\)", "\\(-2\\)"], ["C", "\\(-5\\)", "\\(-2\\)"], ["D", "\\(-5\\)", "\\(2\\)"]])
             + p(r"a) Lesquels vont dans le sens de l'axe ?", r"b) Lesquels accélèrent ? Lesquels ralentissent ?", r"c) Lesquels vont s'arrêter ? Dans combien de temps, si \(a\) reste constante ?"),
             p(r"Le sens, c'est le signe de \(v\). Accéléré ou retardé, c'est le signe du produit \(a\cdot v\)."),
             p(r"a) \(v\gt0\) : <u>A et B</u>.", r"b) \(a\cdot v\gt0\) : <u>A et C accélèrent</u>. \(a\cdot v\lt0\) : <u>B et D ralentissent</u>.", r"c) B et D : \(0=at+v\), <u>\(t=2{,}5\ \mathrm s\)</u> pour les deux."))
    + exercice(2, "★★",
               p(r"<strong>Lire un graphe de vitesse.</strong> Un bus roule en ligne droite entre deux arrêts. Voici sa vitesse.")
               + figure("cin-graphe-trois", alt="La vitesse monte de 0 à 12 m/s en 4 s, reste à 12 jusqu'à 10 s, puis redescend à 0 à 12 s.")
               + p(r"a) Décris les trois phases et calcule l'accélération de chacune.", r"b) Calcule la distance entre les deux arrêts.", r"c) Calcule la vitesse moyenne."),
               p(r"Accélération : la pente. Distance : l'aire sous la courbe (deux triangles et un rectangle)."),
               p(r"a) De \(0\) à \(4\ \mathrm s\) : \(a=\dfrac{12}{4}\), <u>\(3\mss\)</u>, accéléré. De \(4\) à \(10\ \mathrm s\) : <u>\(a=0\)</u>, uniforme. De \(10\) à \(12\ \mathrm s\) : \(a=\dfrac{0-12}{2}\), "
                 r"<u>\(-6\mss\)</u>, retardé.", r"b) \(\dfrac{4\times12}{2}+6\times12+\dfrac{2\times12}{2}=24+72+12\), <u>\(108\ \mathrm m\)</u>.", r"c) \(\dfrac{108}{12}\), <u>\(9\ms\)</u>."))
    + exercice(3, "★★",
               p(r"<strong>Une accélération qui change.</strong> La vitesse d'un mobile sur un axe est \(v=12-3t^2\) (SI, \(t\geq0\)). À \(t=0\), il est en \(O\).", r"a) Établis son équation horaire.",
                 r"b) À quelle date s'arrête-t-il ? Où ?", r"c) Exprime son accélération. Le mouvement est-il uniformément varié ?", r"d) Un élève utilise \(v^2-v_0^2=2a\,x\) avec \(a=-12\mss\), la valeur à l'arrêt. Que trouve-t-il ? Explique son erreur."),
               p(r"Primitive pour \(x\), dérivée pour \(a\)."),
               p(r"a) \(x=12t-t^3+C\), et \(x(0)=0\) donne <u>\(x=12t-t^3\)</u>.", r"b) \(v=0\) : \(t^2=4\), <u>\(t=2\ \mathrm s\)</u>, et \(x=24-8\), <u>\(x=16\ \mathrm m\)</u>.", r"c) <u>\(a=-6t\)</u> : elle change avec le temps, <u>non</u>.",
                 r"d) \(x=\dfrac{144}{24}=6\ \mathrm m\) au lieu de \(16\ \mathrm m\). Cette relation suppose \(a\) constante."))
    + exercice(4, "★★★ type bac",
               p(r"<strong>Le train entre deux gares.</strong> Un train part sans vitesse d'une gare \(A\). Il accélère à \(1\mss\) jusqu'à \(18\ms\), garde cette vitesse, puis freine à \(1{,}5\mss\) et s'arrête à la gare \(B\). La distance \(AB\), en "
                 r"ligne droite, est \(1170\ \mathrm m\).",
                 r"1. Calcule la durée et la longueur de la phase de démarrage.", r"2. Calcule la durée et la longueur du freinage.", r"3. Déduis-en la longueur et la durée de la phase à vitesse constante.", r"4. Trace l'allure de \(v(t)\) et retrouve \(AB\) sur "
                 r"le graphe.", r"5. Calcule la vitesse moyenne, en \(\mathrm{km/h}\).", r"6. Avec l'origine des dates au départ, écris l'équation horaire de la deuxième phase."),
               p(r"Une phase, un jeu d'équations. Question 6 : la phase commence à \(t_1\) et à \(x_1\), pas à zéro."),
               p(r"1. \(v=t\) : <u>\(t_1=18\ \mathrm s\)</u>. \(d_1=\frac12\times18^2\), <u>\(d_1=162\ \mathrm m\)</u>.", r"2. \(0=-1{,}5t+18\), <u>\(t_3=12\ \mathrm s\)</u>. \(0-18^2=-3\,d_3\), <u>\(d_3=108\ \mathrm m\)</u>.",
                 r"3. \(d_2=1170-162-108\), <u>\(d_2=900\ \mathrm m\)</u>. \(t_2=\dfrac{900}{18}\), <u>\(t_2=50\ \mathrm s\)</u>.", r"4. Un trapèze : petite base \(50\), grande base \(80\), hauteur \(18\). Aire : \(\dfrac{(50+80)\times18}{2}=1170\ \mathrm m\).",
                 r"5. \(\dfrac{1170}{80}\approx14{,}6\ms\), <u>environ \(53\ \mathrm{km/h}\)</u>.", r"6. \(x=18\,(t-18)+162\), soit <u>\(x=18t-162\)</u>, pour \(18\leq t\leq68\ \mathrm s\)."),
               p(r"À la question 6, écrire \(x=18t+162\) est l'erreur la plus fréquente : à \(t=18\ \mathrm s\), cela donnerait \(486\ \mathrm m\).")),

    qcm("sortie", [
        (r"\(x=3t^2-6t+1\). La vitesse est :", [r"\(3t-6\)", r"\(6t-6\)", r"\(6\)"], 1, r"On dérive terme à terme."),
        (r"Un mobile a \(v=-4\ms\) et \(a=-1\mss\). Il :", [r"va de plus en plus vite", r"ralentit", r"est arrêté"], 0, r"\(a\cdot v=4\gt0\) : accéléré, dans le sens contraire de l'axe."),
        (r"Sur le graphe de \(v(t)\), la distance parcourue est :", [r"la pente", r"l'ordonnée", r"l'aire sous la courbe"], 2, r"La pente donne l'accélération."),
        (r"Une moto prend un virage à vitesse constante. Son accélération est :", [r"nulle", r"dirigée vers le centre du virage", r"dirigée vers l'avant"], 1, r"La direction de la vitesse change."),
        (r"On connaît \(a\), \(v_0\) et la distance ; on cherche \(v\). Le plus direct :", [r"\(v^2-v_0^2=2a\,d\)", r"\(x=\frac12at^2+v_0t\)", r"\(v=\dfrac dt\)"], 0, r"Pas de durée dans la question."),
    ]),
    a_retenir([
        r"Je choisis d'abord : une origine, un axe, une origine des dates.", r"\(x\) → \(v\) → \(a\) : je dérive. \(a\) → \(v\) → \(x\) : je prends les primitives, avec les conditions initiales.",
        r"Accéléré si \(a\cdot v\gt0\), retardé si \(a\cdot v\lt0\).", r"Graphe de \(v(t)\) : la pente est \(a\), l'aire est la distance.", r"Dans un virage, il y a toujours une accélération vers le centre : \(a_n=\dfrac{v^2}{R}\).",
    ]),
)

# ---------------------------------------------------------------- Mouvement dans le plan
CORPS["vecteurs"] = etape(
    qcm("entree", [
        (r"La norme du vecteur de coordonnées \((3\,;\,4)\) est :", [r"\(7\)", r"\(5\)", r"\(\sqrt7\)"], 1, r"\(\sqrt{3^2+4^2}=5\)."),
        (r"\(x=2t\). Alors \(t\) vaut :", [r"\(2x\)", r"\(x-2\)", r"\(\dfrac x2\)"], 2, r"On divise par 2."),
        (r"\(\cos^2u+\sin^2u\) vaut :", [r"\(1\)", r"\(0\)", r"\(2\)"], 0, r"Pour tout angle \(u\)."),
    ]),
    objectif(r"L'objet ne va plus en ligne droite : un ballon, un drone. Il faut deux coordonnées, \(x\) et \(y\).",
             r"C'est la base du projectile et de la particule dans un champ électrique, deux grands classiques du bac.",
             r"Rien de nouveau : on applique les outils <strong>une fois sur \(x\), une fois sur \(y\)</strong>. Ensuite, on rassemble.")
    + video("cin-vecteurs.mp4", "Le mouvement dans le plan : une fois sur x, une fois sur y", "4 min 00")
    + figure("plan-vecteurs", alt="Une trajectoire courbe ; au point M, le vecteur position part de O, la vitesse est tangente et l'accélération est vers le bas.",
             legende=r"\(\overrightarrow{OM}\) part de l'origine. \(\vec v\) est tangent à la trajectoire. \(\vec a\) est du côté creux.")
    + retenir(corps=r"\[\overrightarrow{OM}\begin{pmatrix}x\\y\end{pmatrix}\ \longrightarrow\ \vec v\begin{pmatrix}\dot x\\\dot y\end{pmatrix}\ \longrightarrow\ \vec a\begin{pmatrix}\ddot x\\\ddot y\end{pmatrix}\]"
              r"<p>De gauche à droite, je dérive. De droite à gauche, je prends les primitives.</p>\[v=\sqrt{v_x^2+v_y^2}\qquad a=\sqrt{a_x^2+a_y^2}\]", label="La chaîne, sur chaque axe")
    + p(r"<strong>Une notation.</strong> \(\dot x\) (« x point ») veut dire \(\dfrac{dx}{dt}\). \(\ddot x\) : on a dérivé deux fois.")
    + r"""<h4>Que me demande-t-on, et quel outil je prends ?</h4>"""
    + tableau(["La question", "Ce que je fais"], [["Vecteur vitesse, vecteur accélération", "je dérive \\(x\\) et \\(y\\)"], ["Équations horaires à partir de \\(\\vec a\\)", "primitives, avec \\(\\vec v_0\\) puis la position de départ"],
               ["Équation de la trajectoire", "j'élimine \\(t\\) entre \\(x\\) et \\(y\\)"], ["Point le plus haut, vitesse horizontale", "\\(v_y=0\\)"], ["Accéléré ou retardé ?", "le signe de \\(\\vec v\\cdot\\vec a=v_xa_x+v_ya_y\\)"]])
    + examen(p(r"Équation horaire et équation de la trajectoire sont deux choses différentes. Dans la première, il y a \(t\). Dans la seconde, il n'y a plus que \(x\) et \(y\)."), label="Au bac"),

    fiche(1, "Dériver : de la position à l'accélération", figure("plan-vecteurs", alt="La trajectoire, avec la position, la vitesse et l'accélération en M."),
          r"\(\vec v\) et \(\vec a\) à une date donnée.", r"Je dérive chaque coordonnée, puis je remplace \(t\).", r"\[v_x=\dot x,\ v_y=\dot y\qquad a_x=\ddot x,\ a_y=\ddot y\]",
          r"Additionner \(v_x\) et \(v_y\) pour avoir \(v\). Ce sont deux directions perpendiculaires : on utilise Pythagore.",
          p(r"\(x=3t\) et \(y=-t^2+4t\) (SI).", r"\(\vec v\,(3\ ;\,-2t+4)\) et \(\vec a\,(0\ ;\,-2)\).", r"À \(t=0\) : \(\vec v\,(3\ ;\,4)\), <u>\(v=5\ms\)</u>. À \(t=2\ \mathrm s\) : \(\vec v\,(3\ ;\,0)\), <u>\(v=3\ms\)</u>, horizontale.",
            r"L'accélération est la même à toute date : <u>\(a=2\mss\)</u>, vers le bas.", r"Direction de \(\vec v\) à \(t=0\) : \(\tan\alpha=\dfrac43\), <u>\(\alpha\approx53^\circ\)</u> avec l'horizontale."))
    + fiche(2, "Remonter : de l'accélération à la position", figure("plan-vecteurs", alt="La trajectoire d'un mobile d'accélération constante."),
            r"Les équations horaires.", r"Primitives, deux fois. À chaque fois, une constante à trouver avec les conditions initiales.", r"<p>\(\vec a\) constante : sur chaque axe, \(v=at+v_0\), puis \(x=\frac12at^2+v_0t+x_0\).</p>",
            r"Ajouter \(v_0\) entière sur les deux axes. Chaque axe a sa propre composante : \(v_{0x}\) et \(v_{0y}\).",
            p(r"\(\vec a\,(0\ ;\,-10)\), \(\vec v_0\,(6\ ;\,8)\), départ en \(A\,(0\ ;\,4)\).", r"<strong>Vitesse</strong> : \(v_x=6\) ; \(v_y=-10t+8\).", r"<strong>Position</strong> : \(x=6t+0\) ; \(y=-5t^2+8t+4\).",
              r"<strong>Point le plus haut</strong> : \(v_y=0\), \(t=0{,}8\ \mathrm s\), <u>\(y=7{,}2\ \mathrm m\)</u>.", r"<strong>Retour à \(y=0\)</strong> : \(-5t^2+8t+4=0\), <u>\(t=2\ \mathrm s\)</u>, et <u>\(x=12\ \mathrm m\)</u>."))
    + fiche(3, "La trajectoire", figure("plan-vecteurs", alt="Une trajectoire en arc de parabole."),
            r"L'équation reliant \(x\) et \(y\), et sa nature.", r"J'isole \(t\) dans l'équation la plus simple, puis je remplace dans l'autre.",
            r"<p>\(y=\alpha x+\beta\) : droite. \(y=\alpha x^2+\beta x+\gamma\) : parabole. \((x-x_C)^2+(y-y_C)^2=R^2\) : cercle.</p>",
            r"Chercher à isoler \(t\) quand il y a des cosinus et des sinus. Dans ce cas, on utilise \(\cos^2+\sin^2=1\).",
            p(r"<strong>Parabole.</strong> \(x=3t\) et \(y=-t^2+4t\). \(t=\dfrac x3\), donc <u>\(y=-\dfrac{x^2}{9}+\dfrac{4x}{3}\)</u>. Comme \(t\geq0\), c'est l'arc où \(x\geq0\).",
              r"<strong>Cercle.</strong> \(x=4\cos2t\) et \(y=4\sin2t\). \(x^2+y^2=16\,(\cos^22t+\sin^22t)=16\) : <u>cercle de centre \(O\) et de rayon \(4\ \mathrm m\)</u>."))
    + fiche(4, "Accéléré ou retardé, dans le plan", figure("plan-vecteurs", alt="En M, l'angle entre la vitesse et l'accélération dépasse 90 degrés : le mouvement est retardé."),
            r"La nature du mouvement, et la vitesse minimale.", r"Le produit scalaire \(\vec v\cdot\vec a\).", r"<p>\(\vec v\cdot\vec a\gt0\) : accéléré. \(\lt0\) : retardé. \(=0\) : la vitesse est minimale ou maximale, ou bien elle est constante.</p>",
            r"Regarder seulement le signe de \(a_y\). Il faut les deux vecteurs.",
            p(r"\(\vec v\,(3\ ;\,-2t+4)\) et \(\vec a\,(0\ ;\,-2)\).", r"\(\vec v\cdot\vec a=3\times0-2(-2t+4)=4t-8\).", r"\(t\lt2\ \mathrm s\) : négatif, <u>retardé</u>. \(t\gt2\ \mathrm s\) : positif, <u>accéléré</u>.", r"À \(t=2\ \mathrm s\), la vitesse est minimale : "
              r"\(3\ms\)."),
            volet("Pourquoi le produit scalaire ?", p(r"\(v^2=\vec v\cdot\vec v\). On dérive : \(\dfrac{d(v^2)}{dt}=2\,\vec v\cdot\vec a\).", r"Si le produit est positif, \(v^2\) augmente, donc \(v\) aussi."))),

    p(r"Tout sur un seul mouvement : dériver, trouver la trajectoire, la discuter.")
    + guide(p(r"Un mobile se déplace dans un plan. Ses équations horaires sont \(x=2t\) et \(y=t^2-4t+3\) (SI, \(t\geq0\))."),
            [(r"Où est-il à \(t=0\) ? Établis l'équation de sa trajectoire.", p(r"\(t=\dfrac x2\)."), p(r"<u>\(M_0\,(0\ ;\,3)\)</u>. \(y=\dfrac{x^2}{4}-2x+3\) : <u>arc de parabole</u>, avec \(x\geq0\).")),
             (r"À quelles dates, et en quels points, coupe-t-il l'axe \((Ox)\) ?", p(r"\(y=0\)."), p(r"\(t^2-4t+3=0\) : \(t=1\ \mathrm s\) et \(t=3\ \mathrm s\). Points <u>\((2\ ;\,0)\) et \((6\ ;\,0)\)</u>.")),
             (r"Donne les vecteurs vitesse et accélération.", p(r"Dérive chaque coordonnée."), p(r"<u>\(\vec v\,(2\ ;\,2t-4)\)</u> et <u>\(\vec a\,(0\ ;\,2)\)</u>, constante.")),
             (r"À quelle date la vitesse est-elle horizontale ? Donne la position et la vitesse.", p(r"\(v_y=0\)."), p(r"<u>\(t=2\ \mathrm s\)</u>, en \((4\ ;\,-1)\), avec \(\vec v\,(2\ ;\,0)\) : <u>\(v=2\ms\)</u>.")),
             (r"Le mouvement est-il accéléré ou retardé ?", p(r"Signe de \(\vec v\cdot\vec a\)."), p(r"\(\vec v\cdot\vec a=2(2t-4)=4(t-2)\). <u>Retardé avant \(2\ \mathrm s\), accéléré après.</u>")),
             (r"Calcule la valeur de la vitesse à \(t=0\) et à \(t=3\ \mathrm s\), et l'angle avec l'horizontale à \(3\ \mathrm s\).", p(r"Pythagore, puis tangente."),
              p(r"\(t=0\) : \(\sqrt{4+16}\), <u>\(4{,}5\ms\)</u>. \(t=3\) : \(\sqrt{4+4}\), <u>\(2{,}8\ms\)</u>. \(\tan\theta=\dfrac22\), <u>\(45^\circ\)</u>, vers le haut."))]),

    exercice(1, "★", p(r"<strong>Tout droit.</strong> Équations horaires : \(x=2t+1\) et \(y=-4t+6\) (SI, \(t\geq0\)).", r"a) Établis l'équation de la trajectoire et nomme-la.", r"b) Calcule la vitesse et l'accélération. Quelle est la nature du mouvement ?", r"c) En quel point "
             r"coupe-t-il l'axe \((Ox)\) ?"), p(r"\(t=\dfrac{x-1}{2}\)."),
             p(r"a) \(y=-2(x-1)+6\), <u>\(y=-2x+8\) : une droite</u> (la partie où \(x\geq1\)).", r"b) \(\vec v\,(2\ ;\,-4)\), \(v=\sqrt{20}\), <u>\(v\approx4{,}5\ms\)</u>, constante ; \(\vec a=\vec 0\). <u>Rectiligne uniforme.</u>", r"c) \(y=0\) à \(t=1{,}5\ \mathrm s\) : "
               r"<u>\((4\ ;\,0)\)</u>."))
    + exercice(2, "★★", p(r"<strong>Un cercle qui n'est pas centré en \(O\).</strong> Équations horaires : \(x=3+2\cos(\pi t)\) et \(y=2\sin(\pi t)\) (SI).", r"a) Montre que la trajectoire est un cercle. Donne son centre et son rayon.", r"b) Montre que la vitesse a une valeur "
               r"constante, et calcule-la.", r"c) Montre que l'accélération est dirigée vers le centre \(C\).", r"d) Combien de temps dure un tour ?"),
               p(r"a) Isole \(\cos(\pi t)\) et \(\sin(\pi t)\). c) Compare \(\vec a\) à \(\overrightarrow{CM}\)."),
               p(r"a) \((x-3)^2+y^2=4\) : <u>cercle de centre \(C\,(3\ ;\,0)\) et de rayon \(2\ \mathrm m\)</u>.", r"b) \(v_x=-2\pi\sin(\pi t)\), \(v_y=2\pi\cos(\pi t)\) : \(v=2\pi\), <u>\(v\approx6{,}3\ms\)</u>.",
                 r"c) \(a_x=-2\pi^2\cos(\pi t)\), \(a_y=-2\pi^2\sin(\pi t)\). Or \(\overrightarrow{CM}\,(2\cos(\pi t)\ ;\,2\sin(\pi t))\), donc <u>\(\vec a=-\pi^2\,\overrightarrow{CM}\)</u> : de \(M\) vers \(C\).",
                 r"d) \(\dfrac{2\pi R}{v}=\dfrac{4\pi}{2\pi}\), <u>\(2\ \mathrm s\)</u>."))
    + exercice(3, "★★", p(r"<strong>À partir de l'accélération.</strong> Un mobile a une accélération constante \(\vec a\,(4\ ;\,0)\). À \(t=0\), il est en \(O\) avec \(\vec v_0\,(-4\ ;\,3)\) (SI).", r"a) Établis les équations horaires.", r"b) À quelle date la vitesse est-elle "
               r"parallèle à \((Oy)\) ? Où est-il ?", r"c) Établis l'équation de la trajectoire, sous la forme \(x=f(y)\).", r"d) À quelle date repasse-t-il par l'axe \((Oy)\) ? Calcule sa vitesse. Compare à \(v_0\)."),
               p(r"Ici, c'est \(y\) qui est simple : \(y=3t\). Isole \(t\) dans celle-là."),
               p(r"a) \(v_x=4t-4\), \(v_y=3\). <u>\(x=2t^2-4t\) ; \(y=3t\)</u>.", r"b) \(v_x=0\) : <u>\(t=1\ \mathrm s\), en \((-2\ ;\,3)\)</u>.", r"c) \(t=\dfrac y3\) : <u>\(x=\dfrac{2y^2}{9}-\dfrac{4y}{3}\)</u>, parabole couchée.",
                 r"d) \(x=0\) : \(t=0\) ou <u>\(t=2\ \mathrm s\)</u>. \(\vec v\,(4\ ;\,3)\), <u>\(v=5\ms\)</u>, la même valeur qu'au départ."))
    + exercice(4, "★★★ type bac", p(r"<strong>Le drone.</strong> Un drone décolle de \(O\) à \(t=0\) avec \(\vec v_0\,(0\ ;\,6)\) : l'axe \((Oy)\) est vertical, vers le haut. Le vent et ses moteurs lui donnent une accélération constante \(\vec a\,(1\ ;\,-1)\) (SI).",
               r"1. Établis les coordonnées du vecteur vitesse, puis les équations horaires.", r"2. À quelle date atteint-il sa hauteur maximale ? Donne sa position et sa vitesse à cet instant.", r"3. À quelle date, et à quelle distance de \(O\), retombe-t-il au sol ?",
               r"4. Calcule la valeur de sa vitesse au sol et l'angle qu'elle fait avec l'horizontale.", r"5. À quelle date sa vitesse est-elle minimale ? Calcule-la.", r"6. Montre que l'équation de la trajectoire est \(y=6\sqrt{2x}-x\)."),
               p(r"5. \(\vec v\cdot\vec a=0\), ou bien étudie \(v^2\). 6. \(t\geq0\), donc \(t=\sqrt{2x}\)."),
               p(r"1. \(v_x=t\) ; \(v_y=-t+6\). <u>\(x=\frac12t^2\) ; \(y=-\frac12t^2+6t\)</u>.", r"2. \(v_y=0\) : <u>\(t=6\ \mathrm s\)</u>, en <u>\((18\ ;\,18)\)</u>. \(\vec v\,(6\ ;\,0)\), <u>\(v=6\ms\)</u>.",
                 r"3. \(y=0\) : \(t\left(6-\dfrac t2\right)=0\), <u>\(t=12\ \mathrm s\)</u>, et <u>\(x=72\ \mathrm m\)</u>.", r"4. \(\vec v\,(12\ ;\,-6)\) : \(v=\sqrt{180}\), <u>\(v\approx13{,}4\ms\)</u>. \(\tan\theta=\dfrac{6}{12}\), <u>\(\theta\approx27^\circ\)</u> sous l'horizontale.",
                 r"5. \(\vec v\cdot\vec a=t-(-t+6)=2t-6\), nul à <u>\(t=3\ \mathrm s\)</u>. \(\vec v\,(3\ ;\,3)\), <u>\(v\approx4{,}2\ms\)</u>.", r"6. \(t=\sqrt{2x}\) donne \(\frac12t^2=x\) et \(6t=6\sqrt{2x}\), donc \(y=-x+6\sqrt{2x}\)."),
               p(r"La vitesse n'est pas minimale au point le plus haut : ici, l'accélération n'est pas verticale.")),

    qcm("sortie", [
        (r"\(x=t^2\), \(y=2t\). Le vecteur vitesse à \(t=1\ \mathrm s\) est :", [r"\((1\ ;\,2)\)", r"\((2\ ;\,2)\)", r"\((2\ ;\,0)\)"], 1, r"\((2t\ ;\,2)\)."),
        (r"Sa valeur est alors :", [r"\(4\ms\)", r"\(2\ms\)", r"\(2{,}8\ms\)"], 2, r"\(\sqrt{4+4}\)."),
        (r"L'équation de la trajectoire contient :", [r"\(x\) et \(y\)", r"\(x\) et \(t\)", r"\(v\) et \(t\)"], 0, r"Le temps a été éliminé."),
        (r"Le vecteur vitesse est toujours :", [r"dirigé vers le centre", r"parallèle à l'accélération", r"tangent à la trajectoire"], 2, r"Dans le sens du mouvement."),
        (r"\(\vec v\cdot\vec a\lt0\) veut dire :", [r"mouvement retardé", r"mouvement accéléré", r"mouvement uniforme"], 0, r"\(v^2\) diminue."),
    ]),
    a_retenir([
        r"Deux axes, deux fois le même travail : je dérive ou je prends les primitives sur chacun.", r"\(v=\sqrt{v_x^2+v_y^2}\) : jamais une somme.", r"Trajectoire : j'élimine \(t\). Avec des cosinus et des sinus : \(\cos^2+\sin^2=1\).",
        r"\(\vec v\) est tangent à la trajectoire.", r"\(\vec v\cdot\vec a\) : positif, accéléré ; négatif, retardé.",
    ]),
)
