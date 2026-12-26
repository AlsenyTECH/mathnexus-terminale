"""Partie 2 · Mouvements rectilignes, puis deux mobiles et graphiques.

Calculs contrôlés par outils/verif_cinematique.py. Sources d'inspiration : TD de cinématique de Wahab Diop, fascicule du lycée de Thiaroye,
étapes de physique-p1-cinematique ; énoncés réécrits.
"""
from moteur.blocs import a_retenir, etape, examen, exercice, qcm, retenir, video

from _fiches import fiche, guide, objectif, p, tableau, volet
from _figures import figure

CORPS = {}

CORPS["rectilignes"] = etape(
    qcm("entree", [
        (r"\(72\ \mathrm{km/h}\) font :", [r"\(20\ms\)", r"\(25\ms\)", r"\(7{,}2\ms\)"], 0, r"\(72\div3{,}6\)."),
        (r"Dans \(x=3t^2+2t+1\), l'accélération vaut :", [r"\(3\mss\)", r"\(2\mss\)", r"\(6\mss\)"], 2, r"\(\frac12a=3\)."),
        (r"Un mobile s'arrête quand :", [r"\(a=0\)", r"\(v=0\)", r"\(x=0\)"], 1, r"C'est la vitesse qui s'annule."),
    ]),
    objectif(r"On étudie tous les mouvements sur une ligne droite : vitesse constante, accélération constante, freinage, trajet en plusieurs phases.",
             r"Ces équations reviennent dans toute la physique de Terminale, à chaque fois que les forces sont constantes.",
             r"Avec les outils de la première étape. L'important est de <strong>bien poser le départ</strong> : où est l'origine, quand commence-t-on à compter.")
    + video("cin-rectilignes.mp4", "Accélérer, freiner, faire demi-tour", "4 min 20")
    + r"""<h4>Que me demande-t-on, et quel outil je prends ?</h4>"""
    + tableau(["La question", "Ce que j'écris"], [["Une durée, une date", "\\(v=at+v_0\\) ou \\(x=\\frac12at^2+v_0t+x_0\\)"], ["Une distance ou une vitesse, sans durée", "\\(v^2-v_0^2=2a\\,(x-x_0)\\)"], ["« S'arrête », « fait demi-tour »", "\\(v=0\\)"],
               ["« Passe par l'origine »", "\\(x=0\\)"], ["La distance parcourue", "je découpe à chaque demi-tour"]])
    + retenir(corps=p(r"<strong>Uniforme (MRU)</strong> : \(a=0\), \(v\) constante, \(x=vt+x_0\).", r"<strong>Uniformément varié (MRUV)</strong> : \(a\) constante et non nulle, \(v=at+v_0\), \(x=\frac12at^2+v_0t+x_0\)."), label="Les deux mouvements")
    + r"""<h4>Un trajet en plusieurs phases</h4>
<p>À chaque fois que l'accélération change, on commence une <strong>nouvelle phase</strong>, avec de nouvelles équations. La vitesse et la position à la fin d'une phase sont
celles du début de la suivante : elles ne sautent pas.</p>
<p>Deux façons d'écrire la phase 2, qui commence à la date \(t_1\) :</p>
<ul>
<li>on remet le chronomètre à zéro : \(x=\frac12at^2+v_1t+x_1\) ;</li>
<li>on garde le même chronomètre : on remplace \(t\) par \((t-t_1)\).</li>
</ul>
"""
    + examen(p(r"Dis toujours laquelle des deux tu choisis. « On prend une nouvelle origine des dates au début du freinage » : cette phrase évite beaucoup d'erreurs."), label="Au bac"),

    fiche(1, "Vitesse constante", figure("cin-graphe-moto", alt="Un graphe de vitesse, avec une partie horizontale."), r"Une position, une durée, une date de passage.", r"\(x=vt+x_0\).", r"\[x=vt+x_0\qquad v=\frac{x_2-x_1}{t_2-t_1}\]",
          r"Oublier \(x_0\), ou mélanger kilomètres-heure et mètres-seconde.",
          p(r"Un car roule à \(72\ \mathrm{km/h}\). À \(t=0\), il passe devant la borne \(x_0=150\ \mathrm m\).", r"\(v=20\ms\), donc <u>\(x=20t+150\)</u>.", r"Il arrive à la borne \(1150\ \mathrm m\) quand \(20t=1000\), <u>\(t=50\ \mathrm s\)</u>."))
    + fiche(2, "Accélération constante", figure("cin-graphe-trois", alt="Un graphe de vitesse à trois phases."), r"L'accélération, la vitesse ou la position.", r"Les trois relations du MRUV.",
            r"\[a=\frac{v_2-v_1}{t_2-t_1}\qquad v^2-v_0^2=2a\,(x-x_0)\]", r"Oublier le \(\frac12\) en identifiant \(a\) dans une équation horaire.",
            p(r"Une voiture passe de \(10\) à \(20\ms\) en \(5\ \mathrm s\).", r"\(a=\dfrac{20-10}{5}\), <u>\(a=2\mss\)</u>.", r"<strong>Distance, façon 1</strong> : \(x=\frac12\times2\times25+10\times5\), <u>\(75\ \mathrm m\)</u>.",
              r"<strong>Façon 2</strong> : \(20^2-10^2=2\times2\times d\), \(d=\dfrac{300}{4}=75\ \mathrm m\)."))
    + fiche(3, "Freiner : réaction, puis arrêt", figure("cin-graphe-moto", alt="La fin du graphe : la vitesse descend jusqu'à zéro."), r"La distance d'arrêt totale.", r"Deux phases : vitesse constante pendant le temps de réaction, puis freinage.",
            r"\[D=v_0t_r+\frac{v_0^2}{2|a|}\]", r"Oublier la distance parcourue pendant le temps de réaction : la voiture avance encore, à pleine vitesse.",
            p(r"\(v_0=90\ \mathrm{km/h}=25\ms\), temps de réaction \(1\ \mathrm s\), \(a=-6{,}25\mss\).", r"Réaction : \(25\times1=25\ \mathrm m\). Freinage : \(0-25^2=2\times(-6{,}25)\,d\), \(d=50\ \mathrm m\).", r"<u>\(D=75\ \mathrm m\)</u>.",
              r"À \(45\ \mathrm{km/h}\), deux fois moins vite : \(12{,}5+12{,}5=25\ \mathrm m\), soit trois fois moins."))
    + fiche(4, "Le demi-tour", figure("rect-phases", alt="Un mobile part de x = 5, recule jusqu'à x = -4, fait demi-tour, puis repart vers les x positifs."), r"La date du demi-tour, la distance parcourue.", r"\(v=0\), puis je découpe.",
            r"<p>Distance parcourue \(=|x(t_1)-x(0)|+|x(t_2)-x(t_1)|\), où \(t_1\) est la date du demi-tour.</p>", r"Donner \(x(t_2)-x(0)\) comme distance. C'est le déplacement, il peut même être nul.",
            p(r"\(x=t^2-6t+5\) (SI).", r"\(v=2t-6\) et \(a=2\mss\). <strong>Demi-tour</strong> : \(v=0\), <u>\(t=3\ \mathrm s\)</u>, en \(x=9-18+5\), <u>\(x=-4\ \mathrm m\)</u>.", r"<strong>Passages en \(O\)</strong> : \(t^2-6t+5=0\), "
              r"<u>\(t=1\ \mathrm s\) et \(t=5\ \mathrm s\)</u>.", r"<strong>Nature</strong> : avant \(3\ \mathrm s\), \(v\lt0\) et \(a\gt0\), retardé. Après, accéléré.", r"<strong>Distance entre \(0\) et \(5\ \mathrm s\)</strong> : de \(5\) à \(-4\), "
              r"\(9\ \mathrm m\) ; de \(-4\) à \(0\), \(4\ \mathrm m\). <u>\(13\ \mathrm m\)</u>."))
    + fiche(5, "Accélérer, puis freiner aussitôt", figure("rect-triangle", alt="Le graphe de la vitesse est un triangle : elle monte jusqu'à v max à 13,3 s, puis redescend à zéro à 20 s.", legende="La vitesse monte, puis redescend aussitôt. L'aire totale est la longueur du trajet."), r"La vitesse maximale et la durée d'un trajet de longueur connue.", r"La relation sans le temps, une fois par phase, puis la somme des distances.",
            r"\[\frac{v_{\max}^2}{2a_1}+\frac{v_{\max}^2}{2|a_2|}=D\]", r"Supposer que le changement a lieu au milieu du trajet. Ce n'est vrai que si les deux accélérations ont la même valeur.",
            p(r"\(D=200\ \mathrm m\), départ et arrivée sans vitesse, \(a_1=1{,}5\mss\), puis \(a_2=-3\mss\).", r"\(d_1=\dfrac{v^2}{3}\) et \(d_2=\dfrac{v^2}{6}\). Leur somme : \(\dfrac{v^2}{2}=200\), <u>\(v_{\max}=20\ms\)</u>.",
              r"\(t_1=\dfrac{20}{1{,}5}\approx13{,}3\ \mathrm s\), \(t_2=\dfrac{20}{3}\approx6{,}7\ \mathrm s\). <u>Durée : \(20\ \mathrm s\)</u>.")),

    p(r"Un cent mètres. Trois phases : elle accélère, elle garde sa vitesse, elle ralentit après l'arrivée.")
    + guide(p(r"Une sprinteuse part sans vitesse à \(t=0\), de \(x=0\). Elle accélère à \(2{,}5\mss\) pendant \(4\ \mathrm s\), garde ensuite sa vitesse jusqu'à la ligne d'arrivée, à \(100\ \mathrm m\), puis ralentit avec \(a=-2\mss\)."),
            [(r"Calcule sa vitesse et sa position à la fin de la première phase.", p(r"\(v=at\), \(x=\frac12at^2\)."), p(r"<u>\(v_1=10\ms\)</u> ; \(x_1=\frac12\times2{,}5\times16\), <u>\(x_1=20\ \mathrm m\)</u>.")),
             (r"Écris l'équation horaire de la deuxième phase, avec la même origine des dates.", p(r"Elle commence à \(t=4\ \mathrm s\), en \(x=20\ \mathrm m\)."), p(r"\(x=10(t-4)+20\), <u>\(x=10t-20\)</u>.")),
             (r"Quel est son temps sur \(100\ \mathrm m\) ?", p(r"\(x=100\)."), p(r"\(10t=120\), <u>\(t=12\ \mathrm s\)</u>.")),
             (r"Calcule sa vitesse moyenne sur la course.", p(r"Distance totale, durée totale."), p(r"\(\dfrac{100}{12}\), <u>\(8{,}3\ms\)</u>, moins que \(10\ms\).")),
             (r"Quelle distance lui faut-il pour s'arrêter après la ligne ? En combien de temps ?", p(r"Nouvelle phase, \(v_0=10\ms\). Deux façons."), p(r"\(0-100=2\times(-2)\,d\), <u>\(d=25\ \mathrm m\)</u>. \(0=-2t+10\), <u>\(5\ \mathrm s\)</u>.")),
             (r"Une autre coureuse garde \(8\ms\) du début à la fin, départ lancé. Laquelle passe la ligne en premier ?", p(r"Calcule la date de passage de l'autre."), p(r"\(\dfrac{100}{8}=12{,}5\ \mathrm s\) : <u>la première, de \(0{,}5\ \mathrm s\)</u>."))]),

    exercice(1, "★", p(r"<strong>Lire une équation horaire.</strong> \(x=-2t^2+12t\) (SI, \(t\geq0\)).", r"a) Donne \(a\), \(v_0\) et \(x_0\).", r"b) Quelle est l'abscisse maximale atteinte ?", r"c) À quelle date repasse-t-il en \(O\), et avec quelle vitesse ?"),
             p(r"Au maximum de \(x\), \(v=0\)."), p(r"a) <u>\(a=-4\mss\), \(v_0=12\ms\), \(x_0=0\)</u>.", r"b) \(v=-4t+12=0\), \(t=3\ \mathrm s\), <u>\(x=18\ \mathrm m\)</u>.", r"c) \(-2t(t-6)=0\), <u>\(t=6\ \mathrm s\)</u>, <u>\(v=-12\ms\)</u>."))
    + exercice(2, "★★", p(r"<strong>Deux repères sur la route.</strong> Une voiture part sans vitesse d'un point \(O\) avec une accélération constante. Elle passe en \(A\) à \(4\ms\), puis en \(B\) à \(8\ms\). \(AB=12\ \mathrm m\).", r"a) Calcule son accélération.",
               r"b) Combien de temps met-elle entre \(A\) et \(B\) ?", r"c) À quelle distance de \(O\) est le point \(A\) ?"), p(r"a) et c) : sans le temps."),
               p(r"a) \(64-16=2a\times12\), <u>\(a=2\mss\)</u>.", r"b) \(8=2t+4\), <u>\(t=2\ \mathrm s\)</u>.", r"c) \(16-0=2\times2\times OA\), <u>\(OA=4\ \mathrm m\)</u>."))
    + exercice(3, "★★", p(r"<strong>\(54\) ou \(72\ \mathrm{km/h}\) ?</strong> Un enfant traverse à \(40\ \mathrm m\) devant une voiture. Le conducteur réagit en \(1\ \mathrm s\), puis freine avec \(a=-5\mss\).", r"a) À \(54\ \mathrm{km/h}\), s'arrête-t-il à temps ?",
               r"b) À \(72\ \mathrm{km/h}\), quelle serait sa distance d'arrêt ?", r"c) Dans ce cas, à quelle vitesse, en \(\mathrm{km/h}\), arriverait-il au niveau de l'enfant ?"),
               p(r"c) Il lui reste \(40\ \mathrm m\) moins la distance de réaction pour freiner."),
               p(r"a) \(15\ms\) : \(15+\dfrac{225}{10}=37{,}5\ \mathrm m\lt40\ \mathrm m\). <u>Oui, de justesse.</u>", r"b) \(20\ms\) : \(20+\dfrac{400}{10}\), <u>\(60\ \mathrm m\)</u>.",
                 r"c) Il freine sur \(20\ \mathrm m\) : \(v^2=400-2\times5\times20=200\), \(v\approx14{,}1\ms\), <u>environ \(51\ \mathrm{km/h}\)</u>."), p(r"\(18\ \mathrm{km/h}\) de plus au départ, et le choc a lieu à \(51\ \mathrm{km/h}\)."))
    + exercice(4, "★★★ type bac", p(r"<strong>L'ascenseur.</strong> Un ascenseur monte de \(45\ \mathrm m\). Il démarre avec \(a_1=1{,}5\mss\) pendant \(4\ \mathrm s\), monte à vitesse constante, puis freine avec \(a_3=-2\mss\) et s'arrête. Axe \((Oz)\) vers le haut, origine au départ, "
               r"\(t=0\) au démarrage.", r"1. Calcule la vitesse et la hauteur à la fin de la première phase.", r"2. Calcule la durée et la longueur du freinage.", r"3. Déduis-en la durée de la deuxième phase, puis la durée totale.", r"4. Écris \(z(t)\) pour chaque phase, "
               r"avec la même origine des dates.", r"5. Trace l'allure de \(v(t)\) et retrouve les \(45\ \mathrm m\).", r"6. L'entreprise veut réduire la durée, sans changer les accélérations. Quelle vitesse maximale faudrait-il pour supprimer la phase à vitesse constante ? Quelle serait alors la "
               r"durée ?"), p(r"6. C'est la fiche 5."),
               p(r"1. \(v_1=1{,}5\times4\), <u>\(6\ms\)</u>. \(z_1=\frac12\times1{,}5\times16\), <u>\(12\ \mathrm m\)</u>.", r"2. \(0=-2t+6\), <u>\(3\ \mathrm s\)</u>. \(\dfrac{36}{4}\), <u>\(9\ \mathrm m\)</u>.", r"3. \(45-12-9=24\ \mathrm m\) à \(6\ms\) : <u>\(4\ \mathrm s\)</u>. "
                 r"Total : <u>\(11\ \mathrm s\)</u>.", r"4. \(0\leq t\leq4\) : <u>\(z=0{,}75\,t^2\)</u>. \(4\leq t\leq8\) : <u>\(z=6(t-4)+12\)</u>. \(8\leq t\leq11\) : <u>\(z=-(t-8)^2+6(t-8)+36\)</u>.", r"5. Trapèze de bases \(4\) et \(11\), hauteur \(6\) : "
                 r"\(\dfrac{15\times6}{2}=45\ \mathrm m\).", r"6. \(\dfrac{v^2}{3}+\dfrac{v^2}{4}=45\), \(v^2=\dfrac{540}{7}\approx77{,}1\), <u>\(v\approx8{,}8\ms\)</u>. Durée : \(\dfrac{8{,}78}{1{,}5}+\dfrac{8{,}78}{2}\), <u>environ \(10{,}2\ \mathrm s\)</u>."),
               p(r"Contrôle de la question 4 : à \(t=11\ \mathrm s\), \(z=-9+18+36=45\ \mathrm m\).")),

    qcm("sortie", [
        (r"\(x=5t+3\). Le mouvement est :", [r"uniformément varié", r"uniforme", r"retardé"], 1, r"Pas de terme en \(t^2\)."),
        (r"Un mobile fait demi-tour quand :", [r"\(v\) s'annule et change de signe", r"\(a\) s'annule", r"\(x\) s'annule"], 0, r"Sa vitesse change de sens."),
        (r"À vitesse double, la distance de freinage (sans la réaction) est :", [r"double", r"la même", r"quadruple"], 2, r"Elle est proportionnelle à \(v_0^2\)."),
        (r"Une phase commence à \(t_1=3\ \mathrm s\), en \(x_1=10\ \mathrm m\), à \(5\ms\) constants. On écrit :", [r"\(x=5t+10\)", r"\(x=5(t-3)+10\)", r"\(x=5(t+3)+10\)"], 1, r"À \(t=3\), on doit trouver \(10\)."),
        (r"\(x\) passe de \(2\) à \(-3\), puis revient à \(1\ \mathrm m\). La distance parcourue est :", [r"\(1\ \mathrm m\)", r"\(5\ \mathrm m\)", r"\(9\ \mathrm m\)"], 2, r"\(5+4\)."),
    ]),
    a_retenir([
        r"Je commence par l'origine, l'axe, l'origine des dates.", r"MRU : \(x=vt+x_0\). MRUV : \(v=at+v_0\), \(x=\frac12at^2+v_0t+x_0\), \(v^2-v_0^2=2a(x-x_0)\).", r"L'accélération change : nouvelle phase. La vitesse et la position passent le relais.",
        r"Demi-tour : \(v=0\). La distance parcourue se compte en deux morceaux.", r"Arrêt d'une voiture : réaction <strong>plus</strong> freinage.",
    ]),
)

