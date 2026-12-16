"""Partie 2 · Domaine et limites, au nouveau format (quatre temps, figures TikZ fixes, sans graphique à curseur).

Étape pilote : « domaine ». Les autres étapes de la partie restent dans contenu/etapes/<clé>.html jusqu'à leur
réécriture ; une clé ne peut être écrite qu'à un seul endroit (supprimer le .html quand l'étape passe ici).
"""
from moteur.blocs import a_retenir, a_toi, demo, etape, examen, exercice, methode, qcm, retenir

from _figures import figure

CORPS = {}


def copie(corps, label="Sur la copie"):
    """La rédaction attendue, écrite « à la main » comme sur une copie."""
    return '<div class="copie"><p class="lab">%s</p>%s</div>' % (label, corps)


# ---------------------------------------------------------------------------------------------------------------
# Étape « domaine » : Le domaine de définition
# ---------------------------------------------------------------------------------------------------------------
CORPS["domaine"] = etape(
    # Test d'entrée : les deux outils dont l'étape a besoin (signe d'un trinôme, condition d'une racine)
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
    ]),

    # 1. Comprendre
    r"""<p>Le <strong>domaine de définition</strong> \(D_f\) est l'ensemble des réels \(x\) pour lesquels on peut
calculer \(f(x)\). Au bac, c'est presque toujours la <strong>première question</strong>, et tout le reste en
dépend : les limites se calculent aux bornes de \(D_f\), les variations s'étudient sur \(D_f\).</p>
"""
    + retenir("À connaître par cœur", r"""<div class="table-wrap"><table>
<thead><tr><th>La fonction</th><th>\(f(x)\) existe si et seulement si…</th></tr></thead>
<tbody>
<tr><td>Polynôme</td><td>toujours : \(D_f=\R\)</td></tr>
<tr><td>Rationnelle \(\dfrac{P(x)}{Q(x)}\)</td><td>\(Q(x)\neq0\)</td></tr>
<tr><td>\(\sqrt{u(x)}\)</td><td>\(u(x)\geq0\)</td></tr>
<tr><td>\(\dfrac{1}{\sqrt{u(x)}}\)</td><td>\(u(x)\gt 0\)</td></tr>
<tr><td>\(\sin x\), \(\cos x\)</td><td>toujours</td></tr>
<tr><td>\(\tan x\)</td><td>\(\cos x\neq0\), c'est-à-dire \(x\neq\dfrac{\pi}{2}+k\pi\) (\(k\) entier)</td></tr>
<tr><td>Fonction définie par morceaux</td><td>chaque formule existe <strong>sur son intervalle</strong></td></tr>
</tbody></table></div>
<p>Quand plusieurs conditions apparaissent, elles doivent être vraies <strong>en même temps</strong>.</p>""")
    + r"""
<h4>Ce que le domaine annonce</h4>
<p>Prenons \(f(x)=\dfrac{\sqrt{x^2-4}}{x-3}\). On trouvera plus bas que
\(D_f=\,]-\infty\,;-2]\cup[2\,;3[\,\cup\,]3\,;+\infty[\). Regarde la courbe : elle n'existe pas au-dessus de
\(]-2\,;2[\), et elle « s'envole » de part et d'autre de \(x=3\).</p>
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

    # 2. Démontrer : comprendre d'où viennent les conditions, pour ne plus les apprendre par erreur
    r"""<p>Les conditions du tableau ne s'inventent pas : chacune vient d'une opération interdite. Refais chaque
raisonnement sur ta feuille.</p>
"""
    + demo(r"""<p><strong>Pourquoi \(u(x)\gt 0\) pour \(\dfrac{1}{\sqrt{u(x)}}\) ?</strong></p>
