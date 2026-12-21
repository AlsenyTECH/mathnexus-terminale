"""Partie 2 · Domaine et limites, au nouveau format (quatre temps, figures TikZ fixes, sans graphique à curseur).

Étape « domaine » : chaque famille de fonctions du programme, une par une. Les autres étapes de la partie restent dans contenu/etapes/<clé>.html jusqu'à leur
réécriture ; une clé ne peut être écrite qu'à un seul endroit (supprimer le .html quand l'étape passe ici).
"""
from moteur.blocs import a_retenir, a_toi, demo, etape, examen, exercice, methode, qcm, retenir

from _figures import figure

CORPS = {}


def copie(corps, label="Sur la copie"):
    """La rédaction attendue, écrite « à la main » comme sur une copie."""
    return '<div class="copie"><p class="lab">%s</p>%s</div>' % (label, corps)


# ---------------------------------------------------------------------------------------------------------------
# Étape « domaine » : Le domaine de définition, type de fonction par type de fonction
# ---------------------------------------------------------------------------------------------------------------
def famille(numero, nom, definition, regle, exemples):
    """Une famille de fonctions : ce que c'est, la règle de son domaine, des exemples traités."""
    return ('<h4>%s. %s</h4><p><strong>Ce que c\'est.</strong> %s</p><p><strong>Son domaine.</strong> %s</p>%s'
            % (numero, nom, definition, regle, exemples))


def exemple(corps):
    return '<div class="copie"><p class="lab">Exemple</p>%s</div>' % corps


