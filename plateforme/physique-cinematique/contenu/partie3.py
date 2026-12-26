"""Partie 3 · Base de Frenet et mouvements circulaires, puis mouvement rectiligne sinusoïdal (toujours avec x(t)).

Calculs contrôlés par outils/verif_cinematique.py. Sources d'inspiration : cours et TD de Wahab Diop, fascicule du lycée de Thiaroye, étapes de
physique-p1-cinematique ; énoncés réécrits.
"""
from moteur.blocs import a_retenir, etape, examen, exercice, qcm, retenir, video

from _fiches import fiche, guide, objectif, p, tableau, volet
from _figures import figure

CORPS = {}

CORPS["circulaires"] = etape(
    qcm("entree", [
        (r"Un tour complet, en radians :", [r"\(\pi\)", r"\(360\)", r"\(2\pi\)"], 2, r"\(360^\circ=2\pi\ \mathrm{rad}\)."),
        (r"La longueur d'un arc d'angle \(\theta\) (en radians) sur un cercle de rayon \(R\) est :", [r"\(R\theta\)", r"\(\dfrac\theta R\)", r"\(2\pi R\)"], 0, r"Pour un tour, on retrouve \(2\pi R\)."),
        (r"Une moto prend un virage à vitesse constante. Son accélération est :", [r"nulle", r"vers le centre", r"vers l'avant"], 1, r"La direction de la vitesse change."),
    ]),
    objectif(r"On étudie les mouvements sur un cercle : une roue, un manège, un ventilateur. Et on apprend à décrire l'accélération sur n'importe quelle courbe.",
             r"En dynamique, les pendules, les pistes circulaires et les virages utilisent tous \(a_n=\dfrac{v^2}{R}\).",
             r"Avec un repère qui suit le mobile, la <strong>base de Frenet</strong>, et avec une idée simple : sur un cercle, on remplace la distance par un <strong>angle</strong>.")
    + video("cin-circulaires.mp4", "Le manège : on compte en angles", "3 min 44")
    + r"""<h4>L'accélération en deux morceaux</h4>
<p>En chaque point, on prend deux directions : \(\vec\tau\), le long de la vitesse, et \(\vec n\), perpendiculaire, vers l'intérieur de la courbe.</p>"""
    + figure("circ-frenet2", alt="Sur une courbe, l'accélération se décompose le long de la tangente et le long de la normale, vers l'intérieur.")
    + retenir(corps=r"\[a_\tau=\frac{dv}{dt}\qquad a_n=\frac{v^2}{\rho}\qquad a^2=a_\tau^2+a_n^2\]<p>\(\rho\) est le <strong>rayon de courbure</strong> : le rayon du cercle qui épouse le mieux la courbe à cet endroit. Sur un cercle, \(\rho=R\).</p>", label="La base de Frenet")
    + r"""<h4>Sur un cercle, on compte en angles</h4>
<p>Deux points d'une même roue n'ont pas la même vitesse : celui du bord va plus vite. Mais ils tournent <strong>du même angle</strong> dans le même temps. L'angle décrit donc
toute la roue d'un coup.</p>"""
    + figure("circ-angle", alt="Un point M sur un cercle de rayon R, repéré par l'angle thêta ; l'arc parcouru vaut R thêta.")
    + tableau(["Sur une droite", "Sur un cercle", "Le lien"], [["position \\(x\\)", "angle \\(\\theta\\) (rad)", "\\(s=R\\,\\theta\\)"], ["vitesse \\(v\\)", "vitesse angulaire \\(\\dot\\theta\\) ou \\(\\omega\\) (\\(\\mathrm{rad\\cdot s^{-1}}\\))", "\\(v=R\\,\\omega\\)"],
               ["accélération \\(a\\)", "accélération angulaire \\(\\ddot\\theta\\) (\\(\\mathrm{rad\\cdot s^{-2}}\\))", "\\(a_\\tau=R\\,\\ddot\\theta\\)"], ["—", "—", "\\(a_n=R\\,\\omega^2\\)"]])
    + p(r"Les formules sont donc celles que tu connais déjà : il suffit de remplacer \(x\) par \(\theta\), \(v\) par \(\omega\) et \(a\) par \(\ddot\theta\).")
    + r"""<h4>Que me demande-t-on, et quel outil je prends ?</h4>"""
    + tableau(["La question", "Ce que j'écris"], [["Période, fréquence, nombre de tours", "les angles, en radians"], ["Vitesse ou accélération d'un point", "je multiplie par \\(R\\)"], ["Accélération sur une courbe quelconque", "\\(\\vec v\\) et \\(\\vec a\\) en coordonnées, puis Frenet"]])
    + examen(p(r"Convertis toujours en radians et en secondes avant de calculer : \(n\) tours \(=2\pi n\) radians ; \(N\) tours par minute \(=\dfrac{2\pi N}{60}\ \mathrm{rad\cdot s^{-1}}\)."), label="Au bac"),

    fiche(1, "Frenet sur une courbe quelconque", figure("circ-frenet2", alt="L'accélération et ses deux composantes en un point d'une courbe."), r"\(a_\tau\), \(a_n\) et le rayon de courbure \(\rho\).",
          r"D'abord \(\vec v\) et \(\vec a\) en coordonnées. Puis \(a_\tau\), et \(a_n\) par Pythagore.", r"\[a_\tau=\frac{\vec v\cdot\vec a}{v}\qquad a_n=\sqrt{a^2-a_\tau^2}\qquad\rho=\frac{v^2}{a_n}\]",
          r"Croire que \(a_n\) et \(a_y\) sont la même chose. \(\vec n\) tourne avec la trajectoire, l'axe \((Oy)\) non.",
          p(r"À un instant, \(\vec v\,(3\ ;\,4)\) et \(\vec a\,(0\ ;\,-10)\) (SI).", r"\(v=5\ms\) ; \(a=10\mss\).", r"\(a_\tau=\dfrac{3\times0+4\times(-10)}{5}\), <u>\(a_\tau=-8\mss\)</u> : le mobile ralentit.", r"\(a_n=\sqrt{100-64}\), <u>\(a_n=6\mss\)</u>.",
            r"\(\rho=\dfrac{25}{6}\), <u>\(\rho\approx4{,}2\ \mathrm m\)</u>."),
          volet("D'où vient \\(a_\\tau=\\dfrac{\\vec v\\cdot\\vec a}{v}\\) ?", p(r"\(a_\tau\) est la projection de \(\vec a\) sur la direction de \(\vec v\).", r"\(\vec v\cdot\vec a=v\times a_\tau\), puisque \(\vec v=v\,\vec\tau\).")))
    + fiche(2, "Circulaire uniforme", figure("circ-angle", alt="Un point tourne sur un cercle à vitesse angulaire constante."), r"Vitesse, période, accélération.", r"\(\omega\) constante.", r"\[\theta=\omega t+\theta_0\qquad T=\frac{2\pi}\omega\qquad N=\frac1T\qquad a=a_n=R\omega^2=\frac{v^2}R\]",
            r"Dire que l'accélération est nulle parce que le mouvement est « uniforme ». C'est \(a_\tau\) qui est nulle, pas \(a_n\).",
            p(r"Une roue de rayon \(30\ \mathrm{cm}\) fait \(120\) tours par minute.", r"\(\omega=\dfrac{2\pi\times120}{60}=4\pi\), <u>\(\omega\approx12{,}6\ \mathrm{rad\cdot s^{-1}}\)</u>. \(T=\dfrac{2\pi}{4\pi}\), <u>\(T=0{,}5\ \mathrm s\)</u>.",
              r"Un point du bord : \(v=0{,}3\times12{,}57\), <u>\(v\approx3{,}8\ms\)</u> ; \(a=0{,}3\times12{,}57^2\), <u>\(a\approx47\mss\)</u>, vers le centre.", r"Un point à \(15\ \mathrm{cm}\) du centre : même \(\omega\), même \(T\), mais vitesse et accélération deux fois plus petites."))
    + fiche(3, "Circulaire uniformément varié : le démarrage", figure("circ-angle", alt="Un point d'un disque qui démarre."), r"L'accélération angulaire, le nombre de tours, l'accélération d'un point.", r"Les trois relations du MRUV, avec des angles.",
            r"\[\omega=\ddot\theta\,t+\omega_0\qquad\theta=\tfrac12\ddot\theta\,t^2+\omega_0t+\theta_0\qquad\omega^2-\omega_0^2=2\ddot\theta\,(\theta-\theta_0)\]", r"Mettre des tours dans ces formules.",
            p(r"Un ventilateur passe de \(0\) à \(20\ \mathrm{rad\cdot s^{-1}}\) en \(5\ \mathrm s\).", r"\(\ddot\theta=\dfrac{20}{5}\), <u>\(4\ \mathrm{rad\cdot s^{-2}}\)</u>.", r"\(\theta=\frac12\times4\times25=50\ \mathrm{rad}\), soit \(\dfrac{50}{2\pi}\), <u>environ \(8\) tours</u>.",
              r"Un point à \(10\ \mathrm{cm}\) de l'axe, à \(5\ \mathrm s\) : \(a_\tau=0{,}1\times4=0{,}4\mss\) ; \(a_n=0{,}1\times400=40\mss\). <u>\(a\approx40\mss\)</u>, presque vers le centre."))
    + fiche(4, "Le freinage d'une roue", figure("circ-angle", alt="Un point d'une roue qui ralentit."), r"La durée et le nombre de tours avant l'arrêt.", r"Sans le temps : \(\omega^2-\omega_0^2=2\ddot\theta\,\theta\). Avec le temps : \(\omega=\ddot\theta t+\omega_0\).",
            r"\[\ddot\theta=-\frac{\omega_0^2}{2\theta}\qquad t=\frac{\omega_0}{|\ddot\theta|}\]", r"Oublier le signe : une roue qui ralentit a \(\ddot\theta\) et \(\omega\) de signes contraires.",
            p(r"Une roue lancée à \(30\ \mathrm{rad\cdot s^{-1}}\) s'arrête après avoir tourné de \(45\ \mathrm{rad}\).", r"\(0-900=2\ddot\theta\times45\), <u>\(\ddot\theta=-10\ \mathrm{rad\cdot s^{-2}}\)</u>.", r"\(0=-10t+30\), <u>\(t=3\ \mathrm s\)</u>. \(\dfrac{45}{2\pi}\), <u>environ \(7{,}2\) tours</u>.")),

    p(r"Un manège : il démarre, tourne régulièrement, puis s'arrête.")
    + guide(p(r"Un enfant est assis sur un manège, à \(R=4\ \mathrm m\) de l'axe. Parti du repos, le manège atteint \(\omega=0{,}5\ \mathrm{rad\cdot s^{-1}}\) en \(10\ \mathrm s\), avec une accélération angulaire constante. Il tourne ensuite à cette vitesse pendant \(2\) minutes, puis s'arrête en "
              r"faisant exactement \(2\) tours."),
            [(r"Calcule l'accélération angulaire du démarrage et l'angle balayé.", p(r"\(\ddot\theta=\dfrac{\Delta\omega}{\Delta t}\)."), p(r"<u>\(\ddot\theta=0{,}05\ \mathrm{rad\cdot s^{-2}}\)</u>. \(\theta=\frac12\times0{,}05\times100\), <u>\(2{,}5\ \mathrm{rad}\)</u>.")),
             (r"À la fin du démarrage, calcule la vitesse de l'enfant et ses accélérations tangentielle et normale.", p(r"On multiplie par \(R\). Et \(a_n=R\omega^2\)."), p(r"<u>\(v=2\ms\)</u> ; <u>\(a_\tau=0{,}2\mss\)</u> ; \(a_n=4\times0{,}25\), <u>\(a_n=1\mss\)</u>.")),
             (r"Pendant la phase régulière, calcule la période et le nombre de tours.", p(r"\(\theta=\omega t\), avec \(t=120\ \mathrm s\)."), p(r"\(T=\dfrac{2\pi}{0{,}5}\), <u>\(12{,}6\ \mathrm s\)</u>. \(\theta=60\ \mathrm{rad}\), <u>environ \(9{,}5\) tours</u>.")),
             (r"Que devient l'accélération de l'enfant pendant cette phase ?", p(r"\(\omega\) est constante."), p(r"\(a_\tau=0\) ; il reste <u>\(a=a_n=1\mss\)</u>, vers l'axe.")),
             (r"Calcule l'accélération angulaire du freinage et sa durée.", p(r"\(2\) tours \(=4\pi\ \mathrm{rad}\)."), p(r"\(0-0{,}25=2\ddot\theta\times4\pi\), <u>\(\ddot\theta\approx-0{,}010\ \mathrm{rad\cdot s^{-2}}\)</u>. \(t=\dfrac{0{,}5}{0{,}00995}\), <u>environ \(50\ \mathrm s\)</u>.")),
             (r"Un autre enfant est assis à \(2\ \mathrm m\) de l'axe. Compare sa période, sa vitesse et son accélération à celles du premier.", p(r"Qu'est-ce qui est commun à tout le manège ?"),
              p(r"<u>Même période</u>, même \(\omega\). <u>Vitesse et accélération deux fois plus petites</u>."))]),

    exercice(1, "★", p(r"<strong>À l'équateur.</strong> La Terre fait un tour sur elle-même en \(24\ \mathrm h\). Son rayon est \(6400\ \mathrm{km}\).", r"a) Calcule sa vitesse angulaire.", r"b) Calcule la vitesse d'un point de l'équateur, en \(\ms\) puis en \(\mathrm{km/h}\).", r"c) Calcule son "
             r"accélération. Compare-la à \(g=10\mss\)."), p(r"\(24\ \mathrm h=86\,400\ \mathrm s\)."),
             p(r"a) \(\omega=\dfrac{2\pi}{86\,400}\), <u>\(7{,}3\times10^{-5}\ \mathrm{rad\cdot s^{-1}}\)</u>.", r"b) \(v=R\omega\), <u>\(465\ms\), soit environ \(1700\ \mathrm{km/h}\)</u>.", r"c) \(a=R\omega^2\), <u>\(0{,}034\mss\)</u> : trois cents fois plus petite que \(g\). On ne sent "
               r"rien."))
    + exercice(2, "★★", p(r"<strong>Les aiguilles.</strong> À midi, les deux aiguilles d'une horloge sont l'une sur l'autre.", r"a) Calcule la vitesse angulaire de chaque aiguille.", r"b) Écris l'angle \(\theta(t)\) de chacune, avec \(t=0\) à midi.",
               r"c) À quelle heure sont-elles de nouveau superposées pour la première fois ?"), p(r"C'est une poursuite sur un cercle : la grande aiguille a fait un tour de plus que la petite."),
               p(r"a) Minutes : \(\dfrac{2\pi}{3600}\), <u>\(1{,}75\times10^{-3}\ \mathrm{rad\cdot s^{-1}}\)</u>. Heures : \(\dfrac{2\pi}{43\,200}\), <u>\(1{,}45\times10^{-4}\ \mathrm{rad\cdot s^{-1}}\)</u>.", r"b) \(\theta_1=\omega_1t\) ; \(\theta_2=\omega_2t\).",
                 r"c) \(\omega_1t=\omega_2t+2\pi\), donc \(\dfrac{t}{3600}-\dfrac{t}{43\,200}=1\), \(t=\dfrac{43\,200}{11}\approx3927\ \mathrm s\) : <u>\(13\ \mathrm h\ 5\ \mathrm{min}\ 27\ \mathrm s\)</u>."))
    + exercice(3, "★★", p(r"<strong>Le rayon de courbure d'une parabole.</strong> Un mobile a pour équations horaires \(x=4t\) et \(y=-5t^2+3t\) (SI).", r"a) Calcule \(\vec v\) et \(\vec a\) à \(t=0\).", r"b) Calcule \(a_\tau\), \(a_n\) et \(\rho\) à \(t=0\).", r"c) Même question au point le plus haut.",
               r"d) Où la trajectoire est-elle la plus courbée ?"), p(r"Au point le plus haut, \(v_y=0\) : \(\vec v\) est horizontale et \(\vec a\) verticale."),
               p(r"a) \(\vec v\,(4\ ;\,3)\), \(v=5\ms\) ; \(\vec a\,(0\ ;\,-10)\).", r"b) \(a_\tau=\dfrac{-30}{5}\), <u>\(-6\mss\)</u> ; \(a_n=\sqrt{100-36}\), <u>\(8\mss\)</u> ; \(\rho=\dfrac{25}{8}\), <u>\(3{,}1\ \mathrm m\)</u>.",
                 r"c) \(t=0{,}3\ \mathrm s\), \(v=4\ms\). \(\vec v\perp\vec a\) : <u>\(a_\tau=0\), \(a_n=10\mss\)</u>, \(\rho=\dfrac{16}{10}\), <u>\(1{,}6\ \mathrm m\)</u>.", r"d) Là où \(\rho\) est le plus petit : <u>au sommet</u>."))
    + exercice(4, "★★★ type bac", p(r"<strong>La centrifugeuse.</strong> Un tube est fixé sur un disque, à \(R=15\ \mathrm{cm}\) de l'axe. Le disque part du repos et atteint \(300\) tours par minute en \(4\ \mathrm s\). Il garde cette vitesse \(10\ \mathrm s\), puis on coupe le moteur : il s'arrête après \(20\) tours. "
               r"Les accélérations angulaires sont constantes dans chaque phase.", r"1. Calcule la vitesse angulaire maximale.", r"2. Calcule l'accélération angulaire et le nombre de tours de la première phase.", r"3. Calcule la vitesse et l'accélération du tube pendant la deuxième phase.",
               r"4. Calcule l'accélération angulaire et la durée du freinage.", r"5. Combien de tours le disque a-t-il faits en tout ?", r"6. Au début du freinage, calcule \(a_\tau\) et \(a_n\) du tube. L'accélération est-elle encore dirigée vers l'axe ?"),
               p(r"Travaille en gardant \(\pi\) : \(300\) tours/min \(=10\pi\ \mathrm{rad\cdot s^{-1}}\)."),
               p(r"1. \(\omega=\dfrac{2\pi\times300}{60}=10\pi\), <u>\(31{,}4\ \mathrm{rad\cdot s^{-1}}\)</u>.", r"2. \(\ddot\theta=\dfrac{10\pi}{4}\), <u>\(7{,}85\ \mathrm{rad\cdot s^{-2}}\)</u>. \(\theta_1=\frac12\times2{,}5\pi\times16=20\pi\), <u>\(10\) tours</u>.",
                 r"3. \(v=0{,}15\times31{,}4\), <u>\(4{,}7\ms\)</u>. \(a=R\omega^2\), <u>\(148\mss\)</u>, vers l'axe : quinze fois \(g\).", r"4. \(0-(10\pi)^2=2\ddot\theta\times40\pi\), \(\ddot\theta=-1{,}25\pi\), <u>\(-3{,}9\ \mathrm{rad\cdot s^{-2}}\)</u>. \(t=\dfrac{10\pi}{1{,}25\pi}\), "
                 r"<u>\(8\ \mathrm s\)</u>.", r"5. Deuxième phase : \(10\pi\times10=100\pi\), \(50\) tours. Total : <u>\(80\) tours</u>.", r"6. \(a_\tau=0{,}15\times(-3{,}93)\), <u>\(-0{,}59\mss\)</u> ; <u>\(a_n=148\mss\)</u>. Presque : l'écart est de \(0{,}2^\circ\)."),
               p(r"« Nombre de tours » : divise l'angle en radians par \(2\pi\), à la fin seulement.")),

    qcm("sortie", [
        (r"\(60\) tours par minute, en \(\mathrm{rad\cdot s^{-1}}\) :", [r"\(1\)", r"\(2\pi\)", r"\(60\)"], 1, r"Un tour par seconde."),
        (r"Deux points d'un même disque qui tourne ont toujours :", [r"la même vitesse \(v\)", r"la même accélération", r"la même vitesse angulaire"], 2, r"Ils tournent du même angle."),
        (r"Dans un mouvement circulaire uniforme :", [r"\(a_\tau=0\) et \(a_n\neq0\)", r"\(a_\tau\neq0\) et \(a_n=0\)", r"\(a=0\)"], 0, r"La valeur de \(v\) est constante, pas sa direction."),
        (r"Une roue fait \(5\) tours. L'angle à mettre dans les formules est :", [r"\(5\)", r"\(10\pi\)", r"\(5\pi\)"], 1, r"\(2\pi\times5\)."),
        (r"À vitesse égale, l'accélération normale est plus grande si le virage est :", [r"plus large", r"plus serré"], 1, r"\(a_n=\dfrac{v^2}{\rho}\) : \(\rho\) plus petit."),
    ]),
    a_retenir([
        r"\(a_\tau=\dfrac{dv}{dt}\) : la valeur change. \(a_n=\dfrac{v^2}{\rho}\) : la direction change.", r"Sur un cercle : \(v=R\omega\), \(a_\tau=R\ddot\theta\), \(a_n=R\omega^2\).", r"Uniforme : \(T=\dfrac{2\pi}\omega\), et l'accélération est vers le centre.",
        r"Uniformément varié : les formules du MRUV, avec \(\theta\), \(\omega\), \(\ddot\theta\).", r"Toujours en radians et en secondes.",
    ]),
)