<p>Il faut deux choses en même temps : la racine existe, donc \(u(x)\geq0\) ; et le dénominateur n'est pas nul,
donc \(\sqrt{u(x)}\neq0\), c'est-à-dire \(u(x)\neq0\). Ensemble : \(u(x)\gt 0\).</p>
<p><strong>Pourquoi \(x\neq\dfrac{\pi}{2}+k\pi\) pour \(\tan x\) ?</strong></p>
<p>\(\tan x=\dfrac{\sin x}{\cos x}\) : on ne divise pas par zéro, donc \(\cos x\neq0\). Or \(\cos x=0\) pour
\(x=\dfrac{\pi}{2}\), \(x=-\dfrac{\pi}{2}\), \(x=\dfrac{3\pi}{2}\)… c'est-à-dire \(x=\dfrac{\pi}{2}+k\pi\).</p>""",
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
            r"positif.</p>"),

    # 3. Calculer : la méthode, puis l'exemple rédigé
    methode("Déterminer le domaine", [
        r"Écrire la phrase : « \(f(x)\) existe si et seulement si … » avec <strong>toutes</strong> les conditions.",
        r"Résoudre chaque condition. Pour un trinôme, faire un <strong>tableau de signes</strong> : on ne "
        r"« résout » pas \(x^2\geq4\) en écrivant \(x\geq2\).",
        r"Garder les \(x\) qui vérifient toutes les conditions en même temps.",
        r"Conclure avec des <strong>intervalles</strong> : « \(D_f=\ldots\) », pas seulement « \(x\neq3\) ».",
    ])
    + r"""
<h4>Exemple rédigé</h4>
<p>Déterminer le domaine de \(f(x)=\dfrac{\sqrt{x^2-4}}{x-3}\).</p>
"""
    + figure("domaine-signe-trinome",
             alt="Tableau de signes de x + 2, x − 2 et x² − 4 : x² − 4 est positif avant −2, négatif entre −2 et 2, "
                 "positif après 2, et nul en −2 et en 2.",
             legende=r"Le signe de \(x^2-4=(x+2)(x-2)\) : positif à l'extérieur des racines.")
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

    # 4. S'exercer
    exercice(1, "★",
             r"<p>Détermine le domaine de définition de chaque fonction.</p>"
             r"<p>\(f(x)=\dfrac{2x+1}{x^2-x-2}\) &nbsp;&nbsp; \(g(x)=\sqrt{3-x}\) &nbsp;&nbsp; "
             r"\(h(x)=\dfrac{x}{\sqrt{x^2-1}}\)</p>",
             r"<p>Pour \(f\), cherche les racines du dénominateur. Pour \(h\), la racine est au dénominateur.</p>",
             r"""<p>\(f(x)\) existe ssi \(x^2-x-2\neq0\). \(\Delta=9\), les racines sont \(-1\) et \(2\).</p>
<p><u>Donc \(D_f=\,]-\infty\,;-1[\,\cup\,]-1\,;2[\,\cup\,]2\,;+\infty[\).</u></p>
<p>\(g(x)\) existe ssi \(3-x\geq0\iff x\leq3\). <u>Donc \(D_g=\,]-\infty\,;3]\).</u></p>
<p>\(h(x)\) existe ssi \(x^2-1\gt 0\iff x\lt -1\) ou \(x\gt 1\). <u>Donc \(D_h=\,]-\infty\,;-1[\,\cup\,]1\,;+\infty[\).</u></p>""",
             r"<p>Pour \(h\), l'inégalité est stricte : la racine est au dénominateur, elle ne doit pas être nulle.</p>")
    + exercice(2, "★★",
             r"<p>Compare les domaines de \(f(x)=\sqrt{\dfrac{x+1}{x-2}}\) et de \(k(x)=\dfrac{\sqrt{x+1}}{\sqrt{x-2}}\).</p>",
             r"<p>Pour \(f\), fais le tableau de signes du quotient \(\dfrac{x+1}{x-2}\), avec une double barre en "
             r"\(2\).</p>",
             figure("domaine-signe-quotient",
                    alt="Tableau de signes de x + 1, x − 2 et du quotient : le quotient est positif avant −1, nul en −1, "
                        "négatif entre −1 et 2, double barre en 2, positif après 2.",
                    legende=r"Le signe de \(\dfrac{x+1}{x-2}\) : la double barre marque la valeur interdite \(2\).")
             + r"""<p>\(f(x)\) existe ssi \(x\neq2\) et \(\dfrac{x+1}{x-2}\geq0\). D'après le tableau, le quotient
est positif ou nul pour \(x\leq-1\) ou \(x\gt 2\).</p>
<p><u>Donc \(D_f=\,]-\infty\,;-1]\,\cup\,]2\,;+\infty[\).</u></p>
<p>\(k(x)\) existe ssi \(x+1\geq0\) et \(x-2\gt 0\), c'est-à-dire \(x\geq-1\) et \(x\gt 2\), soit \(x\gt 2\).</p>
<p><u>Donc \(D_k=\,]2\,;+\infty[\).</u></p>""",
             r"<p>Par exemple \(f(-3)=\sqrt{\frac25}\) existe, mais \(k(-3)\) n'existe pas.</p>")
    + exercice(3, "★★",
             r"<p>Détermine le domaine de définition de la fonction \(g\) définie par morceaux :</p>"
             r"\[g(x)=\begin{cases}\dfrac{1}{x+2}&\text{si }x\lt 0\\[6pt]\sqrt{x-1}&\text{si }x\geq0\end{cases}\]",
             r"<p>Teste chaque formule <strong>seulement</strong> sur son intervalle.</p>",
             r"""<p>Pour \(x\lt 0\) : \(\dfrac{1}{x+2}\) existe ssi \(x\neq-2\).</p>
<p>Pour \(x\geq0\) : \(\sqrt{x-1}\) existe ssi \(x\geq1\). Sur \([0\,;1[\), \(g\) n'est donc pas définie.</p>
<p><u>Donc \(D_g=\,]-\infty\,;-2[\,\cup\,]-2\,;0[\,\cup\,[1\,;+\infty[\).</u></p>""",
             r"<p>Un domaine peut avoir un « trou » au milieu : ici \([0\,;1[\).</p>")
    + exercice(4, "★★★",
             r"<p><strong>Le sujet fil rouge.</strong> On considère la fonction du défi :</p>"
             r"\[f(x)=\begin{cases} x-2+\sqrt{x^2+4|x|} & \text{si } x\leq 0\\[4pt] \dfrac{x^3+2}{x^2-1} & "
             r"\text{si } x\gt 0\end{cases}\]"
             r"<p>a) Montre que \(f(x)\) existe pour tout \(x\leq0\).</p>"
             r"<p>b) Détermine \(D_f\), puis la liste des limites à calculer et des images à donner aux bornes.</p>",
             r"<p>Pour \(x\leq0\), \(|x|=-x\) : écris \(x^2+4|x|\) sous forme d'un produit. Pour \(x\gt 0\), "
             r"une seule des deux racines de \(x^2-1\) est concernée.</p>",
             r"""<p>a) Pour \(x\leq0\), \(|x|=-x\), donc \(x^2+4|x|=x^2-4x=x(x-4)\).</p>
<p>Si \(x\leq0\), alors \(x\leq0\) et \(x-4\lt 0\) : le produit \(x(x-4)\) est positif ou nul.</p>
<p>La racine existe : \(f(x)\) existe pour tout \(x\leq0\).</p>
<p>b) Pour \(x\gt 0\) : \(f(x)\) existe ssi \(x^2-1\neq0\), c'est-à-dire \(x\neq1\) et \(x\neq-1\) ;
seul \(x=1\) est dans \(]0\,;+\infty[\).</p>
<p><u>Donc \(D_f=\,]-\infty\,;1[\,\cup\,]1\,;+\infty[\).</u></p>
<p>Limites à calculer : en \(-\infty\), en \(1\) à gauche et à droite, en \(+\infty\).</p>""",
             r"<p>En \(0\), les deux formules se rejoignent : \(f(0)=-2\) (première formule). Ce point de "
             r"raccordement reviendra avec la continuité et la dérivabilité.</p>"),

    # Test de sortie
    qcm("sortie", [
        (r"Le domaine de \(f(x)=\sqrt{5-x}\) est :",
         [r"\([5\,;+\infty[\)", r"\(]-\infty\,;5]\)", r"\(]-\infty\,;5[\)"], 1,
         r"\(5-x\geq0\iff x\leq5\), et \(5\) est permis car \(\sqrt0=0\)."),
        (r"Le domaine de \(g(x)=\dfrac{x}{x^2+1}\) est :",
         [r"\(\R\)", r"\(\R\setminus\{-1\,;1\}\)", r"\(]-1\,;1[\)"], 0,
         r"\(x^2+1\geq1\gt 0\) : le dénominateur ne s'annule jamais."),
        (r"Le domaine de \(h(x)=\dfrac{1}{\sqrt{x-1}}\) est :",
         [r"\([1\,;+\infty[\)", r"\(\R\setminus\{1\}\)", r"\(]1\,;+\infty[\)"], 2,
         r"Racine au dénominateur : \(x-1\gt 0\), inégalité stricte."),
        (r"Avec \(D_f=\,]-\infty\,;-2]\cup[2\,;3[\,\cup\,]3\,;+\infty[\), combien de limites faut-il calculer ?",
         [r"\(3\)", r"\(6\)", r"\(4\)"], 2,
         r"En \(-\infty\), en \(3\) à gauche, en \(3\) à droite et en \(+\infty\). En \(-2\) et \(2\) "
         r"(bornes fermées), on donne l'image."),
    ]),

    a_retenir([
        r"On écrit toujours « \(f(x)\) existe si et seulement si … » avec toutes les conditions.",
        r"Racine : \(u\geq0\) ; racine au dénominateur : \(u\gt 0\) ; quotient : dénominateur \(\neq0\).",
        r"Un trinôme sous une racine se traite avec un tableau de signes.",
        r"Borne ouverte de \(D_f\) : une limite. Borne fermée : une image.",
    ]),
)
