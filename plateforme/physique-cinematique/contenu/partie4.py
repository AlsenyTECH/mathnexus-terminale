"""Partie 4 · Vers le bac : problèmes, puis deux évaluations de deux heures.

Calculs contrôlés par outils/verif_cinematique.py. Sources d'inspiration : TD de cinématique de Wahab Diop, évaluations de
physique-p1-cinematique ; énoncés réécrits.
"""
from moteur.blocs import a_retenir, etape, examen, exercice, qcm, video

from _fiches import guide, objectif, p, tableau, volet
from _figures import figure

CORPS = {}

CORPS["problemes-bac"] = etape(
    qcm("entree", [
        (r"On donne \(\vec a\), \(\vec v_0\) et la position de départ. Pour la trajectoire, je commence par :", [r"dériver", r"prendre les primitives", r"calculer \(a_n\)"], 1, r"\(\vec a\) → \(\vec v\) → position → trajectoire."),
        (r"Un train change d'accélération. Je dois :", [r"garder la même équation", r"faire la moyenne des accélérations", r"écrire de nouvelles équations"], 2, r"Nouvelle phase."),
        (r"\(\ddot x=-16x\). Le mouvement est :", [r"sinusoïdal", r"uniformément varié", r"uniforme"], 0, r"\(\ddot x+\omega^2x=0\), avec \(\omega=4\ \mathrm{rad\cdot s^{-1}}\)."),
    ]),
    objectif(r"On rassemble tout le chapitre dans des problèmes où plusieurs mouvements se suivent ou se croisent.",
             r"Au bac, la cinématique est rarement seule : elle termine un exercice de dynamique. Il faut donc reconnaître vite le mouvement et sortir la bonne équation.",
             r"Un réflexe en deux temps : <strong>de quoi je pars ?</strong> (une équation, une accélération, un graphe, un texte) puis <strong>quel mouvement est-ce ?</strong>")
    + video("cin-problemes-bac.mp4", "Le ballon et la coureuse : mener un problème", "4 min 11")
    + r"""<h4>Reconnaître le mouvement</h4>"""
    + tableau(["Ce que je vois", "Le mouvement", "Mes équations"], [["\\(\\vec a=\\vec 0\\)", "rectiligne uniforme", "\\(x=vt+x_0\\)"], ["\\(a\\) constante, sur une droite", "rectiligne uniformément varié", "\\(v=at+v_0\\) ; \\(x=\\frac12at^2+v_0t+x_0\\)"],
               ["\\(\\vec a\\) constante, \\(\\vec v_0\\) d'une autre direction", "parabolique", "les précédentes, sur chaque axe"], ["\\(v\\) constante, \\(\\vec a\\) vers un point fixe", "circulaire uniforme", "\\(a=\\dfrac{v^2}{R}=R\\omega^2\\)"],
               ["\\(\\ddot x+\\omega^2x=0\\)", "rectiligne sinusoïdal", "\\(x=X_m\\cos(\\omega t+\\varphi)\\)"]])
    + examen(p(r"« Quelle est la nature du mouvement ? » : donne la <strong>trajectoire</strong>, puis l'<strong>adjectif</strong> (uniforme, uniformément varié, sinusoïdal), puis la <strong>justification</strong>."), label="Au bac"),

    p(r"Les erreurs qui coûtent le plus de points dans ce chapitre :")
    + r"""<ul>
<li><strong>Les unités.</strong> \(\mathrm{km/h}\) en \(\mathrm{m\cdot s^{-1}}\), tours en radians, centimètres en mètres. À faire <strong>avant</strong> le calcul.</li>
<li><strong>L'origine des dates.</strong> Une phase qui commence à \(t_1\) s'écrit avec \((t-t_1)\), ou avec un nouveau chronomètre. Il faut le dire.</li>
<li><strong>Les formules du MRUV partout.</strong> Elles sont fausses dès que l'accélération n'est pas constante, en particulier pour le mouvement sinusoïdal.</li>
<li><strong>Le signe.</strong> \(a\lt0\) ne veut pas dire « ralentit ». Regarde \(a\cdot v\).</li>
<li><strong>La norme.</strong> \(v=\sqrt{v_x^2+v_y^2}\), jamais \(v_x+v_y\).</li>
</ul>""",

    p(r"<strong>Problème guidé : le ballon et la coureuse.</strong> Un mouvement dans le plan, Frenet, puis une rencontre. On admet que l'accélération du ballon est \(\vec g\) : la dynamique dira pourquoi.")
    + volet("Vérifier mes choix d'outils", p(r"Question 1 : primitives.", r"Question 2 : j'élimine \(t\).", r"Question 3 : \(v_y=0\).", r"Question 4 : \(y=0\), puis la norme.", r"Question 5 : base de Frenet.", r"Question 6 : vitesse constante, même date."))
    + guide(p(r"Un ballon est lancé du point \(A\,(0\ ;\,3{,}2)\) avec la vitesse \(\vec v_0\,(8\ ;\,6)\). Son accélération est \(\vec a\,(0\ ;\,-10)\). \((Oy)\) est vertical vers le haut, le sol est à \(y=0\) (SI)."),
            [(r"Établis les équations horaires.", p(r"Primitives sur chaque axe, avec les conditions initiales."), p(r"\(v_x=8\) ; \(v_y=-10t+6\). <u>\(x=8t\) ; \(y=-5t^2+6t+3{,}2\)</u>.")),
             (r"Établis l'équation de la trajectoire.", p(r"\(t=\dfrac x8\)."), p(r"<u>\(y=-\dfrac{5}{64}x^2+0{,}75x+3{,}2\)</u> : arc de parabole.")),
             (r"Donne la position et la vitesse au point le plus haut.", p(r"\(v_y=0\)."), p(r"\(t=0{,}6\ \mathrm s\) : <u>\((4{,}8\ ;\,5{,}0)\)</u>, <u>\(v=8\ms\)</u>, horizontale.")),
             (r"À quelle date et où touche-t-il le sol ? Avec quelle vitesse ?", p(r"\(y=0\) : garde la solution positive."), p(r"\(\Delta=36+64=100\), <u>\(t=1{,}6\ \mathrm s\)</u>, <u>\(x=12{,}8\ \mathrm m\)</u>. \(\vec v\,(8\ ;\,-10)\), <u>\(v\approx12{,}8\ms\)</u>.")),
             (r"Calcule \(a_\tau\), \(a_n\) et le rayon de courbure au départ, puis au sommet.", p(r"\(a_\tau=\dfrac{\vec v\cdot\vec a}v\), puis Pythagore."),
              p(r"Départ : \(v=10\ms\), \(a_\tau=\dfrac{-60}{10}=-6\mss\), \(a_n=8\mss\), <u>\(\rho=12{,}5\ \mathrm m\)</u>. Sommet : \(a_\tau=0\), \(a_n=10\mss\), <u>\(\rho=6{,}4\ \mathrm m\)</u>.")),
             (r"Une coureuse est en \(x=20\ \mathrm m\) à l'instant du lancer. À quelle vitesse constante doit-elle courir pour être au point de chute à l'arrivée du ballon ?", p(r"Même durée que le vol."), p(r"\(\dfrac{20-12{,}8}{1{,}6}\), <u>\(4{,}5\ms\)</u>, vers le lanceur."))]),

    exercice(1, "★★★ type bac", p(r"<strong>Le train et la voiture.</strong> Une route droite longe une voie ferrée. À \(t=0\), un train part sans vitesse de la gare \(A\) avec \(a_1=0{,}5\mss\). Il atteint \(20\ms\), garde cette vitesse, puis freine avec \(a_3=-0{,}8\mss\) et s'arrête à la gare \(B\), à "
             r"\(2650\ \mathrm m\) de \(A\). À \(t=0\) aussi, une voiture passe devant \(A\) à \(15\ms\) constants, dans le même sens.", r"1. Calcule la durée et la longueur du démarrage, puis du freinage.", r"2. Déduis-en la durée totale du trajet.", r"3. Montre que le train ne rattrape pas la voiture pendant le "
             r"démarrage.", r"4. À quelle date et à quelle distance de \(A\) la rattrape-t-il ?", r"5. À quelle date l'avance de la voiture était-elle la plus grande ? Calcule-la.", r"6. Laquelle arrive la première en \(B\) ?"),
             p(r"3. Résous \(0{,}25t^2=15t\), puis compare la date à la durée du démarrage."),
             p(r"1. \(t_1=\dfrac{20}{0{,}5}\), <u>\(40\ \mathrm s\)</u>, \(d_1=0{,}25\times1600\), <u>\(400\ \mathrm m\)</u>. \(t_3=\dfrac{20}{0{,}8}\), <u>\(25\ \mathrm s\)</u>, \(d_3=\dfrac{400}{1{,}6}\), <u>\(250\ \mathrm m\)</u>.", r"2. \(d_2=2000\ \mathrm m\), \(t_2=100\ \mathrm s\). Total : "
               r"<u>\(165\ \mathrm s\)</u>.", r"3. \(0{,}25t^2=15t\) donne \(t=60\ \mathrm s\gt40\ \mathrm s\) : le démarrage est déjà fini, cette solution n'est pas valable.", r"4. \(x=20(t-40)+400=20t-400\). \(20t-400=15t\), <u>\(t=80\ \mathrm s\)</u>, à <u>\(1200\ \mathrm m\)</u> (avant le début du "
               r"freinage, à \(2400\ \mathrm m\)).", r"5. Même vitesse : \(0{,}5t=15\), <u>\(t=30\ \mathrm s\)</u>. \(450-225\), <u>\(225\ \mathrm m\)</u>.", r"6. Voiture : \(\dfrac{2650}{15}\approx177\ \mathrm s\). Train : \(165\ \mathrm s\). <u>Le train.</u>"))
    + exercice(2, "★★★ type bac", p(r"<strong>Le point et son ombre.</strong> Un point \(M\) tourne sur un cercle de centre \(O\) et de rayon \(5\ \mathrm{cm}\), dans le sens positif, à \(\omega=4\pi\ \mathrm{rad\cdot s^{-1}}\). À \(t=0\), l'angle \((\overrightarrow{Ox},\overrightarrow{OM})\) vaut \(\dfrac\pi3\). Une lampe éclaire "
               r"\(M\) : son ombre \(H\) se déplace sur l'axe \((Ox)\).") + figure("pb-ombre", alt="Le point M sur le cercle et sa projection H sur l'axe Ox.")
               + p(r"1. Quelle est la nature du mouvement de \(M\) ? Calcule sa période, sa vitesse et son accélération.", r"2. Écris l'angle \(\theta(t)\), puis montre que l'abscisse de \(H\) est \(x=5\cos\left(4\pi t+\dfrac\pi3\right)\), en \(\mathrm{cm}\).", r"3. Quelle est la nature du mouvement de \(H\) ? Donne "
                   r"son amplitude et sa période.", r"4. Compare la vitesse maximale de \(H\) à la vitesse de \(M\). À quel moment sont-elles égales ?", r"5. À quelle date \(H\) passe-t-il pour la première fois en \(O\) ?", r"6. Calcule la valeur de la vitesse de \(H\) à \(t=0\)."),
               p(r"Dans le triangle \(OHM\), rectangle en \(H\) : \(OH=OM\cos\theta\)."),
               p(r"1. <u>Circulaire uniforme.</u> \(T=\dfrac{2\pi}{4\pi}\), <u>\(0{,}5\ \mathrm s\)</u> ; \(v=0{,}05\times4\pi\), <u>\(0{,}63\ms\)</u> ; \(a=0{,}05\times(4\pi)^2\), <u>\(7{,}9\mss\)</u>, vers \(O\).", r"2. \(\theta=4\pi t+\dfrac\pi3\). \(x=OM\cos\theta\), d'où le résultat.",
                 r"3. <u>Rectiligne sinusoïdal</u>, d'amplitude \(5\ \mathrm{cm}\) et de période \(0{,}5\ \mathrm s\), comme \(M\).", r"4. \(v_{\max}=X_m\omega=0{,}63\ms\) : <u>la même</u>. Quand \(H\) passe en \(O\) : \(\vec v_M\) est alors parallèle à \((Ox)\).", r"5. \(4\pi t+\dfrac\pi3=\dfrac\pi2\), "
                 r"<u>\(t\approx0{,}042\ \mathrm s\)</u>.", r"6. \(|v|=4\pi\sqrt{25-6{,}25}\approx54\ \mathrm{cm\cdot s^{-1}}\), <u>\(0{,}54\ms\)</u>."), p(r"Voilà d'où viennent les mots « pulsation » et « phase » : un mouvement sinusoïdal est l'ombre d'un mouvement circulaire uniforme."))
    + exercice(3, "★★★ type bac", p(r"<strong>Deux bateaux.</strong> Dans un repère \((O,x,y)\) gradué en mètres, un bateau \(A\) part de \(O\) à \(t=0\) avec la vitesse constante \(\vec v_A\,(4\ ;\,3)\). Un bateau \(B\), arrêté en \((0\ ;\,300)\), démarre au même instant avec une accélération constante \(\vec a_B\,(0{,}08\ ;\,0)\) "
               r"(SI).", r"1. Établis les équations horaires de \(A\) et de \(B\).", r"2. Établis les équations des deux trajectoires. En quel point se coupent-elles ?", r"3. Y a-t-il collision ? Justifie avec les dates.", r"4. Calcule la vitesse de \(B\) quand il passe en ce point.", r"5. Avec quelle accélération \(B\) "
               r"passerait-il en ce point en même temps que \(A\) ? Qu'en conclus-tu ?"),
               p(r"Deux trajectoires qui se coupent ne font pas une collision. Calcule la date de passage de chacun."),
               p(r"1. \(A\) : <u>\(x=4t\), \(y=3t\)</u>. \(B\) : <u>\(x=0{,}04t^2\), \(y=300\)</u>.", r"2. \(A\) : \(y=\dfrac34x\). \(B\) : la droite \(y=300\). Elles se coupent en <u>\((400\ ;\,300)\)</u>.",
                 r"3. \(A\) y est à \(t=100\ \mathrm s\). \(B\) : \(0{,}04t^2=400\), \(t=100\ \mathrm s\). <u>Même point, même date : collision.</u>", r"4. \(v_B=0{,}08\times100\), <u>\(8\ms\)</u>.",
                 r"5. \(\frac12a\times100^2=400\), \(a=0{,}08\mss\) : c'est la valeur donnée. <u>Pour éviter la collision, \(B\) doit changer d'accélération</u>, dans un sens ou dans l'autre.")),

    qcm("sortie", [
        (r"\(\vec a\) constante et \(\vec v_0\) non parallèle à \(\vec a\). La trajectoire est :", [r"une droite", r"une parabole", r"un cercle"], 1, r"Uniforme sur un axe, uniformément varié sur l'autre."),
        (r"Deux trajectoires se coupent en \(P\). Il y a rencontre si :", [r"les vitesses sont égales en \(P\)", r"c'est toujours le cas", r"les deux mobiles sont en \(P\) à la même date"], 2, r"Même position, même date."),
        (r"Pour le mouvement sinusoïdal, la relation \(v^2-v_0^2=2ax\) est :", [r"fausse, car \(a\) change", r"vraie", r"vraie seulement en \(O\)"], 0, r"\(a=-\omega^2x\) dépend de la position."),
        (r"Une solution donne \(t=60\ \mathrm s\), mais la phase s'arrête à \(40\ \mathrm s\). Je :", [r"garde \(60\ \mathrm s\)", r"refais le calcul avec l'équation de la phase suivante", r"réponds \(40\ \mathrm s\)"], 1, r"Une équation n'est valable que pendant sa phase."),
        (r"Au sommet d'une parabole d'accélération verticale :", [r"\(a_\tau=0\)", r"\(a_n=0\)", r"\(v=0\)"], 0, r"\(\vec v\) est horizontale, perpendiculaire à \(\vec a\)."),
    ]),
    a_retenir([
        r"Je reconnais le mouvement avant d'écrire une équation.", r"Chaque équation est valable <strong>pendant sa phase</strong> : je vérifie la date trouvée.", r"Rencontre : même position à la même date.", r"Le mouvement sinusoïdal est l'ombre d'un mouvement circulaire uniforme.",
        r"Unités d'abord, calcul ensuite.",
    ]),
)


