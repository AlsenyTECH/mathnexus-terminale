"""Partie 1 · Bienvenue : l'accueil du parcours (page simple, sans les quatre temps)."""
from moteur.blocs import a_toi, examen

CORPS = {}

CORPS["accueil"] = (
    r"""<p class="lead"><strong>10 à 11 points sur 20.</strong> C'est ce que vaut le problème au bac. Et presque
chaque année, c'est une étude de fonction. Le maîtriser, c'est la moitié de ta note.</p>

<h3>Voici ton défi</h3>
<p>À la fin de ce parcours, tu traiteras seul ce sujet, en entier :</p>
\[f(x)=\begin{cases} x-2+\sqrt{x^2+4|x|} & \text{si } x\le 0\\ \dfrac{x^3+2}{x^2-1} & \text{si } x>0\end{cases}\]
<p>Aujourd'hui, il te paraît long. Bientôt, chaque question aura un nom, une méthode et une réponse.</p>
"""
    + a_toi(r"<p><strong>Premier essai, tout de suite :</strong> combien vaut \(f(0)\) ? Laquelle des deux "
            r"formules faut-il prendre ?</p>",
            r"<p>La première, car \(0\le 0\). \(f(0)=-2\). Tu viens de répondre à ta première question de "
            r"bac.</p>")
    + r"""
<h3>Un sujet, quatre actes</h3>
<ul>
<li><strong>A · La fonction auxiliaire.</strong> \(g\) prépare le terrain : son signe donnera celui de \(f'\).</li>
<li><strong>B · L'étude de \(f\).</strong> Domaine, limites, raccordement en 0, asymptotes, dérivée, variations,
courbe.</li>
<li><strong>C · La réciproque.</strong> Montrer que \(f\) est une bijection, et étudier sa fonction
réciproque.</li>
<li><strong>D · La suite.</strong> Approcher un nombre qu'on ne sait pas calculer, grâce aux accroissements
finis.</li>
</ul>

<h3>Comment tu vas avancer</h3>
<p>Chaque étape dure 10 à 20 minutes et suit le même chemin : un test d'entrée, comprendre, démontrer, calculer,
s'exercer, un test de sortie. Tu sais toujours où tu en es.</p>
"""
    + examen(r"<p>Au bac, on peut admettre un résultat et continuer. Ce parcours t'apprend aussi ça : ne jamais "
             r"rester bloqué.</p>", label="Une règle d'or")
    + r"""
<p><strong>Première étape : le domaine de définition.</strong> 15 minutes. On y va.</p>
"""
)
