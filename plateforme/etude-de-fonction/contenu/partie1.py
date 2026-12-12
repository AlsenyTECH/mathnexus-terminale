"""Partie 1 · Bienvenue : l'accueil du parcours (page simple, sans les quatre temps)."""
from moteur.blocs import prof, retenir

CORPS = {}

CORPS["accueil"] = (
    r"""<p class="lead">Ce parcours t'apprend à faire <strong>l'étude complète d'une fonction</strong>, du domaine
de définition jusqu'à la courbe de la réciproque. Les questions y sont traitées dans l'ordre où elles arrivent
dans un devoir ou au bac.</p>

<h3>Les fonctions étudiées</h3>
<ul>
<li>les polynômes, comme \(x^3-3x+1\) ;</li>
<li>les fonctions rationnelles, comme \(\dfrac{x^2+3}{x-1}\) ;</li>
<li>les fonctions irrationnelles (avec une racine carrée), comme \(x+\sqrt{x^2-1}\) ;</li>
<li>les fonctions définies par morceaux, et quelques fonctions trigonométriques.</li>
</ul>
<p>Les fonctions logarithme et exponentielle ont leur propre parcours. Tout ce que tu apprends ici te
servira encore là-bas.</p>

<h3>Le plan</h3>
<ol>
<li><strong>Domaine et limites</strong> : domaine de définition, limites aux bornes, formes indéterminées,
asymptotes, branches infinies.</li>
<li><strong>Continuité</strong> : continuité en un point, prolongement, théorème des valeurs intermédiaires,
théorème de la bijection.</li>
<li><strong>Dérivabilité et variations</strong> : nombre dérivé, demi-tangentes, calcul de dérivées, tableau de
variation, fonction auxiliaire, accroissements finis.</li>
<li><strong>La courbe</strong> : symétries, positions relatives, point d'inflexion, tracé.</li>
<li><strong>La réciproque</strong> : restriction, bijection, dérivée et courbe de la réciproque.</li>
<li><strong>Pour finir</strong> : ce que le correcteur attend, deux évaluations, un problème type bac.</li>
</ol>
<p>Chaque partie se termine par une <strong>évaluation</strong> : un QCM, puis un exercice rédigé comme en
devoir.</p>

<h3>Comment travailler une étape</h3>
<ol>
<li><strong>Test d'entrée.</strong> Quelques questions rapides. Si tu réponds juste à toutes, tu peux passer
directement à l'étape suivante.</li>
<li><strong>Comprendre.</strong> L'explication, avec des exemples.</li>
<li><strong>Démontrer.</strong> Les propriétés à connaître, et pourquoi elles sont vraies.</li>
<li><strong>Calculer.</strong> La méthode, appliquée ligne à ligne sur un exemple type.</li>
<li><strong>S'exercer.</strong> Des exercices de difficulté croissante. Fais-les sur une feuille, puis ouvre
la correction et compare ligne à ligne.</li>
<li><strong>Test de sortie.</strong> Il valide l'étape : une seule erreur est permise.</li>
</ol>
"""
    + retenir("Les encadrés « À connaître par cœur »",
              r"<p>Ce sont les résultats que tu dois savoir sans regarder. Recopie-les dans un cahier de "
              r"formules : tu le reliras avant chaque devoir.</p>")
    + prof(r"<p>Ne passe pas à l'étape suivante tant que tu ne réussis pas les exercices <em>sans regarder la "
           r"correction</em>. Dans une étude de fonction, chaque question sert à la suivante : une erreur sur le "
           r"domaine ou sur une limite se paie jusqu'à la courbe.</p>", label="Le mot du prof")
)