def _consigne(quand):
    return p("<strong>%s</strong> Fais-la comme un vrai devoir : une feuille, une calculatrice, un chronomètre, sans le cours. <strong>Durée : 2 heures. Note sur 20.</strong>" % quand,
             r"Donne l'expression littérale avant chaque calcul, et précise tes origines. Ouvre les corrections seulement à la fin.")


CORPS["evaluation-1"] = (
    _consigne("Évaluation d'entraînement, à faire juste après les problèmes.")
    + exercice(1, "5 points", p(r"<strong>Entre deux feux.</strong> Une voiture démarre à un feu vert avec \(a_1=2{,}5\mss\) pendant \(8\ \mathrm s\). Elle roule ensuite \(15\ \mathrm s\) à vitesse constante, puis freine et s'arrête en \(40\ \mathrm m\) au feu suivant.", r"1. Calcule la vitesse atteinte et la distance de démarrage. "
               r"(1 pt)", r"2. Calcule l'accélération et la durée du freinage. (1 pt)", r"3. Calcule la distance entre les deux feux. (1 pt)", r"4. Écris l'équation horaire de la deuxième phase, avec l'origine des dates au démarrage. (1 pt)", r"5. Trace l'allure de \(v(t)\) et calcule la vitesse moyenne. (1 pt)"),
               p(r"Trois phases. Freinage : la relation sans le temps."),
               p(r"1. <u>\(20\ms\)</u> ; \(\frac12\times2{,}5\times64\), <u>\(80\ \mathrm m\)</u>. (1 pt)", r"2. \(0-400=2a\times40\), <u>\(a=-5\mss\)</u> ; \(t=\dfrac{20}5\), <u>\(4\ \mathrm s\)</u>. (1 pt)", r"3. \(80+300+40\), <u>\(420\ \mathrm m\)</u>. (1 pt)",
                 r"4. \(x=20(t-8)+80\), <u>\(x=20t-80\)</u>, pour \(8\leq t\leq23\ \mathrm s\). (1 pt)", r"5. Trapèze de hauteur \(20\), avec les dates \(8\), \(23\) et \(27\ \mathrm s\). \(\dfrac{420}{27}\), <u>\(15{,}6\ms\)</u>. (1 pt)"))
    + exercice(2, "5 points", p(r"<strong>Dans le plan.</strong> Un mobile a pour équations horaires \(x=3t\) et \(y=-5t^2+4t+1\) (SI, \(t\geq0\)).", r"1. Donne les vecteurs vitesse et accélération. (1 pt)", r"2. Établis l'équation de la trajectoire. (1 pt)", r"3. Donne la position et la vitesse au point le plus haut. (1 pt)",
               r"4. À quelle date coupe-t-il l'axe \((Ox)\) ? Avec quelle vitesse ? (1 pt)", r"5. Calcule \(a_\tau\), \(a_n\) et le rayon de courbure à \(t=0\). (1 pt)"),
               p(r"Question 5 : \(a_\tau=\dfrac{\vec v\cdot\vec a}v\), puis \(a_n=\sqrt{a^2-a_\tau^2}\)."),
               p(r"1. <u>\(\vec v\,(3\ ;\,-10t+4)\)</u>, <u>\(\vec a\,(0\ ;\,-10)\)</u>. (1 pt)", r"2. <u>\(y=-\dfrac59x^2+\dfrac43x+1\)</u>, parabole. (1 pt)", r"3. \(t=0{,}4\ \mathrm s\) : <u>\((1{,}2\ ;\,1{,}8)\)</u>, <u>\(v=3\ms\)</u>. (1 pt)",
                 r"4. \(-5t^2+4t+1=0\), <u>\(t=1\ \mathrm s\)</u>. \(\vec v\,(3\ ;\,-6)\), <u>\(v\approx6{,}7\ms\)</u>. (1 pt)", r"5. \(v=5\ms\), \(a_\tau=\dfrac{-40}5\), <u>\(-8\mss\)</u> ; <u>\(a_n=6\mss\)</u> ; <u>\(\rho\approx4{,}2\ \mathrm m\)</u>. (1 pt)"))
    + exercice(3, "5 points", p(r"<strong>Une oscillation.</strong> Un mobile a un mouvement rectiligne sinusoïdal d'amplitude \(6\ \mathrm{cm}\) et de période \(0{,}5\ \mathrm s\). À \(t=0\), il passe en \(x_0=-3\ \mathrm{cm}\) dans le sens positif.", r"1. Établis l'équation horaire \(x(t)\). (1,5 pt)", r"2. Calcule la vitesse "
               r"maximale. (0,75 pt)", r"3. Montre que \(\ddot x+\omega^2x=0\). (0,75 pt)", r"4. À quelle date passe-t-il pour la première fois en \(O\) ? (1 pt)", r"5. Calcule la valeur de sa vitesse en \(x=3\ \mathrm{cm}\). (1 pt)"),
               p(r"\(\cos\varphi=-\dfrac12\), et \(v_0\gt0\) donne le signe de \(\sin\varphi\)."),
               p(r"1. \(\omega=4\pi\ \mathrm{rad\cdot s^{-1}}\). \(\cos\varphi=-\dfrac12\) ; \(v_0\gt0\), donc \(\sin\varphi\lt0\) : \(\varphi=-\dfrac{2\pi}3\). <u>\(x=6\cos\left(4\pi t-\dfrac{2\pi}3\right)\)</u>, en \(\mathrm{cm}\). (1,5 pt)", r"2. \(0{,}06\times4\pi\), <u>\(0{,}75\ms\)</u>. (0,75 pt)",
                 r"3. \(\dot x=-X_m\omega\sin(\omega t+\varphi)\), \(\ddot x=-X_m\omega^2\cos(\omega t+\varphi)=-\omega^2x\). (0,75 pt)", r"4. Sens positif : \(4\pi t-\dfrac{2\pi}3=-\dfrac\pi2\), <u>\(t=\dfrac1{24}\approx0{,}042\ \mathrm s\)</u>. (1 pt)", r"5. \(4\pi\sqrt{36-9}\approx65\ \mathrm{cm\cdot s^{-1}}\), "
                 r"<u>\(0{,}65\ms\)</u>. (1 pt)"))
    + exercice(4, "5 points", p(r"<strong>L'éolienne.</strong> Les pales d'une éolienne mesurent \(40\ \mathrm m\). Partie du repos, elle atteint \(15\) tours par minute en \(20\ \mathrm s\), avec une accélération angulaire constante, puis tourne régulièrement.", r"1. Calcule la vitesse angulaire atteinte et l'accélération "
               r"angulaire. (1,25 pt)", r"2. Combien de tours fait-elle pendant le démarrage ? (0,75 pt)", r"3. En régime régulier, calcule la période, puis la vitesse du bout d'une pale en \(\mathrm{km/h}\). (1,25 pt)", r"4. Calcule l'accélération du bout de la pale. Quelle est sa direction ? (0,75 pt)", r"5. On la freine : elle "
               r"s'arrête en \(3\) tours. Calcule la durée du freinage. (1 pt)"), p(r"\(15\) tours/min \(=0{,}5\pi\ \mathrm{rad\cdot s^{-1}}\)."),
               p(r"1. <u>\(\omega\approx1{,}57\ \mathrm{rad\cdot s^{-1}}\)</u> ; \(\ddot\theta=\dfrac{1{,}57}{20}\), <u>\(0{,}079\ \mathrm{rad\cdot s^{-2}}\)</u>. (1,25 pt)", r"2. \(\theta=\frac12\times0{,}0785\times400=5\pi\), <u>\(2{,}5\) tours</u>. (0,75 pt)",
                 r"3. <u>\(T=4\ \mathrm s\)</u>. \(v=40\times1{,}57\approx62{,}8\ms\), <u>\(226\ \mathrm{km/h}\)</u>. (1,25 pt)", r"4. \(R\omega^2\), <u>\(99\mss\), vers l'axe</u>. (0,75 pt)", r"5. \(0-\omega^2=2\ddot\theta\times6\pi\), \(\ddot\theta\approx-0{,}065\ \mathrm{rad\cdot s^{-2}}\). \(t=\dfrac{\omega}{|\ddot\theta|}\), "
                 r"<u>\(24\ \mathrm s\)</u>. (1 pt)"))
    + r"<h4>Et maintenant ?</h4>" + p(r"Compte tes points, puis note la cause de chaque erreur : méthode, calcul, temps ou cours. En dessous de 12, refais les fiches des exercices ratés avant de passer à l'évaluation 2."))