# ---------------------------------------------------------------- Mouvement rectiligne sinusoïdal
CORPS["sinusoidal"] = etape(
    qcm("entree", [
        (r"\(\cos\varphi=\dfrac12\). Les solutions entre \(-\pi\) et \(\pi\) sont :", [r"\(\dfrac\pi3\) seulement", r"\(\pm\dfrac\pi6\)", r"\(\pm\dfrac\pi3\)"], 2, r"Deux angles opposés ont le même cosinus."),
        (r"La dérivée de \(\cos(\omega t+\varphi)\) est :", [r"\(-\omega\sin(\omega t+\varphi)\)", r"\(\sin(\omega t+\varphi)\)", r"\(\omega\cos(\omega t+\varphi)\)"], 0, r"On multiplie par \(\omega\), et le signe change."),
        (r"\(\cos\) prend ses valeurs entre :", [r"\(0\) et \(1\)", r"\(-1\) et \(1\)", r"\(0\) et \(2\pi\)"], 1, r"Donc \(X_m\cos(\ldots)\) va de \(-X_m\) à \(X_m\)."),
    ]),
    objectif(r"On étudie un objet qui fait des allers-retours réguliers sur un segment : un poids au bout d'un ressort, l'aiguille d'une machine à coudre.",
             r"Ce mouvement revient toute l'année : ressort, pendule, circuit électrique, ondes. L'équation est toujours la même.",
             r"Avec une seule équation, \(x(t)=X_m\cos(\omega t+\varphi)\), et trois nombres à trouver : \(X_m\), \(\omega\) et \(\varphi\).")
    + video("cin-sinusoidal.mp4", "Le cercle et son ombre : le mouvement sinusoïdal", "4 min 44")
    + figure("sin-axe", alt="Un mobile oscille entre moins X m et X m ; la vitesse est nulle aux extrémités et maximale au centre O.")
    + r"""<h4>Ce que veulent dire les trois nombres</h4>
<ul>
<li>\(X_m\), l'<strong>amplitude</strong> : jusqu'où il va de chaque côté. Elle est positive. Le segment mesure \(2X_m\).</li>
<li>\(\omega\), la <strong>pulsation</strong> : à quel rythme il oscille. \(\omega=\dfrac{2\pi}T\), où \(T\) est la durée d'un aller-retour.</li>
<li>\(\varphi\), la <strong>phase à l'origine</strong> : où il est, et dans quel sens il va, à \(t=0\).</li>
</ul>
"""
    + retenir(corps=r"\[x=X_m\cos(\omega t+\varphi)\]\[v=-X_m\,\omega\,\sin(\omega t+\varphi)\]\[a=-X_m\,\omega^2\cos(\omega t+\varphi)=-\omega^2x\]", label="Position, vitesse, accélération")
    + p(r"<strong>Lis la dernière égalité avec des mots</strong> : l'accélération est proportionnelle à la position, et de signe contraire. Elle ramène toujours le mobile vers \(O\). On l'écrit aussi \(\ddot x+\omega^2x=0\) : c'est la signature du mouvement "
        r"sinusoïdal.")
    + r"""<h4>Comment trouver \(\varphi\) sans se tromper</h4>
<p>\(\cos\varphi=\dfrac{x_0}{X_m}\) donne <strong>deux</strong> angles, opposés. C'est le sens du départ qui choisit :</p>"""
    + figure("sin-cercle", alt="Le cercle trigonométrique : pour un même x zéro, l'angle pi sur 3 correspond à un départ vers la gauche, l'angle moins pi sur 3 à un départ vers la droite.",
             legende=r"\(\varphi\gt0\) : \(x\) diminue, \(v_0\lt0\). \(\varphi\lt0\) : \(x\) augmente, \(v_0\gt0\).")
    + r"""<h4>Que me demande-t-on, et quel outil je prends ?</h4>"""
    + tableau(["La question", "Ce que j'écris"], [["L'équation horaire", "\\(X_m\\), puis \\(\\omega\\), puis \\(\\varphi\\) avec \\(x_0\\) et le signe de \\(v_0\\)"], ["Une date de passage", "\\(\\cos(\\omega t+\\varphi)=\\dfrac{x}{X_m}\\), et le signe du sinus pour le sens"],
               ["La vitesse à une position, sans la date", "\\(v^2=\\omega^2(X_m^2-x^2)\\)"], ["La nature du mouvement", "\\(\\ddot x+\\omega^2x=0\\)"]])
    + examen(p(r"Donne \(\varphi\) en radians, avec la justification du signe : « \(v_0\lt0\), donc \(\sin\varphi\gt0\) ». C'est elle qui est notée."), label="Au bac"),

    fiche(1, "Écrire l'équation horaire", figure("sin-cercle", alt="Le choix de la phase selon le sens du départ."), r"\(X_m\), \(\omega\), \(\varphi\).", r"Les données pour \(X_m\) et \(\omega\) ; les conditions initiales pour \(\varphi\).",
          r"\[\omega=\frac{2\pi}T\qquad\cos\varphi=\frac{x_0}{X_m}\qquad\text{signe de }\sin\varphi\text{ : contraire de celui de }v_0\]", r"Prendre \(\varphi\gt0\) d'office, parce que la calculatrice donne la valeur positive.",
          p(r"Segment de \(10\ \mathrm{cm}\), période \(0{,}5\ \mathrm s\). À \(t=0\), il est en \(x_0=2{,}5\ \mathrm{cm}\) et va vers les \(x\) négatifs.", r"\(X_m=5\ \mathrm{cm}\). \(\omega=\dfrac{2\pi}{0{,}5}=4\pi\ \mathrm{rad\cdot s^{-1}}\).",
            r"\(\cos\varphi=\dfrac{2{,}5}{5}=\dfrac12\) : \(\varphi=\pm\dfrac\pi3\).", r"\(v_0=-X_m\omega\sin\varphi\lt0\), donc \(\sin\varphi\gt0\) : \(\varphi=\dfrac\pi3\).", r"<u>\(x=5\cos\left(4\pi t+\dfrac\pi3\right)\)</u>, \(x\) en \(\mathrm{cm}\), \(t\) en \(\mathrm s\)."),
          volet("Quand on donne \\(x_0\\) et \\(v_0\\) en valeurs", p(r"\(x_0=X_m\cos\varphi\) et \(v_0=-X_m\omega\sin\varphi\). On élève au carré et on ajoute : \(X_m^2=x_0^2+\dfrac{v_0^2}{\omega^2}\).", r"Puis \(\cos\varphi=\dfrac{x_0}{X_m}\), avec le signe donné par \(v_0\).")))
    + fiche(2, "Vitesse et accélération maximales", figure("sin-axe", alt="Vitesse maximale au centre, nulle aux extrémités."), r"\(v_{\max}\), \(a_{\max}\), et où elles sont atteintes.", r"Le sinus et le cosinus valent au plus 1.",
            r"\[v_{\max}=X_m\,\omega\quad\text{en }O\qquad a_{\max}=X_m\,\omega^2\quad\text{aux extrémités}\]", r"Laisser \(X_m\) en centimètres et donner \(v_{\max}\) en \(\mathrm{m\cdot s^{-1}}\).",
            p(r"Même mouvement : \(X_m=0{,}05\ \mathrm m\), \(\omega=4\pi\).", r"\(v_{\max}=0{,}05\times4\pi\), <u>\(0{,}63\ms\)</u>. \(a_{\max}=0{,}05\times(4\pi)^2\), <u>\(7{,}9\mss\)</u>.", r"Quand l'une est maximale, l'autre est nulle."))
    + fiche(3, "Les dates de passage", figure("sin-cercle", alt="Un même x correspond à deux sens de passage."), r"Quand passe-t-il en \(x\), et dans quel sens ?", r"Le cosinus donne deux familles d'angles ; le sens en choisit une.",
            r"<p>Passage dans le sens négatif : \(\sin(\omega t+\varphi)\gt0\). Dans le sens positif : \(\sin(\omega t+\varphi)\lt0\).</p>", r"Oublier \(+2k\pi\). Sans lui, on trouve parfois une date négative et on croit s'être trompé.",
            p(r"\(x=5\cos\left(4\pi t+\dfrac\pi3\right)\).", r"<strong>Premier passage en \(O\).</strong> \(\cos=0\). Il part vers les \(x\) négatifs, donc il arrive en \(O\) dans ce sens : \(\sin\gt0\), \(4\pi t+\dfrac\pi3=\dfrac\pi2+2k\pi\).",
              r"\(t=\dfrac1{24}+\dfrac k2\). Pour \(k=0\) : <u>\(t\approx0{,}042\ \mathrm s\)</u>.", r"<strong>Premier passage en \(x=-2{,}5\ \mathrm{cm}\), dans le sens positif.</strong> \(\cos=-\dfrac12\) et \(\sin\lt0\) : \(4\pi t+\dfrac\pi3=\dfrac{4\pi}3+2k\pi\), "
              r"\(t=\dfrac14+\dfrac k2\), <u>\(t=0{,}25\ \mathrm s\)</u>."))
    + fiche(4, "La vitesse sans la date", figure("sin-axe", alt="Le mobile en une position x du segment."), r"La valeur de la vitesse quand il est en \(x\).", r"On élimine le temps avec \(\cos^2+\sin^2=1\).", r"\[v^2=\omega^2\,(X_m^2-x^2)\qquad|v|=\omega\sqrt{X_m^2-x^2}\]",
            r"Donner un signe à la vitesse sans connaître le sens. La formule donne seulement la valeur.",
            p(r"\(X_m=5\ \mathrm{cm}\), \(\omega=4\pi\), en \(x=3\ \mathrm{cm}\).", r"\(|v|=4\pi\sqrt{25-9}=16\pi\ \mathrm{cm\cdot s^{-1}}\), <u>\(0{,}50\ms\)</u>."),
            volet("Démonstration", p(r"\(\cos(\omega t+\varphi)=\dfrac x{X_m}\) et \(\sin(\omega t+\varphi)=-\dfrac v{X_m\omega}\).", r"La somme des carrés vaut 1 : \(\dfrac{x^2}{X_m^2}+\dfrac{v^2}{X_m^2\omega^2}=1\). On multiplie par \(X_m^2\omega^2\).")))
    + fiche(5, "Lire une courbe", figure("sin-courbe", alt="La courbe de x en fonction de t : amplitude 2 cm, période 0,8 s, x vaut 1 cm à t = 0 et augmente."), r"L'équation horaire, à partir du graphe.", r"\(X_m\) : la hauteur du sommet. \(T\) : d'un sommet au suivant. \(\varphi\) : la valeur et la pente à "
            r"\(t=0\).", r"<p>La courbe monte à \(t=0\) : \(v_0\gt0\), donc \(\varphi\lt0\). Elle descend : \(\varphi\gt0\).</p>", r"Mesurer \(T\) entre deux passages par zéro qui se suivent : c'est une <strong>demi</strong>-période.",
            p(r"Sommet à \(2\) : <u>\(X_m=2\ \mathrm{cm}\)</u>. D'un sommet au suivant : <u>\(T=0{,}8\ \mathrm s\)</u>, \(\omega=\dfrac{2\pi}{0{,}8}=2{,}5\pi\ \mathrm{rad\cdot s^{-1}}\).", r"À \(t=0\) : \(x_0=1\ \mathrm{cm}\), \(\cos\varphi=\dfrac12\), et la courbe monte : \(\varphi=-\dfrac\pi3\).",
              r"<u>\(x=2\cos\left(2{,}5\pi t-\dfrac\pi3\right)\)</u>, en \(\mathrm{cm}\).")),

    p(r"Du texte à l'équation, puis de l'équation aux dates.")
    + guide(p(r"Un mobile décrit un segment de \(8\ \mathrm{cm}\), d'un mouvement rectiligne sinusoïdal. Il fait \(5\) allers-retours en \(2\ \mathrm s\). À \(t=0\), il passe par le milieu \(O\) du segment, dans le sens positif."),
            [(r"Calcule l'amplitude, la période et la pulsation.", p(r"Le segment mesure \(2X_m\)."), p(r"<u>\(X_m=4\ \mathrm{cm}\)</u> ; \(T=\dfrac25\), <u>\(T=0{,}4\ \mathrm s\)</u> ; <u>\(\omega=5\pi\ \mathrm{rad\cdot s^{-1}}\)</u>.")),
             (r"Détermine \(\varphi\) et écris l'équation horaire.", p(r"\(x_0=0\) et \(v_0\gt0\)."), p(r"\(\cos\varphi=0\), donc \(\varphi=\pm\dfrac\pi2\). \(v_0\gt0\), donc \(\sin\varphi\lt0\) : \(\varphi=-\dfrac\pi2\). <u>\(x=4\cos\left(5\pi t-\dfrac\pi2\right)\)</u>.")),
             (r"Calcule la vitesse et l'accélération maximales.", p(r"\(X_m\) en mètres."), p(r"\(0{,}04\times5\pi\), <u>\(0{,}63\ms\)</u>. \(0{,}04\times(5\pi)^2\), <u>\(9{,}9\mss\)</u>.")),
             (r"À quelle date passe-t-il pour la première fois en \(x=2\ \mathrm{cm}\) ?", p(r"Il part de \(O\) vers les \(x\) positifs : dans quel sens passe-t-il en \(2\ \mathrm{cm}\) ?"),
              p(r"\(\cos=\dfrac12\), sens positif, donc \(\sin\lt0\) : \(5\pi t-\dfrac\pi2=-\dfrac\pi3+2k\pi\). \(k=0\) : \(5\pi t=\dfrac\pi6\), <u>\(t=\dfrac1{30}\approx0{,}033\ \mathrm s\)</u>.")),
             (r"Calcule la valeur de sa vitesse à cet endroit.", p(r"Sans la date : \(|v|=\omega\sqrt{X_m^2-x^2}\)."), p(r"\(5\pi\sqrt{16-4}\approx54\ \mathrm{cm\cdot s^{-1}}\), <u>\(0{,}54\ms\)</u>.")),
             (r"Quelle distance parcourt-il en \(1\ \mathrm s\) ?", p(r"Combien de périodes ? Quelle distance en une période ?"), p(r"\(\dfrac1{0{,}4}=2{,}5\) périodes, et \(4X_m=16\ \mathrm{cm}\) par période : <u>\(40\ \mathrm{cm}\)</u>."))]),

    exercice(1, "★", p(r"<strong>Lire l'équation.</strong> \(x=3\cos(10t)\), \(x\) en \(\mathrm{cm}\), \(t\) en \(\mathrm s\).", r"a) Donne l'amplitude, la pulsation, la période et la longueur du segment.", r"b) Où est le mobile à \(t=0\) ? Quelle est alors sa vitesse ?", r"c) Calcule \(v_{\max}\) et "
             r"\(a_{\max}\)."), p(r"Ici, \(\varphi=0\)."), p(r"a) <u>\(X_m=3\ \mathrm{cm}\), \(\omega=10\ \mathrm{rad\cdot s^{-1}}\), \(T=\dfrac{2\pi}{10}\approx0{,}63\ \mathrm s\)</u>, segment de \(6\ \mathrm{cm}\).", r"b) <u>En \(x=3\ \mathrm{cm}\), à une extrémité : \(v=0\)</u>.",
               r"c) \(0{,}03\times10\), <u>\(0{,}30\ms\)</u> ; \(0{,}03\times100\), <u>\(3{,}0\mss\)</u>."))
    + exercice(2, "★★", p(r"<strong>À partir de \(x_0\) et \(v_0\).</strong> Un solide accroché à un ressort oscille avec \(\omega=10\ \mathrm{rad\cdot s^{-1}}\). À \(t=0\), \(x_0=3\ \mathrm{cm}\) et \(v_0=-0{,}40\ms\).", r"a) Établis que \(X_m^2=x_0^2+\dfrac{v_0^2}{\omega^2}\), puis calcule \(X_m\).",
               r"b) Détermine \(\varphi\).", r"c) Écris l'équation horaire."), p(r"Écris \(x_0\) et \(v_0\) avec \(\cos\varphi\) et \(\sin\varphi\). Travaille en centimètres : \(v_0=-40\ \mathrm{cm\cdot s^{-1}}\)."),
               p(r"a) \(X_m\cos\varphi=x_0\) et \(X_m\sin\varphi=-\dfrac{v_0}\omega\). La somme des carrés donne la relation. \(X_m^2=9+16\), <u>\(X_m=5\ \mathrm{cm}\)</u>.", r"b) \(\cos\varphi=0{,}6\) et \(\sin\varphi=0{,}8\gt0\) : <u>\(\varphi\approx0{,}93\ \mathrm{rad}\)</u>.",
                 r"c) <u>\(x=5\cos(10t+0{,}93)\)</u>, en \(\mathrm{cm}\)."))
    + exercice(3, "★★", p(r"<strong>À partir de la courbe.</strong> Voici l'enregistrement d'un mouvement rectiligne sinusoïdal.")
               + figure("sin-courbe", alt="La courbe de x en fonction de t : amplitude 2 cm, période 0,8 s, x vaut 1 cm à t = 0 et augmente.")
               + p(r"L'équation est \(x=2\cos\left(2{,}5\pi t-\dfrac\pi3\right)\), en \(\mathrm{cm}\) (fiche 5).", r"a) Calcule la date du premier maximum. Vérifie sur la courbe.", r"b) Calcule la date du premier passage en \(O\). Dans quel sens passe-t-il ?",
                   r"c) Calcule la vitesse à \(t=0\)."), p(r"Maximum : \(\cos=1\). c) \(v_0=-X_m\omega\sin\varphi\)."),
               p(r"a) \(2{,}5\pi t-\dfrac\pi3=0\), <u>\(t=\dfrac{2}{15}\approx0{,}13\ \mathrm s\)</u>.", r"b) Après le maximum, \(x\) diminue : sens négatif. \(2{,}5\pi t-\dfrac\pi3=\dfrac\pi2\), <u>\(t=\dfrac13\approx0{,}33\ \mathrm s\)</u>.",
                 r"c) \(v_0=2\times2{,}5\pi\times\sin\dfrac\pi3\), <u>\(13{,}6\ \mathrm{cm\cdot s^{-1}}\)</u>, positive : la courbe monte bien."))
    + exercice(4, "★★★ type bac", p(r"<strong>La machine à coudre.</strong> L'aiguille d'une machine à coudre a un mouvement vertical, rectiligne et sinusoïdal, d'amplitude \(1{,}5\ \mathrm{cm}\). Elle fait \(1200\) piqûres (allers-retours) par minute. L'axe \((Ox)\) est vertical, vers le haut, \(O\) au milieu "
               r"de la course. À \(t=0\), l'aiguille est au plus haut.", r"1. Calcule la fréquence, la période et la pulsation.", r"2. Établis l'équation horaire.", r"3. Établis l'expression de l'accélération et montre que \(\ddot x+\omega^2x=0\).",
               r"4. Calcule la vitesse maximale et l'accélération maximale. Compare cette dernière à \(g=10\mss\).", r"5. Le tissu est à \(x=-0{,}75\ \mathrm{cm}\). À quelle date l'aiguille y entre-t-elle pour la première fois ? Avec quelle vitesse ?", r"6. Pendant quelle fraction de chaque période "
               r"l'aiguille est-elle sous le niveau du tissu ? Pourquoi est-ce important ?"),
               p(r"6. Sous le tissu : \(\cos(\omega t)\leq-\dfrac12\). Quels angles, sur un tour ?"),
               p(r"1. \(N=\dfrac{1200}{60}\), <u>\(20\ \mathrm{Hz}\)</u> ; <u>\(T=0{,}05\ \mathrm s\)</u> ; <u>\(\omega=40\pi\approx126\ \mathrm{rad\cdot s^{-1}}\)</u>.", r"2. \(x_0=X_m\), donc \(\cos\varphi=1\) et \(\varphi=0\) : <u>\(x=1{,}5\cos(40\pi t)\)</u>, en \(\mathrm{cm}\).",
                 r"3. \(\dot x=-X_m\omega\sin(\omega t)\) ; \(\ddot x=-X_m\omega^2\cos(\omega t)=-\omega^2x\), d'où \(\ddot x+\omega^2x=0\).", r"4. \(0{,}015\times40\pi\), <u>\(1{,}9\ms\)</u>. \(0{,}015\times(40\pi)^2\), <u>\(237\mss\)</u>, près de vingt-quatre fois \(g\).",
                 r"5. \(\cos(40\pi t)=-\dfrac12\), sens négatif : \(40\pi t=\dfrac{2\pi}3\), <u>\(t=\dfrac1{60}\approx0{,}017\ \mathrm s\)</u>. \(|v|=\omega\sqrt{X_m^2-x^2}=40\pi\sqrt{2{,}25-0{,}5625}\), <u>\(1{,}6\ms\)</u>, vers le bas.",
                 r"6. De \(\dfrac{2\pi}3\) à \(\dfrac{4\pi}3\), soit \(\dfrac{2\pi}3\) sur \(2\pi\) : <u>un tiers</u>. Le tissu ne peut avancer que pendant les deux autres tiers, sinon l'aiguille le déchire."),
               p(r"À la question 3, écris les deux dérivations. L'équation différentielle sans calcul ne rapporte rien.")),

    qcm("sortie", [
        (r"\(x=4\cos(5t)\) (cm). La vitesse maximale est :", [r"\(4\ \mathrm{cm\cdot s^{-1}}\)", r"\(20\ \mathrm{cm\cdot s^{-1}}\)", r"\(100\ \mathrm{cm\cdot s^{-1}}\)"], 1, r"\(X_m\omega\)."),
        (r"Au passage par le centre \(O\) :", [r"la vitesse est maximale et l'accélération nulle", r"la vitesse est nulle", r"l'accélération est maximale"], 0, r"\(a=-\omega^2x\) et \(x=0\)."),
        (r"\(x_0\gt0\) et le mobile part vers les \(x\) positifs. Alors \(\varphi\) est :", [r"positive", r"nulle", r"négative"], 2, r"\(v_0\gt0\) donne \(\sin\varphi\lt0\)."),
        (r"Entre deux passages successifs par \(O\), il s'écoule :", [r"\(T\)", r"\(\dfrac T2\)", r"\(\dfrac T4\)"], 1, r"Un passage dans chaque sens par période."),
        (r"\(\ddot x+25x=0\). La pulsation vaut :", [r"\(25\ \mathrm{rad\cdot s^{-1}}\)", r"\(625\ \mathrm{rad\cdot s^{-1}}\)", r"\(5\ \mathrm{rad\cdot s^{-1}}\)"], 2, r"\(\omega^2=25\)."),
    ]),
    a_retenir([
        r"\(x=X_m\cos(\omega t+\varphi)\), avec \(\omega=\dfrac{2\pi}T\). Le segment mesure \(2X_m\).", r"\(\varphi\) : le cosinus donne deux valeurs, le signe de \(v_0\) choisit. \(v_0\gt0\) : \(\varphi\lt0\).", r"\(v_{\max}=X_m\omega\) en \(O\) ; \(a_{\max}=X_m\omega^2\) aux extrémités.",
        r"\(\ddot x+\omega^2x=0\) : la signature du mouvement sinusoïdal.", r"Sans la date : \(v^2=\omega^2(X_m^2-x^2)\).",
    ]),
)
