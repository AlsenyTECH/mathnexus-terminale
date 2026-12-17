"""Partie 1 · Bienvenue : l'accueil du parcours (page simple, sans les quatre temps).

L'accueil montre d'abord à quoi ressemble le problème du bac (sessions 2022, 2021 et 2019), puis donne le sujet fil rouge
du parcours en entier, au format du bac et sans ln ni exp, puis le plan : chaque partie du parcours répond à des
questions précises de ce sujet. Le script de la vidéo d'accueil est dans videos/accueil-script.md. Tous les résultats du sujet sont contrôlés par outils/verif_fonctions_accueil.py.
"""
from moteur.blocs import a_toi, examen, video

CORPS = {}

CORPS["accueil"] = (
    r"""<p class="lead"><strong>Environ 10 points sur 20.</strong> C'est ce que vaut le problème au bac S2. Et chaque
année, c'est une étude de fonction. Le maîtriser, c'est la moitié de ta note.</p>
"""
    + video("fa-accueil.mp4", "Le problème du bac : les fonctions changent, le squelette reste le même. "
            "Narration : voix de synthèse d'Alseny Diallo.", "2 min 43")
    + r"""
<h3>À quoi ressemble le problème du bac</h3>
<p>Voici les fonctions de trois sessions récentes (séries S2-S2A-S4-S5, épreuve du 1<sup>er</sup> groupe).</p>
<div class="table-wrap"><table>
<thead><tr><th>Session</th><th>La fonction auxiliaire</th><th>La fonction \(f\)</th><th>La fin du problème</th></tr></thead>
<tbody>
<tr><td><strong>2022</strong></td><td>(pas de fonction auxiliaire)</td>
<td>\(f(x)=1+x-x\ln x\) si \(0\lt x\lt 1\) ; \(f(x)=1+\dfrac{1}{\sqrt{x}}\) si \(x\geq1\)</td>
<td>Aire, valeurs intermédiaires, accroissements finis</td></tr>
<tr><td><strong>2021</strong></td><td>\(g(x)=\dfrac{1}{1+x}-1-\ln(1+x)\)</td>
<td>\(f(x)=e^{-x}\,[1+\ln(1+x)]\) si \(x\geq0\) ; \(f(x)=x+\dfrac{2e^{x}}{e^{x}+1}\) si \(x\lt 0\)</td>
<td>Aire</td></tr>
<tr><td><strong>2019</strong></td><td>\(g(x)=-1+xe^{x/2}\)</td>
<td>\(f(x)=-x+2+(2x-4)e^{x/2}\)</td>
<td>Aire</td></tr>
</tbody></table></div>
<p>Les fonctions changent. <strong>Les questions, elles, ne changent pas</strong> :</p>
<ol>
<li>étudier une fonction auxiliaire \(g\), montrer qu'une équation a une unique solution (théorème des valeurs intermédiaires) et trouver le signe de \(g\) ;</li>
<li>déterminer le domaine de définition de \(f\) ;</li>
<li>calculer les limites aux bornes, puis donner les asymptotes et les branches infinies ;</li>
<li>étudier la continuité et la dérivabilité au point où la formule change, et interpréter ;</li>
<li>calculer \(f'(x)\), trouver son signe grâce à \(g\), dresser le tableau de variation ;</li>
<li>tracer la courbe ;</li>
<li>terminer par une réciproque, une majoration (inégalité des accroissements finis) ou une aire.</li>
</ol>
<p>Au bac, la fonction contient presque toujours un <strong>logarithme</strong> ou une
<strong>exponentielle</strong>, associés à d'autres fonctions : un polynôme, une fraction, une racine carrée.</p>
<p>Dans ce parcours, tu apprends à répondre à toutes ces questions sur ces autres fonctions, <strong>sans \(\ln\)
ni exponentielle</strong> : polynômes, fonctions rationnelles, racines carrées, fonctions trigonométriques.
\(\ln\) et \(e^x\) auront leur propre module, juste après, avec exactement les mêmes questions.</p>

<h3>Ton défi : ce sujet, en entier</h3>
<p>À la fin du parcours, tu traiteras seul ce problème. Lis-le une fois, sans chercher à répondre.</p>

<div class="copie"><p class="lab">Problème type bac</p>
<p>Soit \(f\) la fonction définie par :</p>
\[f(x)=\begin{cases} \sqrt{x^2-2x}-x & \text{si } x\leq 0\\[4pt] \dfrac{x^3+x^2}{x^2-4} & \text{si } x\gt 0\end{cases}\]
<p>\((\mathcal{C}_f)\) est sa courbe dans un repère orthonormé (unité : 1 cm).</p>

<p><strong>Partie A.</strong> Soit \(g\) la fonction définie sur \([0\,;+\infty[\) par \(g(x)=x^3-12x-8\).</p>
<p>1. Étudier les variations de \(g\) et dresser son tableau de variation.</p>
<p>2. Montrer que l'équation \(g(x)=0\) admet une unique solution \(\alpha\) dans \([0\,;+\infty[\).
Vérifier que \(3{,}75\lt\alpha\lt 3{,}76\).</p>
<p>3. En déduire le signe de \(g(x)\) sur \([0\,;+\infty[\).</p>

<p><strong>Partie B.</strong></p>
<p>1. Montrer que le domaine de définition de \(f\) est \(D_f=\R\setminus\{2\}\).</p>
<p>2. a) Calculer les limites de \(f\) aux bornes de \(D_f\).</p>
<p>&nbsp;&nbsp;&nbsp;b) En déduire une asymptote de \((\mathcal{C}_f)\) parallèle à l'axe des ordonnées.</p>
<p>3. a) Montrer que \(\displaystyle\lim_{x\to-\infty}\big[f(x)-(-2x+1)\big]=0\). Interpréter graphiquement.</p>
<p>&nbsp;&nbsp;&nbsp;b) Montrer que, pour tout \(x\gt 0\) et \(x\neq2\), \(f(x)=x+1+\dfrac{4x+4}{x^2-4}\). En déduire que la
droite \((D)\) d'équation \(y=x+1\) est asymptote à \((\mathcal{C}_f)\) en \(+\infty\), puis étudier la position de
\((\mathcal{C}_f)\) par rapport à \((D)\) sur \(]0\,;+\infty[\).</p>
<p>4. a) Étudier la continuité de \(f\) en \(0\).</p>
<p>&nbsp;&nbsp;&nbsp;b) Étudier la dérivabilité de \(f\) en \(0\). Interpréter graphiquement les résultats.</p>
<p>5. a) Calculer \(f'(x)\) pour \(x\lt 0\) et montrer que \(f'(x)\lt 0\).</p>
<p>&nbsp;&nbsp;&nbsp;b) Montrer que, pour tout \(x\gt 0\) et \(x\neq2\), \(f'(x)=\dfrac{x\,g(x)}{(x^2-4)^2}\).</p>
<p>&nbsp;&nbsp;&nbsp;c) Dresser le tableau de variation de \(f\).</p>
<p>6. Montrer que \(f(\alpha)=\dfrac{3\alpha+2}{2}\).</p>
<p>7. Tracer les asymptotes, les demi-tangentes en \(0\), puis \((\mathcal{C}_f)\).</p>

<p><strong>Partie C.</strong> Soit \(h\) la restriction de \(f\) à l'intervalle \(I=\,]-\infty\,;0]\).</p>
<p>1. Montrer que \(h\) réalise une bijection de \(I\) sur un intervalle \(J\) à préciser.</p>
<p>2. Calculer \(h\left(-\dfrac23\right)\). Montrer que \(h^{-1}\) est dérivable en \(2\) et calculer
\((h^{-1})'(2)\).</p>
<p>3. Tracer la courbe de \(h^{-1}\) dans le même repère.</p>

<p><strong>Partie D.</strong> Soit \(\varphi\) la fonction définie sur \(K=[3\,;4]\) par
\(\varphi(x)=\sqrt{12+\dfrac8x}\).</p>
<p>1. Montrer que \(\alpha\) est solution de l'équation \(\varphi(x)=x\).</p>
<p>2. Montrer que, pour tout \(x\) de \(K\), \(|\varphi'(x)|\leq\dfrac18\).</p>
<p>3. En déduire que, pour tout \(x\) de \(K\), \(|\varphi(x)-\alpha|\leq\dfrac18\,|x-\alpha|\).</p>
<p>4. En déduire que \(\varphi(3{,}75)\) est une valeur approchée de \(\alpha\) à \(2\times10^{-3}\) près.</p>
</div>

<p>Aujourd'hui, ce sujet te paraît long. Bientôt, chaque question aura un nom, une méthode et une réponse.</p>
"""
    + a_toi(r"<p><strong>Premier essai, tout de suite :</strong> combien vaut \(f(0)\) ? Laquelle des deux "
            r"formules faut-il prendre ?</p>",
            r"<p>La première, car \(0\leq 0\). \(f(0)=\sqrt{0}-0=0\). Tu viens de répondre à ta première "
            r"question de bac.</p>")
    + r"""
<h3>Le plan du parcours</h3>
<p>Chaque partie du parcours t'apprend à répondre à un groupe de questions du sujet.</p>
<div class="table-wrap"><table>
<thead><tr><th>Partie du parcours</th><th>Ce que tu apprends</th><th>Questions du sujet</th></tr></thead>
<tbody>
<tr><td><strong>1. Domaine et limites</strong></td>
<td>Domaine de définition, calcul des limites (factorisation, quantité conjuguée, limites trigonométriques),
limites aux bornes, asymptotes, branches infinies</td><td>B.1, B.2, B.3</td></tr>
<tr><td><strong>2. Continuité</strong></td>
<td>Continuité en un point, prolongement par continuité, théorème des valeurs intermédiaires, théorème de la
bijection, encadrement de \(\alpha\)</td><td>A.2, B.4 a</td></tr>
<tr><td><strong>3. Dérivabilité et variations</strong></td>
<td>Nombre dérivé, demi-tangentes, calcul des dérivées, tableau de variation, fonction auxiliaire, théorèmes et
inégalités des accroissements finis</td><td>A.1, A.3, B.4 b, B.5, B.6, D</td></tr>
<tr><td><strong>4. La courbe</strong></td>
<td>Symétries, positions relatives, point d'inflexion, tracé dans le bon ordre</td><td>B.3 b, B.7</td></tr>
<tr><td><strong>5. La réciproque</strong></td>
<td>Restriction, bijection, dérivée et courbe de la réciproque</td><td>C</td></tr>
<tr><td><strong>6. Pour finir</strong></td>
<td>Ce que le correcteur attend, deux évaluations complètes, puis ce problème</td><td>Tout le sujet</td></tr>
</tbody></table></div>

<h3>Comment tu vas avancer</h3>
<p>Chaque étape dure 10 à 20 minutes et suit le même chemin : un test d'entrée, comprendre, démontrer, calculer,
s'exercer, un test de sortie. À la fin de chaque partie, une évaluation en temps limité. Tu sais toujours où tu en
es.</p>
"""
    + examen(r"<p>Au bac, on peut admettre un résultat et continuer. Ce parcours t'apprend aussi ça : ne jamais "
             r"rester bloqué.</p>", label="Une règle d'or")
    + r"""
<p><strong>Première étape : le domaine de définition.</strong> 15 minutes. On y va.</p>
"""
)
