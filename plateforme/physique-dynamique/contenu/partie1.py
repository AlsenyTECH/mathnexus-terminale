"""Partie 1 · Les outils : inertie, TCI et actions réciproques, TEC, énergie mécanique, quantité de mouvement.

Toutes les valeurs numériques sont contrôlées par outils/verif_dynamique_outils.py. Script de la vidéo :
outils/video/tutos/dyn-outils-1.py à dyn-outils-3.py. Espaces insécables devant ? : ; dans le texte. Sources d'inspiration : cours et TD de Wahab Diop, fascicules TS2, bac S2 2024 (exercice 3),
étapes de physique-p2-dynamique ; énoncés réécrits.
"""
from moteur.blocs import a_retenir, etape, examen, exercice, qcm, retenir, video

from _fiches import copie, guide, memo, volet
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

    # 1. Comprendre : le trajet du chariot. L'objectif d'abord ; puis chaque outil arrive quand une question l'exige.
    r"""<h4>L'objectif : où va-t-on, pourquoi, comment ?</h4>
<p><strong>Où va-t-on ?</strong> La dynamique explique les mouvements par les <strong>forces</strong>. Dans ce chapitre, tu
étudieras les chocs, les plans inclinés, les pendules et les pistes circulaires, les projectiles, les particules dans un champ
électrique et la chute dans un fluide.</p>
<p><strong>Pourquoi cette étape ?</strong> Tous ces exercices ont l'air différents, mais on les résout avec les
<strong>mêmes cinq outils</strong>. Ici, on n'étudie pas encore les chapitres : on prépare la boîte à outils.</p>
<p><strong>Comment ?</strong> Avec une seule histoire. Un chariot descend une pente, roule sur un sol lisse, accroche un autre
chariot, puis s'arrête sur un sol rugueux. On lui pose cinq questions, et chaque outil arrive quand on en a besoin.</p>
<p>À la fin, tu sauras :</p>
<ul>
<li>quels sont les outils ;</li>
<li>quand on les utilise ;</li>
<li>devant une question, <strong>lequel choisir</strong>.</li>
</ul>
"""
    + figure("outils-fil-rouge",
             alt="Un chariot de 2 kg descend une pente de 30 degrés de A à B (2,5 m), roule jusqu'en C où il accroche un "
                 "chariot de 3 kg, puis l'ensemble s'arrête en E sur un sol rugueux qui commence en D, où f = 5 N.",
             legende=r"Le chariot part de \(A\) sans vitesse. Pas de frottement avant \(D\). On prend \(g=10\mss\).")
    + video("dyn-outils-1.mp4", "La boîte à outils (1) : l'objectif, puis les forces et le TCI (question 1)", "5 min 40")
    + r"""
<h4>Question 1. En combien de temps descend-il la pente ?</h4>
<p>Il part de zéro et va de plus en plus vite. Pour trouver la durée, il faut savoir <strong>à quel rythme</strong> sa
vitesse augmente : c'est l'accélération. Et ce qui crée l'accélération, ce sont les <strong>forces</strong>.</p>
<p>Pour ne pas en oublier, deux questions : qui agit à distance ? La Terre, c'est le poids \(\vec P\). Qui touche le
chariot ? La pente, c'est la réaction \(\vec R_N\).</p>
"""
    + figure("outils-descente",
             alt="Le chariot sur la pente : le poids P vertical vers le bas, la réaction R_N perpendiculaire à la pente. "
                 "Le poids se projette en mg sin alpha le long de la pente (axe x) et en mg cos alpha perpendiculairement (axe y).",
             legende=r"L'angle \(\alpha\) de la pente se retrouve entre \(\vec P\) et la perpendiculaire à la pente : sinus le long "
                     r"de la pente, cosinus perpendiculairement.")
    + retenir(corps=r"<p>Dans un référentiel galiléen, la somme des forces extérieures est égale à la masse multipliée par "
              r"l'accélération du centre d'inertie \(G\) :</p>\[\sum\vec F_{\text{ext}}=m\,\vec a_G\]",
              label="Outil 1. Le théorème du centre d'inertie (TCI)")
    + copie(r"""<p><strong>Système</strong> : le chariot.</p>
<p><strong>Référentiel</strong> : terrestre, supposé galiléen.</p>
<p><strong>Forces</strong> : \(\vec P\) et \(\vec R_N\).</p>
<p><strong>Loi</strong> : d'après le TCI, \(\vec P+\vec R_N=m_1\vec a\).</p>
<p><strong>Projection</strong>, avec \((Ox)\) le long de la pente dans le sens du mouvement et \((Oy)\) perpendiculaire à la
pente :</p>
<p>sur \((Ox)\) : \(m_1g\sin\alpha+0=m_1a\), donc <u>\(a=g\sin\alpha\)</u> \(=10\times0{,}5\), <u>\(a=5\mss\)</u> ;</p>
<p>sur \((Oy)\) : \(R_N-m_1g\cos\alpha=0\) (pas de mouvement sur cet axe), donc <u>\(R_N=m_1g\cos\alpha\)</u>, <u>\(R_N\approx17{,}3\ \mathrm N\)</u>.</p>""")
    + r"""
<p>On connaît l'accélération. Pour la <strong>durée</strong>, il y a plusieurs façons. En voici deux.</p>
"""
    + copie(r"""<p><strong>Façon 1, avec la variation de vitesse.</strong> \(a=\dfrac{\Delta v}{\Delta t}\), donc
\(\Delta t=\dfrac{\Delta v}{a}\).</p>
<p>Il faut \(v_B\) : \(v_B^2-v_A^2=2a\,AB\), avec \(v_A=0\) (il part sans vitesse). Donc
\(v_B^2=2\times5\times2{,}5=25\) et \(v_B=5\ms\).</p>
<p>\(\Delta t=\dfrac{v_B-v_A}{a}=\dfrac{5-0}{5}\), <u>\(\Delta t=1\ \mathrm s\)</u>.</p>
<p><strong>Façon 2, avec l'équation horaire.</strong> \(x=\frac12at^2+v_0t+x_0\), avec \(v_0=0\) et \(x_0=0\) (origine en
\(A\)).</p>
<p>En \(B\) : \(AB=\frac12at^2\), donc <u>\(t=\sqrt{\dfrac{2\,AB}{a}}\)</u>, <u>\(t=1\ \mathrm s\)</u>.</p>""")
    + r"""
<p>Dans la première copie, regarde les mots en gras : <strong>système, référentiel, forces, loi, projection</strong>. C'est la méthode en cinq
temps. Tu l'écriras dans tous les exercices.</p>

"""
    + video("dyn-outils-2.mp4", "La boîte à outils (2) : l'énergie et l'inertie (questions 2 et 3)", "4 min 51")
    + r"""
<h4>Question 2. À quelle vitesse arrive-t-il en bas ?</h4>
<p>On demande une vitesse, <strong>sans parler de durée</strong>. On peut donc comparer le départ et l'arrivée, sans regarder ce
qui se passe entre les deux. Il y a deux façons de le faire.</p>
<p><strong>Façon 1 : le théorème de l'énergie cinétique.</strong> C'est la plus utilisée en Terminale S2.</p>
"""
    + retenir(corps=r"<p>Entre \(A\) et \(B\), la variation d'énergie cinétique d'un solide est égale à la somme des travaux des "
              r"forces extérieures, avec \(E_c=\frac12mv^2\) :</p>\[E_c(B)-E_c(A)=\sum W_{AB}(\vec F_{\text{ext}})\]",
              label="Outil 2. Le théorème de l'énergie cinétique (TEC)")
    + copie(r"""<p>TEC entre \(A\) et \(B\) : \(E_c(B)-E_c(A)=W(\vec P)+W(\vec R_N)\).</p>
<p>\(E_c(A)=0\), car il part sans vitesse.</p>
<p>\(W(\vec R_N)=0\), car \(\vec R_N\) est perpendiculaire au déplacement.</p>
<p>\(W(\vec P)=m_1gh\), positif car il descend de la hauteur \(h\).</p>
<p><strong>La hauteur</strong> : dans le triangle de la pente, \(\sin\alpha=\dfrac{h}{AB}\), donc
\(h=AB\sin\alpha=2{,}5\times0{,}5=1{,}25\ \mathrm m\).</p>
<p>Donc \(\frac12m_1v_B^2=m_1gh\), et <u>\(v_B=\sqrt{2gh}\)</u> \(=\sqrt{25}\), <u>\(v_B=5\ms\)</u>.</p>""")
    + r"""
<p><strong>Façon 2 : l'énergie mécanique.</strong> C'est la somme de l'énergie cinétique (liée à la vitesse) et de l'énergie
potentielle (liée à la hauteur) : \(E_m=E_c+E_p\), avec \(E_p=mgz\).</p>
"""
    + figure("outils-energie",
             alt="En A toute l'énergie est potentielle, à mi-pente elle est partagée en deux moitiés, en B toute "
                 "l'énergie est cinétique. La somme vaut 25 joules partout.",
             legende="L'énergie change de forme. La somme ne change pas.")
    + retenir(corps=r"<p>Sans frottement, l'énergie mécanique se conserve :</p>\[E_m(A)=E_m(B)\]",
              label="Outil 3. L'énergie mécanique")
    + copie(r"""<p>On prend \(E_p=0\) en \(B\), en bas de la pente.</p>
<p><strong>En \(A\)</strong>, la vitesse est nulle, donc \(E_c(A)=0\) : \(E_m(A)=E_p(A)=m_1gh\).</p>
<p><strong>En \(B\)</strong>, la hauteur est nulle, donc \(E_p(B)=0\) : \(E_m(B)=E_c(B)=\frac12m_1v_B^2\).</p>
<p>Pas de frottement, donc \(E_m(A)=E_m(B)\) : \(m_1gh=\frac12m_1v_B^2\). On retrouve <u>\(v_B=5\ms\)</u>.</p>""")
    + r"""
<p>Le TEC marche aussi avec du frottement ; l'égalité \(E_m(A)=E_m(B)\), seulement sans frottement. Et aucun des deux ne donne
<strong>la durée</strong> : pour elle, c'est le TCI.</p>

<h4>Question 3. Sur le sol lisse, pourquoi continue-t-il sans être poussé ?</h4>
<p>Faisons encore le bilan des forces : \(\vec P\) vers le bas, \(\vec R_N\) vers le haut. Elles se compensent. Rien ne
pousse le chariot, mais <strong>rien ne le freine non plus</strong>.</p>
"""
    + figure("outils-lisse",
             alt="Le chariot sur le sol lisse à deux instants : le poids et la réaction se compensent, la vitesse est "
                 "la même.",
             legende=r"Forces compensées : même direction, même sens, même vitesse.")
    + retenir(corps=r"<p>Dans un référentiel galiléen, si les forces extérieures se compensent, \(G\) reste au repos ou avance en "
              r"ligne droite à vitesse constante. La réciproque est vraie.</p>"
              r"\[\sum\vec F_{\text{ext}}=\vec 0\iff\vec v_G=\overrightarrow{\text{constante}}\]",
              label="Outil 4. Le principe de l'inertie")
    + copie(r"""<p>\(\vec P+\vec R_N=\vec 0\) : le mouvement est rectiligne uniforme. Le chariot arrive en \(C\) avec
<u>\(v_C=5\ms\)</u>.</p>""")
    + video("dyn-outils-3.mp4", "La boîte à outils (3) : le choc, l'arrêt, et bien choisir (questions 4 et 5)", "6 min 28")
    + r"""
<h4>Question 4. À quelle vitesse roulent-ils après le choc ?</h4>
<p>Quand deux objets se heurtent, on dit qu'il y a un <strong>choc</strong>. Pour étudier un choc, on a besoin d'une nouvelle
grandeur : la <strong>quantité de mouvement</strong>, notée \(\vec p\). C'est simplement <strong>la masse multipliée par la
vitesse</strong> : \(\vec p=m\,\vec v\). Elle mesure l'élan d'un objet : plus il est lourd et plus il va vite, plus il a
d'élan.</p>
<p>Avant le choc, le chariot 1 a \(2\times5=10\kgms\) et le chariot 2, immobile, a \(0\). Au total : \(10\kgms\).</p>
<p>Il existe <strong>deux types de chocs</strong> :</p>
<div class="table-wrap"><table>
<thead><tr><th></th><th>Choc mou</th><th>Choc élastique</th></tr></thead>
<tbody>
<tr><td>Après le choc, les objets</td><td>restent accrochés</td><td>se séparent</td></tr>
<tr><td>Quantité de mouvement totale</td><td><strong>se conserve</strong></td><td><strong>se conserve</strong></td></tr>
<tr><td>Énergie cinétique totale</td><td>ne se conserve pas</td><td><strong>se conserve</strong></td></tr>
</tbody></table></div>
<p>La quantité de mouvement se conserve donc <strong>dans les deux cas</strong>. C'est elle, l'outil des chocs. Tu étudieras ces
deux chocs en détail dans l'étape suivante, « Chocs et recul » : ici, retiens seulement l'outil.</p>
"""
    + figure("outils-choc",
             alt="Avant : le chariot de 2 kg arrive à 5 mètres par seconde sur le chariot de 3 kg immobile. Pendant : "
                 "chacun pousse l'autre avec la même force, en sens contraire. Après : ils roulent ensemble.",
             legende="Nos chariots restent accrochés : c'est un choc mou.")
    + r"""
<p><strong>Pourquoi se conserve-t-elle ?</strong> Pendant le choc, chaque chariot pousse l'autre aussi fort, en sens contraire :
\(\vec F_{1/2}=-\vec F_{2/1}\). Ce sont les <strong>actions réciproques</strong>. L'élan que l'un perd, l'autre le gagne : le
total ne change pas.</p>
"""
    + retenir(corps=r"<p>Dans un choc, la quantité de mouvement totale du système (isolé ou pseudo-isolé) se conserve :</p>"
              r"\[\vec p_{\text{avant}}=\vec p_{\text{après}}\]",
              label="Outil 5. La quantité de mouvement")
    + copie(r"""<p>Système {deux chariots}, pseudo-isolé pendant le choc.</p>
<p>Avant : \(m_1v_C+0\). Après, ils roulent ensemble : \((m_1+m_2)\,v'\).</p>
<p>Sur l'axe du mouvement : \(m_1v_C+0=(m_1+m_2)\,v'\), donc <u>\(v'=\dfrac{m_1v_C}{m_1+m_2}\)</u> \(=\dfrac{2\times5}{2+3}\), <u>\(v'=2\ms\)</u>.</p>
<p>Énergie cinétique : \(25\ \mathrm J\) avant, \(10\ \mathrm J\) après. Elle ne se conserve pas : c'est bien un choc mou. Le
reste est parti en chaleur et en déformation.</p>""")
    + r"""
<h4>Question 5. Sur quelle distance s'arrêtent-ils ?</h4>
<p>Sur le sol lisse, rien ne change jusqu'en \(D\) (outil 4). Ensuite, une nouvelle force apparaît : le frottement \(\vec f\). On
demande une <strong>distance</strong>, sans durée. Tu connais déjà l'outil : <strong>le TEC</strong>, comme sur la pente, avec une
force de plus.</p>
"""
    + figure("outils-arret",
             alt="Les deux chariots accrochés roulent sur le sol rugueux : le frottement f est opposé à la vitesse. Ils "
                 "s'arrêtent après la distance DE.",
             legende=r"\(\vec f\) est opposé au déplacement : son travail est \(-f\times DE\).")
    + copie(r"""<p>Système {deux chariots accrochés}. TEC entre \(D\) et \(E\) :</p>
<p>\(E_c(E)-E_c(D)=W(\vec P)+W(\vec R_N)+W(\vec f)\).</p>
<p>\(E_c(E)=0\), car ils sont arrêtés. \(E_c(D)=\frac12(m_1+m_2)v'^2=\frac12\times5\times2^2=10\ \mathrm J\).</p>
<p>\(W(\vec P)=W(\vec R_N)=0\), car ces forces sont perpendiculaires au déplacement.</p>
<p>\(W(\vec f)=-f\times DE\), négatif car \(\vec f\) est opposé au déplacement.</p>
<p>Donc \(0-\frac12(m_1+m_2)v'^2=-f\,DE\), et <u>\(DE=\dfrac{(m_1+m_2)\,v'^2}{2f}\)</u> \(=\dfrac{10}{5}\), <u>\(DE=2\ \mathrm m\)</u>.</p>""")
    + volet("L'autre façon : le TCI",
            r"<p>Sur l'axe du mouvement : \(-f=(m_1+m_2)\,a\), donc \(a=-\dfrac55=-1\mss\).</p>"
            r"<p>\(v_E^2-v_D^2=2a\,DE\) : \(0-4=-2\,DE\), donc \(DE=2\ \mathrm m\).</p>")
    + r"""
<h4>Le bilan : quel outil choisir ?</h4>
<p>Ta boîte à outils est complète. C'était toujours le même chariot. Ce qui a changé, c'est <strong>la question</strong>. Voilà le réflexe de tout le
parcours : <strong>« Que me demande-t-on, et quel outil je prends ? »</strong></p>
"""
    + figure("outils-choisir",
             alt="Repos ou vitesse constante : principe de l'inertie. Accélération, force ou durée : théorème du centre "
                 "d'inertie. Vitesse ou distance sans durée : théorème de l'énergie cinétique. Vitesse ou hauteur sans "
                 "frottement : énergie mécanique. Choc, recul ou séparation : quantité de mouvement.",
             legende="Le tableau de choix. Tu le retrouveras au début de chaque étape.")
    + examen(r"<p>Le système, le référentiel et le bilan des forces rapportent des points, même si le calcul est faux. "
             r"Écris-les toujours, avec le schéma.</p>", label="Au bac"),

    # 2. Les fiches : l'aide-mémoire, à consulter
    r"""<p>Voici l'aide-mémoire des outils. <strong>Tu n'as pas à l'apprendre d'un bloc</strong> : reviens-y quand un exercice
te le demande. Les démonstrations sont dans les volets.</p>
"""
    + memo("Principe de l'inertie",
           r"Repos, ou ligne droite à vitesse constante.",
           r"\[\sum\vec F_{\text{ext}}=\vec 0\iff\vec v_G=\overrightarrow{\text{constante}}\]",
           r"Croire qu'il faut une force vers l'avant pour avancer. À vitesse constante, la force qui tire est seulement "
           r"égale au frottement.")
    + memo("Théorème du centre d'inertie (TCI)",
           r"On demande une accélération, une force ou une durée.",
           r"\[\sum\vec F_{\text{ext}}=m\,\vec a_G\]",
           r"Écrire \(R_N=mg\) partout. Sur une pente, \(R_N=mg\cos\alpha\).",
           volet("Le lien avec le principe de l'inertie",
                 r"<p>Si \(\sum\vec F_{\text{ext}}=\vec 0\), alors \(\vec a_G=\vec 0\) : la vitesse de \(G\) est un vecteur "
                 r"constant. Le principe de l'inertie est le cas particulier du TCI où les forces se compensent.</p>"))
    + memo("Actions réciproques",
           r"On demande la force que l'objet exerce sur son support, sur un fil, sur un autre objet.",
           r"\[\vec F_{A/B}=-\vec F_{B/A}\]",
           r"Dire qu'elles « se compensent ». Elles agissent sur deux corps différents : elles ne sont jamais dans le même "
           r"bilan.")
    + memo("Théorème de l'énergie cinétique (TEC)",
           r"On demande une vitesse ou une distance, sans parler de durée.",
           r"\[\tfrac12mv_B^2-\tfrac12mv_A^2=\sum W_{AB}(\vec F_{\text{ext}})\]"
           r"<p>Poids : \(+mgh\) en descente, \(-mgh\) en montée.</p><p>Réaction normale : \(0\).</p>"
           r"<p>Frottement constant sur une longueur \(\ell\) : \(-f\ell\).</p>"
           r"<p>Force constante, trajet rectiligne : \(W_{AB}(\vec F)=F\times AB\times\cos\theta\).</p>",
           r"Oublier le signe moins du frottement, ou oublier \(\frac12mv_A^2\) quand l'objet est lancé.",
           figure("outils-travail",
                  alt="Une force inclinée vers l'avant a un travail positif ; la réaction normale, perpendiculaire au "
                      "déplacement, a un travail nul ; le frottement, opposé au déplacement, a un travail négatif.",
                  legende="Le signe du travail se lit sur le dessin.")
           + volet("Démonstration : du TCI au TEC (forces constantes, trajet rectiligne)",
                   r"<p>Sur l'axe du mouvement, le TCI donne \(\sum F_x=ma\), avec \(a\) constante.</p>"
                   r"<p>Le mouvement est uniformément varié : \(v_B^2-v_A^2=2a\,AB\).</p>"
                   r"<p>On multiplie par \(\dfrac m2\) : \(\frac12mv_B^2-\frac12mv_A^2=ma\,AB=\sum F_x\,AB\).</p>"
                   r"<p>Or \(F_x\,AB\) est le travail de \(\vec F\) entre \(A\) et \(B\). C'est le TEC. On admet qu'il "
                   r"reste vrai sur un trajet courbe.</p>"))
    + memo("Énergie mécanique",
           r"On demande une vitesse ou une hauteur, sans frottement.",
           r"\[E_m=\tfrac12mv^2+mgz\]<p>Sans frottement : \(E_m(A)=E_m(B)\).</p>"
           r"<p>Avec frottement : \(E_m(B)-E_m(A)=W_{AB}(\vec f)\lt0\).</p>",
           r"Écrire que \(E_m\) se conserve alors que l'énoncé donne un frottement.",
           volet("Démonstration : du TEC à l'énergie mécanique",
                 r"<p>Le travail du poids est \(W_{AB}(\vec P)=mg(z_A-z_B)=E_p(A)-E_p(B)\). La réaction normale ne "
                 r"travaille pas.</p>"
                 r"<p>Le TEC devient : \(E_c(B)-E_c(A)=E_p(A)-E_p(B)+W_{AB}(\vec f)\).</p>"
                 r"<p>On regroupe : \(E_m(B)-E_m(A)=W_{AB}(\vec f)\). Sans frottement, la différence est nulle.</p>"))
    + memo("Quantité de mouvement",
           r"On demande une vitesse juste après un choc, un recul ou une séparation.",
           r"\[m_1\vec v_1+m_2\vec v_2=m_1\vec v_1\,'+m_2\vec v_2\,'\]<p>Unité : "
           r"\(\mathrm{kg\cdot m\cdot s^{-1}}\).</p>",
           r"Appliquer le TEC à travers un choc : on ne connaît pas les forces de contact, et de l'énergie cinétique peut se "
           r"perdre.",
           volet("Démonstration : pourquoi elle se conserve",
                 r"<p>Deux solides se heurtent. On suppose que les forces extérieures se compensent sur chacun : il reste la "
                 r"force que chacun exerce sur l'autre.</p>"
                 r"<p>TCI pour chacun : \(\dfrac{d\vec p_1}{dt}=\vec F_{2/1}\) et \(\dfrac{d\vec p_2}{dt}=\vec F_{1/2}\) "
                 r"(car \(m\vec a=\dfrac{d(m\vec v)}{dt}\)).</p>"
                 r"<p>On additionne : \(\dfrac{d(\vec p_1+\vec p_2)}{dt}=\vec F_{2/1}+\vec F_{1/2}=\vec 0\), d'après les "
                 r"actions réciproques.</p><p>La somme \(\vec p_1+\vec p_2\) est donc constante.</p>"))
    + r"""
<h4>Où tu retrouveras ces outils</h4>
<ul>
<li><strong>Chocs</strong> : quantité de mouvement.</li>
<li><strong>Plan incliné</strong> : TCI pour l'accélération, TEC pour la vitesse.</li>
<li><strong>Pendule, piste circulaire</strong> : énergie pour la vitesse, puis TCI pour la tension ou la réaction.</li>
<li><strong>Projectile, particule dans un champ électrique</strong> : TCI, puis équations horaires.</li>
<li><strong>Chute dans un fluide</strong> : TCI, puis principe de l'inertie quand la vitesse devient constante.</li>
</ul>
<p>Les situations changent, les outils restent les mêmes.</p>
""",

    # 3. Avec un guide : choisir d'abord, calculer ensuite
    r"""<p>Même démarche que pour le chariot, avec un nouvel objet. <strong>Avant de calculer</strong>, lis les six questions
et écris à côté de chacune le nom de l'outil. Vérifie ton choix, puis lance-toi.</p>
"""
    + volet("Vérifier mes choix d'outils",
            r"<p>Questions 1 et 2 : une force, une accélération → TCI.</p>"
            r"<p>Question 3 : une vitesse, sans durée → TEC.</p>"
            r"<p>Question 4 : une durée → on se sert de l'accélération donnée par le TCI.</p>"
            r"<p>Question 5 : une distance, sans durée → TEC.</p>"
            r"<p>Question 6 : une vitesse constante → principe de l'inertie.</p>")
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
             r"<p>\(F-f=ma\), donc <u>\(a=\dfrac{F-f}{m}\)</u> \(=\dfrac{80-40}{20}\), <u>\(a=2\mss\)</u>.</p>"),
            (r"La caisse arrive en \(B\), avec \(AB=4\ \mathrm m\). Calcule sa vitesse \(v_B\).",
             r"<p>Quatre forces, mais deux ne travaillent pas. Lesquelles sont perpendiculaires au déplacement ?</p>",
             r"<p>\(\frac12mv_B^2-0=F\,AB-f\,AB\), donc <u>\(v_B=\sqrt{\dfrac{2(F-f)\,AB}{m}}\)</u>.</p>"
             r"<p>\(v_B=\sqrt{\dfrac{2\times40\times4}{20}}=\sqrt{16}\), <u>\(v_B=4\ms\)</u>. Vérification avec le TCI : \(v_B^2=2a\,AB=16\).</p>"),
            (r"Combien de temps a duré le trajet \(AB\) ?",
             r"<p>Une durée : le TEC ne suffit plus. Sers-toi de l'accélération.</p>",
             r"<p>\(v_B=a\,t\), donc <u>\(t=\dfrac{v_B}{a}\)</u> \(=\dfrac42\), <u>\(t=2\ \mathrm s\)</u>.</p>"),
            (r"En \(B\), on lâche la corde. Quelle distance \(BC\) la caisse parcourt-elle encore ?",
             r"<p>Refais le bilan des forces : \(\vec F\) a disparu. Puis demande-toi si l'on parle de durée.</p>",
             r"<p>TEC entre \(B\) et \(C\) : \(0-\frac12mv_B^2=-f\,BC\), donc <u>\(BC=\dfrac{mv_B^2}{2f}\)</u>. Application numérique : "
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
<p>a) \(a_z=2\mss\) : <u>\(T=m(g+a_z)=500\times12=6000\ \mathrm N\)</u>.</p>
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
        r"Vitesse ou distance sans durée : TEC. Sans frottement, l'énergie mécanique marche aussi.",
        r"Choc (mou ou élastique), recul : la quantité de mouvement \(\vec p=m\vec v\) se conserve.",
        r"Cinq temps : système, référentiel, bilan des forces, loi, projection.",
    ]),
)