# ---------------------------------------------------------------- Deux mobiles et graphiques
CORPS["deux-mobiles"] = etape(
    qcm("entree", [
        (r"Deux mobiles se rencontrent quand ils ont, à la même date :", [r"la même vitesse", r"la même position", r"la même accélération"], 1, r"\(x_1=x_2\)."),
        (r"Une équation du second degré a deux solutions si :", [r"\(\Delta\gt0\)", r"\(\Delta=0\)", r"\(\Delta\lt0\)"], 0, r"Aucune si \(\Delta\lt0\)."),
        (r"Sur le graphe de \(x(t)\), la vitesse est :", [r"l'aire sous la courbe", r"l'ordonnée", r"la pente de la tangente"], 2, r"\(v=\dfrac{dx}{dt}\)."),
    ]),
    objectif(r"On suit deux mobiles à la fois : vont-ils se croiser ? Où ? Quand ? Puis on apprend à lire un mouvement sur un enregistrement ou sur une courbe.",
             r"Une poursuite, un dépassement, un bus qu'on veut rattraper : ce sont des questions classiques. Et l'enregistrement est ce que l'on fait en travaux pratiques.",
             r"Avec les équations de l'étape précédente, écrites pour <strong>chaque</strong> mobile. Une seule règle nouvelle : <strong>le même repère et le même chronomètre pour les deux</strong>.")
    + video("cin-deux-mobiles.mp4", "Rattraper le bus : rencontres et graphiques", "4 min 11")
    + r"""<h4>Que me demande-t-on, et quel outil je prends ?</h4>"""
    + tableau(["La question", "Ce que j'écris"], [["« Se croisent », « rattrape »", "\\(x_1(t)=x_2(t)\\)"], ["« Jamais rattrapé ? »", "\\(\\Delta\\lt0\\)"], ["L'écart est le plus grand ou le plus petit", "les vitesses sont égales : \\(v_1=v_2\\)"], ["Un enregistrement", "les différences entre distances "
               "successives"], ["Une courbe \\(x(t)\\)", "la pente donne \\(v\\)"], ["Une courbe \\(v(t)\\)", "la pente donne \\(a\\), l'aire donne la distance"]])
    + retenir(corps=p(r"1. Un seul axe, une seule origine, une seule origine des dates.", r"2. J'écris \(x_1(t)\) et \(x_2(t)\). Celui qui part plus tard, à \(t_0\), a \((t-t_0)\) dans son équation.", r"3. Je résous \(x_1=x_2\).",
                      r"4. Je garde les dates possibles : positives, et après le départ des deux mobiles."), label="La méthode de la rencontre")
    + p(r"<strong>Sur un graphe, attention à ce qu'il y a en ordonnée.</strong> Si les courbes \(x(t)\) se croisent, les mobiles se rencontrent. Si les courbes \(v(t)\) se croisent, ils ont seulement la même vitesse.")
    + examen(p(r"Une équation du second degré donne souvent deux dates. Ne jette pas la seconde sans réfléchir : elle peut avoir un sens. Dis pourquoi tu la gardes ou pourquoi tu l'écartes."), label="Au bac"),

    fiche(1, "Face à face", figure("mob-face", alt="Une moto roule vers la droite à 20 m/s, une voiture vers la gauche à 10 m/s, à 300 m l'une de l'autre."), r"La date et le lieu du croisement.", r"\(x_1=x_2\).",
          r"<p>\(x_1=v_1t\) et \(x_2=D-v_2t\), donc \(t=\dfrac{D}{v_1+v_2}\).</p>", r"Oublier le signe moins : le deuxième mobile avance vers les \(x\) décroissants.",
          p(r"\(D=300\ \mathrm m\), \(v_1=20\ms\), \(v_2=10\ms\).", r"\(x_1=20t\) et \(x_2=300-10t\).", r"\(20t=300-10t\), <u>\(t=10\ \mathrm s\)</u>, en <u>\(x=200\ \mathrm m\)</u>.", r"Contrôle : la moto a fait \(200\ \mathrm m\), la voiture \(100\ \mathrm m\)."))
    + fiche(2, "La poursuite", figure("mob-poursuite", alt="Le graphe de x en fonction de t : une droite pour la voiture, une parabole pour le motard ; elles se croisent à 10 s et 200 m."), r"Quand et où le poursuivant rattrape l'autre.", r"\(x_1=x_2\), puis je choisis la bonne solution.",
            r"<p>Départ au même endroit, au même instant : \(\frac12at^2=vt\), donc \(t=\dfrac{2v}{a}\).</p>", r"Croire qu'il le rattrape quand il a la même vitesse que lui. À cet instant, au contraire, l'écart est le plus grand.",
            p(r"Une voiture passe à \(20\ms\) devant un motard arrêté. Il démarre au même instant, avec \(a=4\mss\).", r"\(x_1=20t\) ; \(x_2=2t^2\). \(2t^2=20t\) : \(t=0\) (le passage) ou <u>\(t=10\ \mathrm s\)</u>, en <u>\(x=200\ \mathrm m\)</u>.",
              r"Vitesse du motard : \(4\times10\), <u>\(40\ms\)</u>, le double de la voiture.", r"<strong>Écart maximal</strong> : \(4t=20\), \(t=5\ \mathrm s\). Écart : \(100-50\), <u>\(50\ \mathrm m\)</u>."))
    + fiche(3, "L'enregistrement", figure("mob-enregistrement", alt="Cinq points espacés de 2,0 ; 2,8 ; 3,6 et 4,4 centimètres."), r"La nature du mouvement, l'accélération, une vitesse.", r"Les différences \(\Delta d\) entre deux distances successives.",
            r"<p>\(\tau\) est la durée entre deux points.</p>\[a=\frac{\Delta d}{\tau^2}\qquad v_2=\frac{M_1M_3}{2\tau}\]<p>Distances égales : uniforme. \(\Delta d\) constante : uniformément varié.</p>", r"Diviser par \(\tau\) au lieu de \(\tau^2\), ou laisser les centimètres et les "
            r"millisecondes.",
            p(r"\(\tau=40\ \mathrm{ms}\). Distances : \(2{,}0\) ; \(2{,}8\) ; \(3{,}6\) ; \(4{,}4\ \mathrm{cm}\).", r"Différences : toujours \(0{,}8\ \mathrm{cm}\). <u>Mouvement rectiligne uniformément accéléré.</u>", r"\(a=\dfrac{8\times10^{-3}}{(0{,}04)^2}\), <u>\(a=5\mss\)</u>.",
              r"\(v_2=\dfrac{(2{,}8+3{,}6)\times10^{-2}}{2\times0{,}04}\), <u>\(v_2=0{,}8\ms\)</u>."),
            volet("Démonstration de \\(a=\\dfrac{\\Delta d}{\\tau^2}\\)", p(r"Entre deux points, à partir d'un point où la vitesse est \(v\) : \(d_1=\frac12a\tau^2+v\tau\).", r"À l'intervalle suivant, la vitesse de départ est \(v+a\tau\) : \(d_2=\frac12a\tau^2+(v+a\tau)\tau\).",
                  r"La différence : \(d_2-d_1=a\tau^2\).")))
    + fiche(4, "Lire deux graphes de vitesse", figure("mob-deux-vitesses", alt="Le mobile A roule à 8 m/s constants ; le mobile B part de zéro, atteint 12 m/s à 6 s, puis garde cette vitesse."), r"La date où les vitesses sont égales, et celle de la rencontre.",
            r"Vitesses égales : les courbes se croisent. Rencontre : les <strong>aires</strong> sont égales (s'ils partent du même point).", r"<p>\(x_A=\) aire sous la courbe de \(A\), \(x_B=\) aire sous la courbe de \(B\).</p>", r"Lire la rencontre au croisement des courbes de vitesse.",
            p(r"\(A\) et \(B\) partent du même point à \(t=0\).", r"<strong>Même vitesse</strong> : à <u>\(t=4\ \mathrm s\)</u>. À cette date, \(A\) a fait \(32\ \mathrm m\), \(B\) seulement \(\dfrac{4\times8}{2}=16\ \mathrm m\).",
              r"<strong>Rencontre.</strong> À \(6\ \mathrm s\) : \(A\) a fait \(48\ \mathrm m\), \(B\) \(\dfrac{6\times12}{2}=36\ \mathrm m\). Ensuite, \(B\) reprend \(4\ \mathrm m\) par seconde. Il lui faut \(3\ \mathrm s\) : <u>\(t=9\ \mathrm s\), à \(72\ \mathrm m\)</u>.")),

    p(r"Le bus démarre, et tu cours derrière. Le rattraperas-tu ?")
    + guide(p(r"Un voyageur court à la vitesse constante de \(6\ms\) vers un bus arrêté. Quand il est à \(16\ \mathrm m\) derrière la porte, le bus démarre avec une accélération constante de \(1\mss\). On prend \(t=0\) à cet instant, et l'origine à la position du "
              r"voyageur."),
            [(r"Écris les équations horaires du voyageur et de la porte du bus.", p(r"Le bus part de \(x=16\ \mathrm m\), sans vitesse."), p(r"Voyageur : <u>\(x_1=6t\)</u>. Bus : <u>\(x_2=\frac12t^2+16\)</u>.")),
             (r"À quelles dates sont-ils au même endroit ?", p(r"\(x_1=x_2\) : un trinôme."), p(r"\(\frac12t^2-6t+16=0\), soit \(t^2-12t+32=0\). \(\Delta=144-128=16\) : <u>\(t=4\ \mathrm s\) et \(t=8\ \mathrm s\)</u>.")),
             (r"Que se passe-t-il à chacune de ces dates ?", p(r"Compare les vitesses à \(4\ \mathrm s\), puis à \(8\ \mathrm s\)."),
              p(r"À \(4\ \mathrm s\), le bus roule à \(4\ms\), moins vite que lui : <u>il rattrape la porte et peut monter</u>. S'il ne monte pas et continue de courir, il la dépasse. À \(8\ \mathrm s\), le bus roule à \(8\ms\) : <u>c'est la porte qui le "
                r"redépasse</u>.")),
             (r"À quelle distance de son point de départ monte-t-il ?", p(r"\(x_1\) à \(t=4\ \mathrm s\)."), p(r"\(6\times4\), <u>\(24\ \mathrm m\)</u>.")),
             (r"S'il était à \(20\ \mathrm m\) au départ, le rattraperait-il ? Quelle est alors la plus petite distance entre eux ?", p(r"Refais \(\Delta\). L'écart est minimal quand les vitesses sont égales."),
              p(r"\(t^2-12t+40=0\) : \(\Delta=-16\lt0\), <u>non</u>. Vitesses égales à \(t=6\ \mathrm s\) : écart \(=18+20-36\), <u>\(2\ \mathrm m\)</u>.")),
             (r"Quelle est la distance de départ maximale pour qu'il l'attrape ?", p(r"Au cas limite, \(\Delta=0\)."), p(r"Avec une distance \(D\) : \(t^2-12t+2D=0\), \(\Delta=144-8D=0\), <u>\(D=18\ \mathrm m\)</u>."))]),

    exercice(1, "★", p(r"<strong>Sur l'autoroute.</strong> Une voiture roule à \(90\ \mathrm{km/h}\). À \(250\ \mathrm m\) devant elle, un camion roule dans le même sens à \(72\ \mathrm{km/h}\).", r"a) En combien de temps la voiture rattrape-t-elle le camion ?", r"b) Quelle distance a-t-elle "
             r"parcourue ?"), p(r"Tu peux aussi raisonner sur l'écart : de combien diminue-t-il chaque seconde ?"),
             p(r"\(25\ms\) et \(20\ms\). \(x_1=25t\) ; \(x_2=20t+250\).", r"a) \(5t=250\), <u>\(t=50\ \mathrm s\)</u>. L'écart diminue bien de \(5\ \mathrm m\) par seconde.", r"b) <u>\(1250\ \mathrm m\)</u>."))
    + exercice(2, "★★", p(r"<strong>Un chariot qui ralentit.</strong> On enregistre un chariot toutes les \(50\ \mathrm{ms}\). Distances entre les points successifs \(M_0\), \(M_1\), \(M_2\), \(M_3\), \(M_4\) : \(4{,}0\) ; \(3{,}4\) ; \(2{,}8\) ; \(2{,}2\ \mathrm{cm}\).",
               r"a) Montre que le mouvement est uniformément varié, et calcule l'accélération.", r"b) Calcule la vitesse en \(M_2\).", r"c) Si le mouvement continue ainsi, combien de temps après \(M_2\) le chariot s'arrête-t-il ? À quelle distance de \(M_2\) ?"),
               p(r"Ici, les distances diminuent : quel est le signe de \(\Delta d\) ?"),
               p(r"a) Différences constantes : \(-0{,}6\ \mathrm{cm}\). \(a=\dfrac{-6\times10^{-3}}{(0{,}05)^2}\), <u>\(a=-2{,}4\mss\)</u>.", r"b) \(v_2=\dfrac{(3{,}4+2{,}8)\times10^{-2}}{0{,}1}\), <u>\(v_2=0{,}62\ms\)</u>.",
                 r"c) \(0=-2{,}4t+0{,}62\), <u>\(t\approx0{,}26\ \mathrm s\)</u>. \(d=\dfrac{0{,}62^2}{4{,}8}\), <u>\(d\approx8\ \mathrm{cm}\)</u>."))
    + exercice(3, "★★", p(r"<strong>Départs décalés.</strong> Amy part de \(O\) à \(t=0\), à vélo, à \(5\ms\) constants. Bineta part du même point \(4\ \mathrm s\) plus tard, à scooter, avec \(a=2{,}5\mss\).", r"a) Écris les deux équations horaires avec la même origine des dates.",
               r"b) À quelle date Bineta rattrape-t-elle Amy ? Où ?", r"c) L'équation a une autre solution. Pourquoi l'écarte-t-on ?"), p(r"Bineta : \((t-4)\), seulement pour \(t\geq4\)."),
               p(r"a) <u>\(x_1=5t\) ; \(x_2=1{,}25\,(t-4)^2\)</u>, pour \(t\geq4\ \mathrm s\).", r"b) \(1{,}25(t^2-8t+16)=5t\), soit \(t^2-12t+16=0\), \(t=6\pm\sqrt{20}\). <u>\(t\approx10{,}5\ \mathrm s\)</u>, à <u>\(52\ \mathrm m\)</u>.",
                 r"c) L'autre solution est \(1{,}5\ \mathrm s\) : <u>Bineta n'est pas encore partie</u>, son équation n'est pas valable."))
    + exercice(4, "★★★ type bac", p(r"<strong>Le contrôle de vitesse.</strong> Une voiture passe à \(25\ms\) devant un gendarme à moto, arrêté. Il démarre \(2\ \mathrm s\) plus tard avec \(a=5\mss\), jusqu'à \(35\ms\), puis garde cette vitesse. La voiture ne change pas d'allure. \(t=0\) au passage de la "
               r"voiture, origine au gendarme.", r"1. La voiture respecte-t-elle la limite de \(80\ \mathrm{km/h}\) ?", r"2. À quelle date le gendarme atteint-il \(35\ms\) ? Quelle distance a-t-il parcourue ?", r"3. Où est la voiture à cette date ? L'a-t-il déjà rattrapée ?",
               r"4. Écris l'équation horaire du gendarme dans la phase suivante.", r"5. À quelle date et à quelle distance rattrape-t-il la voiture ?", r"6. À quelle date l'écart entre eux était-il le plus grand ? Calcule-le."),
               p(r"Trois phases pour le gendarme : arrêté, accéléré, uniforme. Question 6 : même vitesse."),
               p(r"1. \(25\ms=90\ \mathrm{km/h}\) : <u>non</u>.", r"2. \(5(t-2)=35\), <u>\(t=9\ \mathrm s\)</u>. \(\frac12\times5\times7^2\), <u>\(122{,}5\ \mathrm m\)</u>.", r"3. \(25\times9\), <u>\(225\ \mathrm m\)</u> : pas encore, il a \(102{,}5\ \mathrm m\) de retard.",
                 r"4. <u>\(x=35(t-9)+122{,}5\)</u>, pour \(t\geq9\ \mathrm s\).", r"5. \(35t-192{,}5=25t\), <u>\(t=19{,}25\ \mathrm s\)</u>, à <u>\(481\ \mathrm m\)</u>.", r"6. \(5(t-2)=25\), <u>\(t=7\ \mathrm s\)</u>. Écart : \(175-62{,}5\), <u>\(112{,}5\ \mathrm m\)</u>."),
               p(r"Question 5 : si tu avais gardé la phase accélérée, tu aurais trouvé \(t\approx13{,}7\ \mathrm s\). Il aurait alors roulé à \(58\ms\), ce qui n'est pas possible ici.")),

    qcm("sortie", [
        (r"Les courbes \(v(t)\) de deux mobiles se croisent à \(3\ \mathrm s\). À cet instant :", [r"ils se rencontrent", r"ils ont la même vitesse", r"ils sont arrêtés"], 1, r"La rencontre se lit sur \(x(t)\)."),
        (r"Un mobile part \(5\ \mathrm s\) après l'autre. Dans son équation, on écrit :", [r"\((t-5)\)", r"\((t+5)\)", r"\(5t\)"], 0, r"À \(t=5\), il doit être à son départ."),
        (r"Sur un enregistrement, les distances successives sont \(2\), \(2\), \(2\ \mathrm{cm}\). Le mouvement est :", [r"accéléré", r"retardé", r"uniforme"], 2, r"Même distance pendant la même durée."),
        (r"Un poursuivant qui accélère a le plus grand retard quand :", [r"il démarre", r"il a la même vitesse que l'autre", r"il le rattrape"], 1, r"Avant, il perd du terrain ; après, il en gagne."),
        (r"\(x_1=x_2\) donne \(\Delta\lt0\). Cela veut dire :", [r"qu'il y a une erreur", r"qu'ils se croisent deux fois", r"qu'ils ne se rencontrent jamais"], 2, r"L'équation n'a pas de solution."),
    ]),
    a_retenir([
        r"Un seul repère, un seul chronomètre pour les deux mobiles.", r"Rencontre : \(x_1=x_2\). Écart maximal ou minimal : \(v_1=v_2\).", r"Départ retardé de \(t_0\) : je mets \((t-t_0)\).", r"Enregistrement : \(a=\dfrac{\Delta d}{\tau^2}\) et \(v_2=\dfrac{M_1M_3}{2\tau}\).",
        r"Je regarde toujours ce qu'il y a en ordonnée avant de lire un graphe.",
    ]),
)