CORPS["evaluation-2"] = (
    _consigne("Évaluation de contrôle, à faire quelques jours après la première, sans revoir le cours : elle dit si le chapitre est acquis.")
    + exercice(1, "5 points", p(r"<strong>La poursuite.</strong> Un voleur s'enfuit à \(5\ms\) constants. Il a \(12\ \mathrm m\) d'avance quand un policier part à vélo derrière lui, sans vitesse, avec \(a=1\mss\). \(t=0\) au départ du policier, origine à sa position.", r"1. Écris les deux équations horaires. (1 pt)",
               r"2. À quelle date et où le policier rattraperait-il le voleur, s'il pouvait accélérer tout le temps ? (1,25 pt)", r"3. En réalité, il ne peut pas dépasser \(8\ms\). À quelle date atteint-il cette vitesse ? Où est alors chacun ? (1,25 pt)", r"4. À quelle date et où le rattrape-t-il ? (1,5 pt)"),
               p(r"Question 4 : deux vitesses constantes, l'écart diminue régulièrement."),
               p(r"1. <u>Voleur : \(x_1=5t+12\). Policier : \(x_2=0{,}5t^2\)</u>. (1 pt)", r"2. \(t^2-10t-24=0\), \(\Delta=196\), <u>\(t=12\ \mathrm s\)</u> (l'autre solution, \(-2\), est avant le départ), à <u>\(72\ \mathrm m\)</u>. (1,25 pt)",
                 r"3. <u>\(t=8\ \mathrm s\)</u>. Policier : <u>\(32\ \mathrm m\)</u>. Voleur : <u>\(52\ \mathrm m\)</u>. (1,25 pt)", r"4. Il reste \(20\ \mathrm m\), repris à \(3\ms\) : \(6{,}7\ \mathrm s\). <u>\(t\approx14{,}7\ \mathrm s\)</u>, à \(5\times14{,}67+12\), <u>\(85\ \mathrm m\)</u>. (1,5 pt)"))
    + exercice(2, "5 points", p(r"<strong>Un enregistrement.</strong> On enregistre un mobile en ligne droite toutes les \(50\ \mathrm{ms}\), à partir de \(M_0\) (\(t=0\), \(x=0\)). \(M_0M_1=1{,}6\ \mathrm{cm}\), \(M_1M_2=2{,}2\ \mathrm{cm}\), \(M_2M_3=2{,}8\ \mathrm{cm}\), \(M_3M_4=3{,}4\ \mathrm{cm}\).",
               r"1. Quelle est la nature du mouvement ? Justifie. (1 pt)", r"2. Calcule l'accélération. (1 pt)", r"3. Calcule les vitesses en \(M_1\) et en \(M_2\). Retrouve l'accélération avec ces deux valeurs. (1,5 pt)", r"4. Déduis-en la vitesse en \(M_0\), puis l'équation horaire. Vérifie-la pour \(M_1\). (1,5 pt)"),
               p(r"\(v_1=\dfrac{M_0M_2}{2\tau}\)."),
               p(r"1. Les distances augmentent toujours de \(0{,}6\ \mathrm{cm}\) : <u>rectiligne uniformément accéléré</u>. (1 pt)", r"2. \(a=\dfrac{6\times10^{-3}}{(0{,}05)^2}\), <u>\(2{,}4\mss\)</u>. (1 pt)",
                 r"3. \(v_1=\dfrac{0{,}038}{0{,}1}\), <u>\(0{,}38\ms\)</u> ; \(v_2=\dfrac{0{,}050}{0{,}1}\), <u>\(0{,}50\ms\)</u>. \(\dfrac{0{,}12}{0{,}05}=2{,}4\mss\). (1,5 pt)", r"4. \(v_0=0{,}38-2{,}4\times0{,}05\), <u>\(0{,}26\ms\)</u>. <u>\(x=1{,}2t^2+0{,}26t\)</u>. À \(0{,}05\ \mathrm s\) : "
                 r"\(0{,}003+0{,}013=0{,}016\ \mathrm m\). (1,5 pt)"))
    + exercice(3, "5 points", p(r"<strong>De l'accélération à la trajectoire.</strong> Un mobile a une accélération constante \(\vec a\,(2\ ;\,0)\). À \(t=0\), il est en \(O\) avec la vitesse \(\vec v_0\,(-4\ ;\,3)\) (SI).", r"1. Établis les équations horaires. (1 pt)", r"2. Établis l'équation de la trajectoire, sous la forme "
               r"\(x=f(y)\). (0,75 pt)", r"3. À quelle date la vitesse est-elle minimale ? Calcule-la. (1 pt)", r"4. En quel point recoupe-t-il l'axe \((Oy)\) ? Avec quelle vitesse ? (1 pt)", r"5. En ce point, calcule \(a_\tau\), \(a_n\) et le rayon de courbure. (1,25 pt)"),
               p(r"Question 3 : \(\vec v\cdot\vec a=0\)."),
               p(r"1. \(\vec v\,(2t-4\ ;\,3)\). <u>\(x=t^2-4t\) ; \(y=3t\)</u>. (1 pt)", r"2. <u>\(x=\dfrac{y^2}9-\dfrac{4y}3\)</u>. (0,75 pt)", r"3. \(2(2t-4)=0\), <u>\(t=2\ \mathrm s\)</u>, <u>\(v=3\ms\)</u>. (1 pt)", r"4. \(x=0\) à \(t=4\ \mathrm s\) : <u>\((0\ ;\,12)\)</u>. \(\vec v\,(4\ ;\,3)\), <u>\(v=5\ms\)</u>. (1 pt)",
                 r"5. \(a_\tau=\dfrac{8}5\), <u>\(1{,}6\mss\)</u> ; \(a_n=\sqrt{4-2{,}56}\), <u>\(1{,}2\mss\)</u> ; \(\rho=\dfrac{25}{1{,}2}\), <u>\(20{,}8\ \mathrm m\)</u>. (1,25 pt)"))
    + exercice(4, "5 points", p(r"<strong>Position et vitesse au départ.</strong> Un solide oscille sur un axe \((Ox)\). Son accélération vérifie \(\ddot x=-400\,x\) (SI). À \(t=0\), \(x_0=4\ \mathrm{cm}\) et \(v_0=+0{,}60\ms\).", r"1. Quelle est la nature du mouvement ? Calcule la pulsation et la période. (1,25 pt)", r"2. Calcule "
               r"l'amplitude. (1 pt)", r"3. Détermine la phase à l'origine et écris l'équation horaire. (1,25 pt)", r"4. Calcule la vitesse et l'accélération maximales. (0,75 pt)", r"5. À quelle date atteint-il pour la première fois l'extrémité \(x=X_m\) ? (0,75 pt)"),
               p(r"\(X_m^2=x_0^2+\dfrac{v_0^2}{\omega^2}\). \(v_0=60\ \mathrm{cm\cdot s^{-1}}\)."),
               p(r"1. \(\ddot x+400x=0\) : <u>rectiligne sinusoïdal</u>, <u>\(\omega=20\ \mathrm{rad\cdot s^{-1}}\)</u>, <u>\(T\approx0{,}31\ \mathrm s\)</u>. (1,25 pt)", r"2. \(\dfrac{v_0}\omega=3\ \mathrm{cm}\) ; \(X_m=\sqrt{16+9}\), <u>\(5\ \mathrm{cm}\)</u>. (1 pt)",
                 r"3. \(\cos\varphi=0{,}8\), et \(v_0\gt0\) donne \(\sin\varphi\lt0\) : <u>\(\varphi\approx-0{,}64\ \mathrm{rad}\)</u>. <u>\(x=5\cos(20t-0{,}64)\)</u>, en \(\mathrm{cm}\). (1,25 pt)", r"4. \(0{,}05\times20\), <u>\(1{,}0\ms\)</u> ; \(0{,}05\times400\), <u>\(20\mss\)</u>. (0,75 pt)",
                 r"5. \(20t-0{,}64=0\), <u>\(t\approx0{,}032\ \mathrm s\)</u>. (0,75 pt)"))
    + r"<h4>Et maintenant ?</h4>" + p(r"14 ou plus : la cinématique est acquise, passe à la dynamique. Entre 10 et 14 : refais seulement les fiches des exercices ratés. En dessous de 10 : reprends l'étape concernée, puis refais cette évaluation dans une semaine."))