CORPS["domaine"] = etape(
    # Test d'entrée : les outils dont l'étape a besoin
    qcm("entree", [
        (r"\(x^2-4\geq0\) équivaut à :",
         [r"\(x\geq2\)", r"\(x\leq-2\) ou \(x\geq2\)", r"\(-2\leq x\leq2\)"], 1,
         r"\(x^2-4=(x-2)(x+2)\) est du signe de \(a=1\) à l'extérieur des racines \(-2\) et \(2\)."),
        (r"Le nombre \(\sqrt{u}\) existe dans \(\R\) si et seulement si :",
         [r"\(u\gt 0\)", r"\(u\neq0\)", r"\(u\geq0\)"], 2,
         r"On peut prendre la racine de \(0\) : \(\sqrt0=0\). La condition est donc large."),
        (r"Les racines de \(x^2-x-2\) sont :",
         [r"\(-1\) et \(2\)", r"\(1\) et \(-2\)", r"il n'y en a pas"], 0,
         r"\(\Delta=(-1)^2-4\times1\times(-2)=9\), donc \(x=\dfrac{1\pm3}{2}\) : \(-1\) et \(2\)."),
        (r"\(\cos x=0\) pour :",
         [r"\(x=k\pi\)", r"\(x=\dfrac{\pi}{2}+k\pi\)", r"\(x=2k\pi\)"], 1,
         r"Sur le cercle trigonométrique, le cosinus est nul en haut et en bas : \(\dfrac{\pi}{2}\), "
         r"\(-\dfrac{\pi}{2}\), \(\dfrac{3\pi}{2}\)…"),
    ]),

    # 1. Comprendre : chaque famille de fonctions, une par une
    r"""<p>Le <strong>domaine de définition</strong> \(D_f\) est l'ensemble des réels \(x\) pour lesquels on peut
calculer \(f(x)\). Au bac, c'est presque toujours la <strong>première question</strong>, et tout le reste en
dépend : les limites se calculent aux bornes de \(D_f\), les variations s'étudient sur \(D_f\).</p>
<p>Dans ce parcours, <strong>deux opérations seulement sont interdites</strong> :</p>
<ul>
<li>diviser par zéro ;</li>
<li>prendre la racine carrée d'un nombre strictement négatif.</li>
</ul>
<p>Chercher un domaine, c'est donc toujours la même démarche : <strong>reconnaître la famille</strong> de la
fonction, repérer les dénominateurs et les racines, écrire les conditions. Voici les familles du programme, une
par une.</p>
"""
    + famille(1, "Les fonctions polynômes",
              r"Une somme de termes de la forme \(a\,x^n\), avec \(n\) entier naturel : "
              r"\(f(x)=a_nx^n+\dots+a_1x+a_0\). Ni dénominateur contenant \(x\), ni racine.",
              r"On peut toujours calculer : \(D_f=\R\).",
              exemple(r"<p>\(f(x)=2x^3-5x+1\) est un polynôme. <u>\(D_f=\R\).</u></p>"))
    + a_toi(r"<p>\(g(x)=\dfrac{x^2-3}{4}\) est-elle une fonction polynôme ? Quel est son domaine ?</p>",
            r"<p>Oui : \(g(x)=\dfrac14x^2-\dfrac34\). Le dénominateur \(4\) est un nombre, il ne contient pas "
            r"\(x\). \(D_g=\R\).</p>")
    + famille(2, "Les fonctions rationnelles",
              r"Le quotient de deux polynômes : \(f(x)=\dfrac{P(x)}{Q(x)}\).",
              r"\(f(x)\) existe si et seulement si \(Q(x)\neq0\). On cherche les racines du dénominateur et on "
              r"les retire de \(\R\). Le numérateur ne joue aucun rôle.",
              exemple(r"<p>\(f(x)=\dfrac{2x+1}{x^2-x-2}\). \(f(x)\) existe ssi \(x^2-x-2\neq0\). "
                      r"\(\Delta=9\) : les racines sont \(-1\) et \(2\).</p>"
                      r"<p><u>\(D_f=\R\setminus\{-1\,;2\}=\,]-\infty\,;-1[\,\cup\,]-1\,;2[\,\cup\,]2\,;+\infty[\).</u></p>"
                      r"<p>\(g(x)=\dfrac{x}{x^2+1}\). \(x^2+1\geq1\) ne s'annule jamais. <u>\(D_g=\R\).</u></p>"))
    + a_toi(r"<p>Détermine le domaine de \(g(x)=\dfrac{x-3}{x^2-9}\). Attention au piège.</p>",
            r"<p>\(x^2-9=0\iff x=3\) ou \(x=-3\). \(D_g=\R\setminus\{-3\,;3\}\). Le piège : "
            r"\(\dfrac{x-3}{x^2-9}=\dfrac{1}{x+3}\) pour \(x\neq3\), mais \(g(3)\) n'existe pas. On cherche "
            r"toujours le domaine sur l'expression <strong>de départ</strong>, avant de simplifier.</p>")
    + famille(3, "Les fonctions irrationnelles",
              r"Une fonction dont l'expression contient une racine carrée portant sur \(x\) : "
              r"\(\sqrt{u(x)}\).",
              r"\(\sqrt{u(x)}\) existe si et seulement si \(u(x)\geq0\). Si la racine est au "
              r"<strong>dénominateur</strong>, elle ne doit pas être nulle non plus : \(u(x)\gt 0\).",
              exemple(r"<p>\(f(x)=\sqrt{3-x}\) existe ssi \(3-x\geq0\iff x\leq3\). "
                      r"<u>\(D_f=\,]-\infty\,;3]\).</u></p>"
                      r"<p>\(g(x)=\dfrac{1}{\sqrt{x-1}}\) existe ssi \(x-1\gt 0\). <u>\(D_g=\,]1\,;+\infty[\).</u></p>"
                      r"<p>\(h(x)=\sqrt{x^2+1}\) : \(x^2+1\gt 0\) pour tout \(x\). <u>\(D_h=\R\).</u></p>"))
    + r"""
<p>Quand il y a un <strong>trinôme sous la racine</strong>, on fait un tableau de signes. Pour
\(k(x)=\sqrt{x^2-4}\) :</p>
"""
    + figure("domaine-signe-trinome",
             alt="Tableau de signes de x + 2, x − 2 et x² − 4 : x² − 4 est positif avant −2, négatif entre −2 et 2, "
                 "positif après 2, et nul en −2 et en 2.",
             legende=r"\(x^2-4\geq0\iff x\leq-2\) ou \(x\geq2\) : "
                     r"\(D_k=\,]-\infty\,;-2]\,\cup\,[2\,;+\infty[\).")
    + r"""
<p>Quand il y a un <strong>quotient sous la racine</strong>, on fait le tableau de signes du quotient, avec une
double barre sous la valeur interdite. Pour \(m(x)=\sqrt{\dfrac{x+1}{x-2}}\) :</p>
"""
    + figure("domaine-signe-quotient",
             alt="Tableau de signes de x + 1, x − 2 et du quotient : le quotient est positif avant −1, nul en −1, "
                 "négatif entre −1 et 2, double barre en 2, positif après 2.",
             legende=r"\(\dfrac{x+1}{x-2}\geq0\iff x\leq-1\) ou \(x\gt 2\) : "
                     r"\(D_m=\,]-\infty\,;-1]\,\cup\,]2\,;+\infty[\).")
    + a_toi(r"<p>Détermine les domaines de \(p(x)=\sqrt{2x+6}\) et de \(q(x)=\dfrac{1}{\sqrt{2x+6}}\).</p>",
            r"<p>\(2x+6\geq0\iff x\geq-3\) : \(D_p=[-3\,;+\infty[\). Pour \(q\), la racine est au dénominateur : "
            r"\(2x+6\gt 0\), donc \(D_q=\,]-3\,;+\infty[\). Un seul crochet change.</p>")
    + famille(4, "Les fonctions avec une valeur absolue",
              r"Une fonction dont l'expression contient \(|u(x)|\).",
              r"La valeur absolue ne crée <strong>aucune condition</strong> : \(|u(x)|\) existe dès que "
              r"\(u(x)\) existe. Les conditions viennent seulement des dénominateurs et des racines qui "
              r"l'entourent.",
              exemple(r"<p>\(f(x)=\dfrac{|x-2|}{x+1}\) existe ssi \(x+1\neq0\). <u>\(D_f=\R\setminus\{-1\}\).</u></p>"
                      r"<p>\(g(x)=\sqrt{|x|-1}\) existe ssi \(|x|\geq1\iff x\leq-1\) ou \(x\geq1\). "
                      r"<u>\(D_g=\,]-\infty\,;-1]\,\cup\,[1\,;+\infty[\).</u></p>"))
    + a_toi(r"<p>Détermine les domaines de \(p(x)=\dfrac{1}{|x-3|}\) et de \(q(x)=\sqrt{|x-3|}\).</p>",
            r"<p>\(|x-3|=0\iff x=3\) : \(D_p=\R\setminus\{3\}\). Et \(|x-3|\geq0\) pour tout \(x\) : \(D_q=\R\).</p>")
    + famille(5, "Les fonctions trigonométriques",
              r"Les fonctions \(\sin\), \(\cos\), \(\tan\) et celles qu'on construit avec elles.",
              r"\(\sin x\) et \(\cos x\) existent pour tout \(x\). \(\tan x=\dfrac{\sin x}{\cos x}\) existe si et "
              r"seulement si \(\cos x\neq0\), c'est-à-dire \(x\neq\dfrac{\pi}{2}+k\pi\) (\(k\) entier relatif).",
              "")
    + figure("domaine-cercle-tan",
             alt="Cercle trigonométrique : le cosinus est nul aux points du haut et du bas (x = π/2 et x = −π/2), "
                 "le sinus est nul aux points de droite et de gauche (x = 0 et x = π).",
             legende=r"\(\cos x=0\iff x=\dfrac{\pi}{2}+k\pi\) ; \(\sin x=0\iff x=k\pi\).")
    + exemple(r"<p>\(f(x)=\dfrac{1}{\sin x}\) existe ssi \(\sin x\neq0\iff x\neq k\pi\). "
              r"<u>\(D_f=\R\setminus\{k\pi,\ k\in\mathbb{Z}\}\).</u></p>"
              r"<p>\(g(x)=\tan(2x)\) existe ssi \(2x\neq\dfrac{\pi}{2}+k\pi\iff x\neq\dfrac{\pi}{4}+k\dfrac{\pi}{2}\). "
              r"<u>\(D_g=\R\setminus\left\{\dfrac{\pi}{4}+k\dfrac{\pi}{2},\ k\in\mathbb{Z}\right\}\).</u></p>")
    + a_toi(r"<p>Détermine le domaine de \(p(x)=\sqrt{1+\cos x}\).</p>",
            r"<p>\(\cos x\geq-1\) pour tout \(x\), donc \(1+\cos x\geq0\) toujours. \(D_p=\R\).</p>")
    + famille(6, "Les sommes, produits et quotients de fonctions",
              r"Une expression qui réunit plusieurs des familles précédentes.",
              r"On écrit <strong>toutes</strong> les conditions, et on garde les \(x\) qui les vérifient "
              r"<strong>en même temps</strong>.",
              exemple(r"<p>\(f(x)=\sqrt{x+1}+\dfrac{1}{x-2}\) existe ssi \(x+1\geq0\) et \(x-2\neq0\), "
                      r"c'est-à-dire \(x\geq-1\) et \(x\neq2\).</p>"
                      r"<p><u>\(D_f=[-1\,;2[\,\cup\,]2\,;+\infty[\).</u></p>"
                      r"<p>\(g(x)=\sqrt{x-1}+\sqrt{5-x}\) existe ssi \(x-1\geq0\) et \(5-x\geq0\), "
                      r"c'est-à-dire \(1\leq x\leq5\). <u>\(D_g=[1\,;5]\).</u></p>"))
    + a_toi(r"<p>Détermine le domaine de \(p(x)=\sqrt{x-3}+\sqrt{1-x}\).</p>",
            r"<p>Il faut \(x\geq3\) et \(x\leq1\) en même temps : aucun réel ne convient. \(D_p=\varnothing\) : "
            r"cette fonction n'existe nulle part. Écrire les deux conditions évite de l'étudier pour rien.</p>")
    + famille(7, "Les fonctions définies par morceaux",
              r"Une fonction qui change de formule selon l'intervalle où se trouve \(x\). C'est la forme la plus "
              r"fréquente au bac.",
              r"On teste chaque formule <strong>seulement sur son intervalle</strong>. Une valeur interdite qui "
              r"tombe en dehors de l'intervalle de sa formule ne compte pas.",
              exemple(r"\[f(x)=\begin{cases}\dfrac{1}{x-3}&\text{si }x\lt 1\\[6pt]\sqrt{x}&\text{si }x\geq1\end{cases}\]"
                      r"<p>Pour \(x\lt 1\) : \(\dfrac{1}{x-3}\) pose problème en \(3\), mais \(3\) n'est pas dans "
                      r"\(]-\infty\,;1[\). Pour \(x\geq1\) : \(\sqrt{x}\) existe.</p><p><u>\(D_f=\R\).</u></p>"))
    + retenir("Le tableau à connaître par cœur", r"""<div class="table-wrap"><table>
<thead><tr><th>La famille</th><th>\(f(x)\) existe si et seulement si…</th></tr></thead>
<tbody>
<tr><td>Polynôme</td><td>toujours : \(D_f=\R\)</td></tr>
<tr><td>Rationnelle \(\dfrac{P(x)}{Q(x)}\)</td><td>\(Q(x)\neq0\)</td></tr>
<tr><td>Irrationnelle \(\sqrt{u(x)}\)</td><td>\(u(x)\geq0\)</td></tr>
<tr><td>Racine au dénominateur \(\dfrac{1}{\sqrt{u(x)}}\)</td><td>\(u(x)\gt 0\)</td></tr>
<tr><td>Valeur absolue \(|u(x)|\)</td><td>aucune condition de plus</td></tr>
<tr><td>\(\sin x\), \(\cos x\)</td><td>toujours</td></tr>
<tr><td>\(\tan x\)</td><td>\(x\neq\dfrac{\pi}{2}+k\pi\)</td></tr>
<tr><td>Somme, produit, quotient</td><td>toutes les conditions en même temps</td></tr>
<tr><td>Par morceaux</td><td>chaque formule sur son intervalle</td></tr>
</tbody></table></div>""")
    + r"""
<h4>Ce que le domaine annonce</h4>
<p>Prenons \(f(x)=\dfrac{\sqrt{x^2-4}}{x-3}\), de domaine
\(D_f=\,]-\infty\,;-2]\cup[2\,;3[\,\cup\,]3\,;+\infty[\) (il est calculé dans « Calculer »). Regarde la courbe :
elle n'existe pas au-dessus de \(]-2\,;2[\), et elle « s'envole » de part et d'autre de \(x=3\).</p>
"""
    + figure("domaine-courbe",
             alt="Courbe de f(x) = racine de (x² − 4) divisée par (x − 3) : rien entre −2 et 2 (zone rouge), "
                 "une asymptote verticale en pointillés en x = 3, et deux points sur l'axe en −2 et en 2.",
             legende=r"La courbe de \(f\) : aucune partie au-dessus de la zone rouge \(]-2\,;2[\), une coupure "
                     r"en \(x=3\), et deux extrémités fermées en \((-2\,;0)\) et \((2\,;0)\).")
    + r"""
<p>Chaque borne de \(D_f\) te donne le travail de la question suivante :</p>
<ul>
<li><strong>Borne ouverte</strong> (\(-\infty\), \(3\), \(+\infty\)) : on calcule une <strong>limite</strong>.
En \(3\), il en faut deux : à gauche et à droite.</li>
<li><strong>Borne fermée</strong> (\(-2\) et \(2\)) : \(f\) y est définie, on calcule simplement
l'<strong>image</strong> : \(f(-2)=0\) et \(f(2)=0\).</li>
</ul>
""",

    # 2. Démontrer : d'où viennent les conditions
    r"""<p>Les conditions du tableau ne s'inventent pas : chacune vient d'une des deux opérations interdites.
Refais chaque raisonnement sur ta feuille.</p>
"""
    + demo(r"""<p><strong>Pourquoi \(u(x)\gt 0\) pour \(\dfrac{1}{\sqrt{u(x)}}\) ?</strong></p>
<p>Il faut deux choses en même temps : la racine existe, donc \(u(x)\geq0\) ; et le dénominateur n'est pas nul,
donc \(\sqrt{u(x)}\neq0\), c'est-à-dire \(u(x)\neq0\). Ensemble : \(u(x)\gt 0\).</p>
<p><strong>Pourquoi \(x\neq\dfrac{\pi}{2}+k\pi\) pour \(\tan x\) ?</strong></p>
<p>\(\tan x=\dfrac{\sin x}{\cos x}\) : on ne divise pas par zéro, donc \(\cos x\neq0\). Or \(\cos x=0\) pour
\(x=\dfrac{\pi}{2}\), \(x=-\dfrac{\pi}{2}\), \(x=\dfrac{3\pi}{2}\)… c'est-à-dire \(x=\dfrac{\pi}{2}+k\pi\).</p>
<p><strong>Pourquoi la valeur absolue ne crée-t-elle aucune condition ?</strong></p>
<p>\(|u|\) vaut \(u\) si \(u\geq0\) et \(-u\) si \(u\lt 0\) : dans les deux cas, on sait la calculer. Il n'y a ni
division, ni racine.</p>""",
           label="D'où viennent les conditions")
    + r"""
<p><strong>Le piège classique.</strong> \(\sqrt{\dfrac{u}{v}}\) et \(\dfrac{\sqrt u}{\sqrt v}\) se ressemblent,
mais n'ont pas le même domaine.</p>
"""
    + a_toi(r"<p>Avec \(u(x)=x+1\) et \(v(x)=x-2\), prends \(x=-3\). Calcule \(\sqrt{\dfrac{u(-3)}{v(-3)}}\), puis "
            r"dis si \(\dfrac{\sqrt{u(-3)}}{\sqrt{v(-3)}}\) existe.</p>",
            r"<p>\(\dfrac{u(-3)}{v(-3)}=\dfrac{-2}{-5}=\dfrac25\geq0\) : \(\sqrt{\dfrac25}\) existe. Mais "
            r"\(\sqrt{u(-3)}=\sqrt{-2}\) n'existe pas : le second quotient n'existe pas. Dans le premier, \(u\) et "
            r"\(v\) peuvent être <strong>négatifs tous les deux</strong> ; dans le second, chacun doit être "
            r"positif. Ainsi \(\sqrt{\dfrac{x+1}{x-2}}\) a pour domaine \(]-\infty\,;-1]\,\cup\,]2\,;+\infty[\), et "
            r"\(\dfrac{\sqrt{x+1}}{\sqrt{x-2}}\) seulement \(]2\,;+\infty[\).</p>"),

    # 3. Calculer : la méthode, puis l'exemple rédigé
    methode("Déterminer le domaine", [
        r"<strong>Reconnaître la famille</strong> : y a-t-il un dénominateur ? une racine ? une tangente ? "
        r"plusieurs formules ?",
        r"Écrire la phrase : « \(f(x)\) existe si et seulement si … » avec <strong>toutes</strong> les conditions.",
        r"Résoudre chaque condition. Pour un trinôme ou un quotient, faire un <strong>tableau de signes</strong> : "
        r"on ne « résout » pas \(x^2\geq4\) en écrivant \(x\geq2\).",
        r"Garder les \(x\) qui vérifient toutes les conditions en même temps.",
        r"Conclure avec des <strong>intervalles</strong> : « \(D_f=\ldots\) », pas seulement « \(x\neq3\) ».",
    ])
    + r"""
<h4>Exemple rédigé</h4>
<p>Déterminer le domaine de \(f(x)=\dfrac{\sqrt{x^2-4}}{x-3}\). C'est un quotient dont le numérateur est
irrationnel : deux conditions.</p>
"""
    + copie(r"""<p>\(f(x)\) existe si et seulement si \(x^2-4\geq0\) et \(x-3\neq0\).</p>
<p>\(x^2-4=(x+2)(x-2)\). D'après le tableau de signes, \(x^2-4\geq0\iff x\leq-2\) ou \(x\geq2\).</p>
<p>\(x-3\neq0\iff x\neq3\).</p>
<p><u>Donc \(D_f=\,]-\infty\,;-2]\cup[2\,;3[\,\cup\,]3\,;+\infty[\).</u></p>""")
    + examen(r"<p>Le correcteur attend la phrase « \(f(x)\) existe si et seulement si … », puis la conclusion en "
             r"intervalles. Une réponse juste sans la condition écrite ne rapporte pas tous les points.</p>")
    + a_toi(r"<p>Détermine le domaine de \(h(x)=\dfrac{x+1}{\sqrt{9-x^2}}\).</p>",
            r"<p>\(h(x)\) existe ssi \(9-x^2\gt 0\) (la racine est au dénominateur : inégalité stricte). "
            r"\(9-x^2=(3-x)(3+x)\) est du signe de \(-1\) à l'extérieur des racines, donc positif entre elles : "
            r"\(9-x^2\gt 0\iff -3\lt x\lt 3\). <u>Donc \(D_h=\,]-3\,;3[\).</u></p>"),

    # 4. S'exercer : un exercice par famille, puis le sujet fil rouge
    exercice(1, "★",
             r"<p><strong>Polynômes et fonctions rationnelles.</strong> Détermine le domaine de chaque fonction.</p>"
             r"<p>\(f(x)=x^4-3x^2+2\) &nbsp;&nbsp; \(g(x)=\dfrac{3x-1}{2x+6}\) &nbsp;&nbsp; "
             r"\(h(x)=\dfrac{x+5}{x^2-5x+6}\)</p>"
             r"<p>\(k(x)=\dfrac{x}{x^2-4x+4}\) &nbsp;&nbsp; \(m(x)=\dfrac{x^2-1}{x^2+x+1}\)</p>",
             r"<p>Pour une fonction rationnelle, seules comptent les racines du dénominateur. Calcule le "
             r"discriminant : un trinôme peut avoir deux racines, une seule, ou aucune.</p>",
             r"""<p>\(f\) est un polynôme : <u>\(D_f=\R\).</u></p>
<p>\(g(x)\) existe ssi \(2x+6\neq0\iff x\neq-3\). <u>\(D_g=\R\setminus\{-3\}\).</u></p>
<p>\(h(x)\) existe ssi \(x^2-5x+6\neq0\). \(\Delta=1\gt 0\) : deux racines, \(2\) et \(3\). <u>\(D_h=\R\setminus\{2\,;3\}\).</u></p>
<p>\(k(x)\) existe ssi \(x^2-4x+4\neq0\). \(\Delta=0\) : une seule racine, \(2\) (car \(x^2-4x+4=(x-2)^2\)).
<u>\(D_k=\R\setminus\{2\}\).</u></p>
<p>\(m(x)\) existe ssi \(x^2+x+1\neq0\). \(\Delta=-3\lt 0\) : aucune racine. <u>\(D_m=\R\).</u></p>""",
             r"<p>Les trois cas du discriminant donnent trois domaines différents : deux valeurs interdites, une "
             r"seule, ou aucune.</p>")
    + exercice(2, "★★",
             r"<p><strong>Fonctions irrationnelles.</strong> Détermine le domaine de chaque fonction.</p>"
             r"<p>\(f(x)=\sqrt{4-2x}\) &nbsp;&nbsp; \(g(x)=\sqrt{-x^2+x+2}\) &nbsp;&nbsp; "
             r"\(h(x)=\dfrac{x}{\sqrt{x^2-1}}\) &nbsp;&nbsp; \(k(x)=\sqrt{\dfrac{2-x}{x+3}}\)</p>",
             r"<p>Pour \(g\) : signe du trinôme, en regardant le signe de \(a\). Pour \(h\) : la racine est au dénominateur. Pour \(k\) : tableau de "
             r"signes du quotient, avec une double barre.</p>",
             r"""<p>\(f(x)\) existe ssi \(4-2x\geq0\iff x\leq2\). <u>\(D_f=\,]-\infty\,;2]\).</u></p>
<p>\(g(x)\) existe ssi \(-x^2+x+2\geq0\). \(\Delta=9\), les racines sont \(-1\) et \(2\). Ici \(a=-1\lt 0\) : le
trinôme est négatif à l'extérieur des racines, donc positif <strong>entre</strong> elles.
<u>\(D_g=[-1\,;2]\).</u></p>
<p>\(h(x)\) existe ssi \(x^2-1\gt 0\iff x\lt -1\) ou \(x\gt 1\). <u>\(D_h=\,]-\infty\,;-1[\,\cup\,]1\,;+\infty[\).</u></p>
<p>\(k(x)\) existe ssi \(x\neq-3\) et \(\dfrac{2-x}{x+3}\geq0\).</p>"""
             + figure("domaine-signe-quotient2",
                      alt="Tableau de signes de 2 − x, x + 3 et du quotient : le quotient est négatif avant −3, "
                          "double barre en −3, positif entre −3 et 2, nul en 2, négatif après 2.",
                      legende=r"Le signe de \(\dfrac{2-x}{x+3}\).")
             + r"<p>Le quotient est positif ou nul pour \(-3\lt x\leq2\). <u>\(D_k=\,]-3\,;2]\).</u></p>",
             r"<p>Dans \(D_k\), le crochet est ouvert en \(-3\) (valeur interdite) et fermé en \(2\) (le quotient "
             r"y vaut \(0\), et \(\sqrt0\) existe).</p>")
    + exercice(3, "★★",
             r"<p><strong>Valeur absolue et fonctions trigonométriques.</strong> Détermine le domaine de chaque "
             r"fonction.</p>"
             r"<p>\(f(x)=\dfrac{x+1}{|x|-2}\) &nbsp;&nbsp; \(g(x)=\sqrt{4-|x|}\) &nbsp;&nbsp; "
             r"\(h(x)=\dfrac{1}{2\cos x-1}\) &nbsp;&nbsp; \(k(x)=\tan\left(x-\dfrac{\pi}{4}\right)\)</p>",
             r"<p>\(|x|=2\) a deux solutions. \(\cos x=\dfrac12\) : pense à \(\dfrac{\pi}{3}\) et à "
             r"\(-\dfrac{\pi}{3}\).</p>",
             r"""<p>\(f(x)\) existe ssi \(|x|-2\neq0\iff x\neq2\) et \(x\neq-2\). <u>\(D_f=\R\setminus\{-2\,;2\}\).</u></p>
<p>\(g(x)\) existe ssi \(4-|x|\geq0\iff |x|\leq4\iff -4\leq x\leq4\). <u>\(D_g=[-4\,;4]\).</u></p>
<p>\(h(x)\) existe ssi \(\cos x\neq\dfrac12\), c'est-à-dire \(x\neq\dfrac{\pi}{3}+2k\pi\) et
\(x\neq-\dfrac{\pi}{3}+2k\pi\). <u>\(D_h=\R\setminus\left\{\dfrac{\pi}{3}+2k\pi\ ;\ -\dfrac{\pi}{3}+2k\pi,\ k\in\mathbb{Z}\right\}\).</u></p>
<p>\(k(x)\) existe ssi \(x-\dfrac{\pi}{4}\neq\dfrac{\pi}{2}+k\pi\iff x\neq\dfrac{3\pi}{4}+k\pi\).
<u>\(D_k=\R\setminus\left\{\dfrac{3\pi}{4}+k\pi,\ k\in\mathbb{Z}\right\}\).</u></p>""",
             r"<p>Pour une fonction trigonométrique, le domaine s'écrit avec « \(k\in\mathbb{Z}\) » : il y a une "
             r"infinité de valeurs interdites.</p>")
    + exercice(4, "★★",
             r"<p><strong>Somme de fonctions et fonction par morceaux.</strong> Détermine le domaine de chaque "
             r"fonction.</p>"
             r"<p>\(f(x)=\sqrt{x+2}-\dfrac{1}{x^2-1}\)</p>"
             r"\[g(x)=\begin{cases}\dfrac{1}{x+2}&\text{si }x\lt 0\\[6pt]\sqrt{x-1}&\text{si }x\geq0\end{cases}\]",
             r"<p>Pour \(f\) : toutes les conditions en même temps. Pour \(g\) : teste chaque formule "
             r"<strong>seulement</strong> sur son intervalle.</p>",
             r"""<p>\(f(x)\) existe ssi \(x+2\geq0\) et \(x^2-1\neq0\), c'est-à-dire \(x\geq-2\), \(x\neq-1\) et
\(x\neq1\). <u>\(D_f=[-2\,;-1[\,\cup\,]-1\,;1[\,\cup\,]1\,;+\infty[\).</u></p>
<p>Pour \(x\lt 0\) : \(\dfrac{1}{x+2}\) existe ssi \(x\neq-2\).</p>
<p>Pour \(x\geq0\) : \(\sqrt{x-1}\) existe ssi \(x\geq1\). Sur \([0\,;1[\), \(g\) n'est donc pas définie.</p>
<p><u>\(D_g=\,]-\infty\,;-2[\,\cup\,]-2\,;0[\,\cup\,[1\,;+\infty[\).</u></p>""",
             r"<p>Un domaine peut avoir un « trou » au milieu : ici \([0\,;1[\).</p>")
    + exercice(5, "★★★",
             r"<p><strong>Le sujet fil rouge.</strong> On considère la fonction du défi :</p>"
             r"\[f(x)=\begin{cases} \sqrt{x^2-2x}-x & \text{si } x\leq 0\\[4pt] \dfrac{x^3+x^2}{x^2-4} & "
             r"\text{si } x\gt 0\end{cases}\]"
             r"<p>a) Montre que \(f(x)\) existe pour tout \(x\leq0\).</p>"
             r"<p>b) Détermine \(D_f\), puis la liste des limites à calculer aux bornes.</p>",
             r"<p>Pour \(x\leq0\), écris \(x^2-2x\) sous forme d'un produit et cherche le signe de chaque facteur. "
             r"Pour \(x\gt 0\), une seule des deux racines de \(x^2-4\) est concernée.</p>",
             r"""<p>a) \(x^2-2x=x(x-2)\). Si \(x\leq0\), alors \(x\leq0\) et \(x-2\lt 0\) : le produit \(x(x-2)\) est
positif ou nul.</p>
<p>La racine existe : \(f(x)\) existe pour tout \(x\leq0\).</p>
<p>b) Pour \(x\gt 0\) : \(f(x)\) existe ssi \(x^2-4\neq0\), c'est-à-dire \(x\neq2\) et \(x\neq-2\) ;
seul \(x=2\) est dans \(]0\,;+\infty[\).</p>
<p><u>Donc \(D_f=\,]-\infty\,;2[\,\cup\,]2\,;+\infty[\).</u></p>
<p>Limites à calculer : en \(-\infty\), en \(2\) à gauche et à droite, en \(+\infty\).</p>""",
             r"<p>En \(0\), les deux formules se rejoignent : \(f(0)=0\) (première formule). Ce point de "
             r"raccordement reviendra avec la continuité et la dérivabilité.</p>"),


    # Test de sortie : une question par famille
    qcm("sortie", [
        (r"Le domaine de \(g(x)=\dfrac{x}{x^2+1}\) est :",
         [r"\(\R\)", r"\(\R\setminus\{-1\,;1\}\)", r"\(]-1\,;1[\)"], 0,
         r"\(x^2+1\geq1\gt 0\) : le dénominateur ne s'annule jamais."),
        (r"Le domaine de \(f(x)=\sqrt{5-x}\) est :",
         [r"\([5\,;+\infty[\)", r"\(]-\infty\,;5]\)", r"\(]-\infty\,;5[\)"], 1,
         r"\(5-x\geq0\iff x\leq5\), et \(5\) est permis car \(\sqrt0=0\)."),
        (r"Le domaine de \(h(x)=\dfrac{1}{\sqrt{x-1}}\) est :",
         [r"\([1\,;+\infty[\)", r"\(\R\setminus\{1\}\)", r"\(]1\,;+\infty[\)"], 2,
         r"Racine au dénominateur : \(x-1\gt 0\), inégalité stricte."),
        (r"Le domaine de \(k(x)=\dfrac{|x|}{x-4}\) est :",
         [r"\([0\,;4[\,\cup\,]4\,;+\infty[\)", r"\(\R\setminus\{4\}\)", r"\(\R\)"], 1,
         r"La valeur absolue ne crée aucune condition ; seul le dénominateur compte : \(x\neq4\)."),
        (r"\(\tan x\) existe si et seulement si :",
         [r"\(x\neq k\pi\)", r"\(x\neq\dfrac{\pi}{2}+2k\pi\)", r"\(x\neq\dfrac{\pi}{2}+k\pi\)"], 2,
         r"\(\tan x=\dfrac{\sin x}{\cos x}\) et \(\cos x=0\iff x=\dfrac{\pi}{2}+k\pi\)."),
        (r"Avec \(D_f=\,]-\infty\,;-2]\cup[2\,;3[\,\cup\,]3\,;+\infty[\), combien de limites faut-il calculer ?",
         [r"\(3\)", r"\(6\)", r"\(4\)"], 2,
         r"En \(-\infty\), en \(3\) à gauche, en \(3\) à droite et en \(+\infty\). En \(-2\) et \(2\) "
         r"(bornes fermées), on donne l'image."),
    ]),

    a_retenir([
        r"Deux opérations interdites : diviser par zéro, prendre la racine d'un nombre négatif.",
        r"On reconnaît d'abord la famille : polynôme, rationnelle, irrationnelle, valeur absolue, "
        r"trigonométrique, somme ou quotient, par morceaux.",
        r"On écrit toujours « \(f(x)\) existe si et seulement si … » avec toutes les conditions.",
        r"Racine : \(u\geq0\) ; racine au dénominateur : \(u\gt 0\) ; quotient : dénominateur \(\neq0\) ; "
        r"tangente : \(x\neq\dfrac{\pi}{2}+k\pi\).",
        r"Borne ouverte de \(D_f\) : une limite. Borne fermée : une image.",
    ]),
)
