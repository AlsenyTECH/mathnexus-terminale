"""Partie 1 · Les alcools, l'oxydation ménagée, les amines.

Équations et calculs contrôlés par outils/verif_chimie_organique.py. Sources d'inspiration : cours de Wahab Diop (alcools), ses séries TS2
de 2024 à 2026, chimie-tle-s, fascicule du lycée de Bambey Sérère, sujets de bac S2 ; énoncés réécrits.
"""
from moteur.blocs import a_retenir, etape, exercice, qcm, retenir, video

from _fiches import cas, copie, en_plus, guide_court, modele, p, tableau, variante, volet
from _figures import figure
from _molecules import M

CORPS = {}

CORPS["alcools"] = M(etape(
    qcm("entree", [
        (r"Dans une molécule organique, un atome de carbone forme toujours :",
         [r"2 liaisons", r"3 liaisons", r"4 liaisons"], 2,
         r"Quatre, et une double liaison compte pour deux. Vérifie-le chaque fois que tu écris une formule."),
        (r"Le but-1-ène [[CH3-CH2-CH=CH2]] est :",
         [r"un alcane", r"un alcène", r"un alcool"], 1,
         r"Il a une double liaison [[C=C]]. Sa formule brute, \(\mathrm{C_4H_8}\), est du type \(\mathrm{C_nH_{2n}}\)."),
        (r"Combien de moles y a-t-il dans \(14\g\) de but-1-ène (\(M=56\gmol\)) ?",
         [r"\(0{,}25\mol\)", r"\(4\mol\)", r"\(784\mol\)"], 0,
         r"\(n=\dfrac{m}{M}=\dfrac{14}{56}\)."),
    ]),

    # 1. Comprendre
    r"""<h4>Quatre flacons sans étiquette</h4>
<p>Sur une étagère du laboratoire, quatre flacons ont perdu leur étiquette. On sait une seule chose : les quatre liquides ont la même formule brute,
\(\mathrm{C_4H_{10}O}\), et ce sont des alcools. <strong>Qui sont-ils, et comment les fabrique-t-on ?</strong></p>
<p>Dans cette étape, on leur donne un nom et on les fabrique. Dans la suivante, l'oxydation dira lequel est dans chaque flacon.</p>
"""
    + video("chi-alcools.mp4", "Les alcools : reconnaître, nommer, fabriquer, déshydrater", "7 min 40")
    + retenir(corps=r"<p>Un alcool contient un groupe [[OH]] porté par un carbone qui n'a que des liaisons simples. "
              r"Ce carbone s'appelle le <strong>carbone fonctionnel</strong>.</p>"
              r"<p>Alcool saturé à \(n\) carbones :</p>\[\mathrm{C}_n\mathrm{H}_{2n+2}\mathrm{O}\]\[M=14n+18\]"
              r"<p>(en \(\mathrm{g\cdot mol^{-1}}\))</p>", label="Un alcool")
    + r"""<h4>L'essentiel à l'écrit : la classe</h4>
<p>Je mets le doigt sur le carbone qui porte [[OH]], et je compte <strong>les carbones attachés à lui</strong>. Un : primaire. Deux : secondaire. Trois :
tertiaire. C'est tout.</p>
"""
    + figure("alc-quatre",
             alt="Les quatre alcools C4H10O. Butan-1-ol et 2-méthylpropan-1-ol : un carbone voisin, primaires. Butan-2-ol : deux carbones voisins, "
                 "secondaire. 2-méthylpropan-2-ol : trois carbones voisins, tertiaire.",
             legende=r"Les quatre flacons. En jaune, le carbone fonctionnel. En rose, ce que l'on cherche : la classe. "
                     r"Le méthanol [[CH3-OH]], qui n'a aucun carbone voisin, est rangé avec les primaires.")
    + r"""<h4>L'essentiel à l'écrit : le nom</h4>
<p>Trois gestes, toujours dans cet ordre.</p>
<p><strong>1.</strong> La chaîne principale : la plus longue <strong>qui contient le carbone fonctionnel</strong>. Elle donne le début du nom (propan, butan…).</p>
<p><strong>2.</strong> Je la numérote du côté le plus proche de [[OH]], pour que [[OH]] ait le plus petit numéro.</p>
<p><strong>3.</strong> J'écris les branches avec leur numéro, puis la chaîne, puis le numéro de [[OH]] et « ol ».</p>
"""
    + figure("alc-nommer",
             alt="Une chaîne de quatre carbones numérotée depuis le carbone qui porte OH, avec un groupe méthyle en position 2 : le 2-méthylbutan-1-ol.",
             legende="Un alcool à cinq carbones. En rose, les numéros que l'on cherche.")
    + modele("fabriquer un alcool par hydratation d'un alcène",
             figure("alc-hydratation",
                    alt="Le but-1-ène et l'eau. La double liaison s'ouvre, la liaison entre H et OH casse. On obtient surtout le butan-2-ol, "
                        "avec OH sur le carbone 2, et un peu de butan-1-ol.",
                    legende="En orange, la liaison qui casse et le H qui se déplace. En bleu, les liaisons nouvelles.")
             + p(r"<strong>Ce qui casse.</strong> Une des deux liaisons de [[C=C]], et la liaison [[H-OH]] de l'eau. La chaîne de "
                 r"carbones reste entière.",
                 r"<strong>Ce qui part.</strong> Rien : toute la molécule d'eau est ajoutée. C'est une <strong>addition</strong>.",
                 r"<strong>Ce qui se lie.</strong> \(\mathrm H\) se fixe sur un des deux carbones de la double liaison, [[OH]] sur l'autre.")
             + p(r"<strong>Qui va où ?</strong> \(\mathrm H\) préfère le carbone qui a <strong>déjà le plus de H</strong> (règle de Markovnikov). "
                 r"Ici, \(\mathrm{CH_2}\) en a deux et \(\mathrm{CH}\) un seul : \(\mathrm H\) va sur \(\mathrm{CH_2}\), donc [[OH]] va sur \(\mathrm{CH}\). "
                 r"On obtient surtout l'alcool de la classe la plus élevée.")
             + p(r"<strong>Les caractéristiques.</strong> Lente sans catalyseur : la double liaison ne s'ouvre pas toute seule. On ajoute de l'acide sulfurique dilué et on "
                 r"chauffe. Limitée : l'alcool peut reperdre son eau et redonner l'alcène. Le rendement n'atteint donc pas \(100\,\%\).")
             + figure("alc-calcul",
                      alt="Le chemin du calcul : masse d'alcène, divisée par M, donne n ; multipliée par le rendement, donne n prime ; multipliée par M prime, donne m prime.",
                      legende=r"Le chemin du calcul, de gauche à droite. En rose, la masse cherchée."),
             r"Avec \(m=14\g\) de but-1-ène et un rendement \(\eta=80\,\%\) en butan-2-ol, quelle masse \(m'\) de butan-2-ol obtient-on ? "
             r"\(M=56\gmol\) pour l'alcène, \(M'=74\gmol\) pour l'alcool.",
             r"On passe par les moles. L'équation dit : une mole d'alcène donne au mieux une mole d'alcool.",
             r"\[m'=\eta\times\frac{m}{M}\times M'\]",
             r"Multiplier directement la masse d'alcène par le rendement. \(0{,}8\times14=11{,}2\g\) est faux : l'alcool a gagné une molécule d'eau, "
             r"sa masse molaire n'est plus la même. Le rendement compare des <strong>moles</strong> d'alcool, ou des masses du même produit.",
             r"""<p>Équation : \(\mathrm{C_4H_8+H_2O\longrightarrow C_4H_{10}O}\).</p>
<p>Quantité d'alcène : <u>\(n=\dfrac{m}{M}\)</u>.</p>
<p>Si tout réagissait, on aurait \(n\) moles d'alcool. Le rendement est la part réellement obtenue : \(\eta=\dfrac{n'}{n}\), donc <u>\(n'=\eta\,n\)</u>.</p>
<p>Masse d'alcool : \(m'=n'M'\), donc <u>\(m'=\eta\times\dfrac{m}{M}\times M'\)</u>.</p>
<p>Application numérique : \(m'=0{,}8\times\dfrac{14}{56}\times74\), <u>\(m'=14{,}8\g\)</u>.</p>"""),

    # 2. Les cas voisins
    p(r"<strong>Les cas voisins.</strong> Même idée chaque fois : <strong>où est la double liaison, où est [[OH]], et qu'est-ce qui s'ajoute ou s'en va ?</strong>")
    + variante("L'alcène symétrique : un seul alcool",
               figure("alc-symetrique",
                      alt="Le but-2-ène a les mêmes voisins des deux côtés de la double liaison. Son hydratation donne seulement le butan-2-ol.",
                      legende="Que OH se fixe à gauche ou à droite, c'est la même molécule, lue dans l'autre sens."),
               r"Les deux carbones de [[C=C]] ont les mêmes voisins.",
               r"Un seul alcool. Au bac, la phrase « l'hydratation donne <strong>un seul</strong> produit » veut dire : l'alcène est symétrique.",
               r"Chercher un majoritaire et un minoritaire quand il n'y a qu'un produit.",
               r"""<p><strong>Un alcène \(\mathrm{C_4H_8}\) donne par hydratation un seul alcool. Quel est cet alcène ?</strong></p>
<p>Les alcènes \(\mathrm{C_4H_8}\) sont le but-1-ène, le but-2-ène et le 2-méthylpropène.</p>
<p>But-1-ène : deux carbones différents dans [[C=C]], donc deux alcools. 2-méthylpropène [[(CH3)2C=CH2]] : deux alcools aussi.</p>
<p>But-2-ène : symétrique. <u>L'alcène est le but-2-ène, et l'alcool est le butan-2-ol.</u></p>""")
    + cas("La déshydratation : de l'alcool à l'alcène",
          figure("alc-deshydratation",
                 alt="Le butan-2-ol perd OH et un H du carbone voisin. L'eau s'en va. On obtient surtout le but-2-ène, et un peu de but-1-ène.",
                 legende="Le chemin inverse de l'hydratation. En rose, l'alcène que l'on obtient surtout."),
          r"L'alcène obtenu quand l'alcool perd une molécule d'eau.",
          r"Deux liaisons cassent : [[C-OH]], et \(\mathrm{C{-}H}\) sur un carbone <strong>voisin</strong>. \(\mathrm{H}\) et [[OH]] partent ensemble : c'est l'eau. "
          r"Les deux carbones se lient une deuxième fois. C'est une <strong>élimination</strong>.",
          r"\[\mathrm{C_4H_{10}O\xrightarrow[350\,^\circ C]{Al_2O_3}C_4H_8+H_2O}\]"
          r"<p><strong>Conditions.</strong> Vapeurs d'alcool sur de l'alumine chaude. L'alumine est le catalyseur. À froid, rien ne se passe : casser deux liaisons demande de l'énergie.</p>"
          r"<p><strong>Quel alcène ?</strong> S'il y a deux voisins possibles, on obtient surtout l'alcène dont la double liaison porte <strong>le moins de H</strong>. "
          r"Donc \(\mathrm H\) part du voisin qui en a le moins.</p>",
          r"Prendre \(\mathrm H\) et [[OH]] sur le même carbone. Il faut un carbone voisin qui possède au moins un \(\mathrm H\).",
          r"""<p><strong>Le butan-1-ol et le butan-2-ol peuvent-ils donner le même alcène ?</strong></p>
<p>Butan-1-ol [[CH3-CH2-CH2-CH2-OH]] : le carbone fonctionnel est au bout, il n'a qu'un voisin. Un seul alcène : <u>le but-1-ène</u>.</p>
<p>Butan-2-ol : deux voisins. Le carbone 3 (\(\mathrm{CH_2}\)) a moins de H que le carbone 1 (\(\mathrm{CH_3}\)). On obtient surtout <u>le but-2-ène</u>, avec un peu de but-1-ène.</p>
<p>Donc oui pour le but-1-ène. Les deux autres flacons, le 2-méthylpropan-1-ol et le 2-méthylpropan-2-ol, donnent tous les deux le 2-méthylpropène.
<strong>Deux alcools différents peuvent donner le même alcène</strong> : le bac s'en sert souvent.</p>""")
    + variante("L'éther-oxyde : deux alcools perdent une seule eau",
               figure("alc-ether",
                      alt="Deux molécules d'éthanol. La première perd OH, la seconde perd H. L'eau s'en va et un atome d'oxygène relie les deux chaînes.",
                      legende="L'eau est prise sur deux molécules, et non sur une seule."),
               r"On chauffe moins fort, vers \(140\,^\circ\mathrm C\), avec de l'acide sulfurique concentré. Une molécule perd [[OH]], l'autre perd seulement le \(\mathrm H\) de son groupe [[OH]].",
               r"Un éther-oxyde \(\mathrm{R{-}O{-}R'}\). Il n'a plus de groupe [[OH]] : ce n'est plus un alcool.",
               r"Oublier le coefficient 2 devant l'alcool.",
               r"""<p><strong>Écris l'équation avec l'éthanol, et nomme le produit.</strong></p>
<p>2 [[CH3-CH2-OH]] ⟶ [[CH3-CH2-O-CH2-CH3]] + H<sub>2</sub>O</p>
<p>C'est <u>l'éthoxyéthane</u>, qu'on appelle souvent l'éther.</p>
<p>Contrôle : \(\mathrm{4\,C}\), \(\mathrm{12\,H}\) et \(\mathrm{2\,O}\) de chaque côté.</p>""")
    + cas("Trouver la formule brute",
          figure("alc-combustion",
                 alt="Une mole d'alcool CnH2n+2O donne n moles de dioxyde de carbone et n plus 1 moles d'eau.",
                 legende=r"La combustion complète. En rose, le nombre \(n\) que l'on cherche."),
          r"Le nombre \(n\) de carbones de l'alcool \(\mathrm{C}_n\mathrm{H}_{2n+2}\mathrm{O}\).",
          r"Ce que donne l'énoncé : la masse molaire, le pourcentage d'oxygène, ou les produits de la combustion.",
          r"<p><strong>Avec la masse molaire</strong> (ou la densité de vapeur, \(M=29\,d\)) :</p>\[n=\frac{M-18}{14}\]"
          r"<p><strong>Avec le pourcentage d'oxygène</strong> : la molécule a un seul \(\mathrm O\).</p>\[\%\mathrm O=\frac{16}{M}\times100\]\[M=\frac{1600}{\%\mathrm O}\]"
          r"<p><strong>Avec la combustion</strong> :</p>\[\mathrm{C}_n\mathrm{H}_{2n+2}\mathrm{O}+\tfrac{3n}{2}\,\mathrm{O_2}\longrightarrow n\,\mathrm{CO_2}+(n+1)\,\mathrm{H_2O}\]"
          r"\[n_{\text{alcool}}=n_{\mathrm{H_2O}}-n_{\mathrm{CO_2}}\]\[n=\frac{n_{\mathrm{CO_2}}}{n_{\text{alcool}}}\]",
          r"Compter \(\frac{3n+1}{2}\,\mathrm{O_2}\) comme pour un alcane. L'alcool apporte déjà un \(\mathrm O\) : c'est \(\frac{3n}{2}\).",
          r"""<p><strong>Un alcool contient, en masse, \(21{,}6\,\%\) d'oxygène. Quelle est sa formule brute ?</strong></p>
<p>\(\%\mathrm O=\dfrac{16}{M}\times100\), donc <u>\(M=\dfrac{1600}{\%\mathrm O}\)</u>. Application numérique : \(M=\dfrac{1600}{21{,}6}\approx74\gmol\).</p>
<p>\(M=14n+18\), donc <u>\(n=\dfrac{M-18}{14}\)</u>. Application numérique : \(n=\dfrac{56}{14}\), <u>\(n=4\)</u>.</p>
<p>La formule est \(\mathrm{C_4H_{10}O}\) : ce sont nos quatre flacons.</p>""",
          volet(r"D'où vient \(n_{\text{alcool}}=n_{\mathrm{H_2O}}-n_{\mathrm{CO_2}}\) ?",
                r"<p>Pour \(x\) moles d'alcool brûlées, il se forme \(n\,x\) moles de \(\mathrm{CO_2}\) et \((n+1)\,x\) moles de \(\mathrm{H_2O}\).</p>"
                r"<p>La différence vaut \((n+1)\,x-n\,x=x\). C'est la quantité d'alcool.</p>"
                r"<p>Ce raccourci marche pour un alcool saturé non cyclique. Sur une copie, écris ces deux lignes avant de l'utiliser.</p>"))
    + r"<h4>Au bac : lire les indices</h4><p>L'énoncé ne dit pas « l'alcène est symétrique ». Il le laisse deviner.</p>"
    + tableau(["Ce que dit l'énoncé", "Ce que j'en déduis"], [
        [r"« un seul alcool »", r"alcène symétrique"],
        [r"« l'un est majoritaire »", r"alcène dissymétrique"],
        [r"« chaîne ramifiée »", r"au moins une branche"],
        [r"« alumine, 350 °C »", r"déshydratation"],
        [r"« même alcène »", r"même chaîne, [[OH]] ailleurs"],
      ]),

    # 3. Avec un guide
    guide_court(r"<p>On hydrate \(m=7{,}0\g\) de 2-méthylbut-2-ène en présence d'acide sulfurique dilué. On obtient deux alcools, \(A\) et \(B\). \(A\) est majoritaire. "
        r"Masses molaires : alcène \(M=70\gmol\), alcools \(M'=88\gmol\).</p>"
        + figure("alc-guide",
                 alt="Le 2-méthylbut-2-ène : un carbone de la double liaison n'a aucun H, l'autre en a un. On se demande où se fixe OH."), [
            (r"Écris les formules semi-développées des deux alcools possibles. Donne leur nom et leur classe.",
             r"<p>Essaie les deux places pour [[OH]]. Le \(\mathrm H\) de l'eau va chaque fois sur l'autre carbone. Vérifie que chaque carbone a bien quatre liaisons.</p>",
             r"<p>[[OH]] sur le carbone 2 : [[CH3-C(CH3)(OH)-CH2-CH3]]. C'est <u>le 2-méthylbutan-2-ol</u>, trois carbones voisins : <u>tertiaire</u>.</p>"
             r"<p>[[OH]] sur le carbone 3 : [[CH3-CH(CH3)-CH(OH)-CH3]]. On numérote du côté de [[OH]] : c'est <u>le 3-méthylbutan-2-ol</u>, "
             r"deux carbones voisins : <u>secondaire</u>.</p>"),
            (r"Lequel est \(A\) ? Justifie, puis écris l'équation avec les formules brutes.",
             r"<p>Combien de \(\mathrm H\) porte chaque carbone de la double liaison ? \(\mathrm H\) préfère celui qui en a déjà le plus.</p>",
             r"<p>Le carbone 2 n'a aucun \(\mathrm H\), le carbone 3 en a un. \(\mathrm H\) se fixe sur le carbone 3, donc [[OH]] sur le carbone 2.</p>"
             r"<p><u>\(A\) est le 2-méthylbutan-2-ol</u>, l'alcool de la classe la plus élevée.</p>"
             r"<p>\(\mathrm{C_5H_{10}+H_2O\longrightarrow C_5H_{12}O}\).</p>"),
            (r"On recueille \(m'=6{,}6\g\) de \(A\). Exprime le rendement \(\eta\) en fonction de \(m\), \(m'\), \(M\) et \(M'\), puis calcule-le.",
             r"<p>Le rendement compare la quantité obtenue \(n'\) à la quantité qu'on aurait eue si tout l'alcène avait donné \(A\).</p>",
             r"<p>\(\eta=\dfrac{n'}{n}\), avec \(n'=\dfrac{m'}{M'}\) et \(n=\dfrac{m}{M}\). Donc <u>\(\eta=\dfrac{m'}{M'}\times\dfrac{M}{m}\)</u>.</p>"
             r"<p>Application numérique : \(\eta=\dfrac{6{,}6}{88}\times\dfrac{70}{7{,}0}=0{,}075\times10\), <u>\(\eta=75\,\%\)</u>.</p>"),
            (r"On fait passer les vapeurs de \(A\) sur de l'alumine à \(350\,^\circ\mathrm C\). Quels alcènes peut-on obtenir ? Lequel est majoritaire ?",
             r"<p>Le carbone fonctionnel a trois voisins : deux \(\mathrm{CH_3}\) et un \(\mathrm{CH_2}\). D'où peut partir \(\mathrm H\) ?</p>",
             r"<p>\(\mathrm H\) part du \(\mathrm{CH_2}\) : [[(CH3)2C=CH-CH3]], <u>2-méthylbut-2-ène</u>. C'est le majoritaire : sa double liaison porte le moins de \(\mathrm H\).</p>"
             r"<p>\(\mathrm H\) part d'un \(\mathrm{CH_3}\) : [[CH2=C(CH3)-CH2-CH3]], <u>2-méthylbut-1-ène</u>, minoritaire.</p>"
             r"<p>On retrouve surtout l'alcène de départ : la déshydratation est bien le chemin inverse.</p>"),
        ], garde=3, sujet="cet exercice"),

    # 4. Seul
    exercice(1, "★★", r"<p><strong>Les noms mal écrits.</strong> Un élève a nommé quatre alcools. Chaque nom contient une erreur.</p>"
               r"<p>a) butan-3-ol</p><p>b) 2-éthylpropan-1-ol</p><p>c) 3-méthylbutan-3-ol</p><p>d) 2,2-diméthylpropan-2-ol</p>"
               r"<p>Pour chacun, écris la formule semi-développée que le nom décrit, trouve l'erreur, puis donne le bon nom et la classe. Une de ces molécules ne peut pas exister : laquelle, et pourquoi ?</p>",
               r"<p>Écris d'abord la formule, sans juger. Ensuite, refais les trois gestes : la chaîne la plus longue qui contient le carbone fonctionnel, le numéro de [[OH]], les branches. Et compte les liaisons.</p>",
               r"""<p>a) [[CH3-CH2-CH(OH)-CH3]] : numérotée du mauvais côté. <u>Butan-2-ol, secondaire.</u></p>
<p>b) [[CH3-CH(C2H5)-CH2-OH]] : la chaîne la plus longue passe par le groupe éthyle, elle a 4 carbones. <u>2-méthylbutan-1-ol, primaire.</u></p>
<p>c) [[CH3-CH2-C(CH3)(OH)-CH3]] : numérotée du mauvais côté. <u>2-méthylbutan-2-ol, tertiaire.</u></p>
<p>d) Le carbone 2 aurait deux branches méthyle, deux voisins dans la chaîne et [[OH]] : cinq liaisons. <u>Cette molécule ne peut pas exister</u>, car un carbone
forme quatre liaisons.</p>""",
               r"<p>Le carbone fonctionnel porte déjà [[OH]] : il ne lui reste que trois places pour des carbones. C'est pourquoi il n'y a que trois classes.</p>")
    + exercice(2, "★★★ type bac", r"<p><strong>Deux alcools, un alcène.</strong> La combustion complète de \(m=3{,}0\g\) d'un alcool saturé non cyclique \(A\) donne "
               r"\(m_1=6{,}6\g\) de dioxyde de carbone et \(m_2=3{,}6\g\) d'eau.</p>"
               r"<p>Masses molaires, en \(\mathrm{g\cdot mol^{-1}}\) : \(\mathrm H\) : 1 ; \(\mathrm C\) : 12 ; \(\mathrm O\) : 16.</p>"
               + figure("alc-bac",
                        alt="Les alcools A et A prime donnent par déshydratation le même alcène B. L'hydratation de B redonne surtout A.")
               + r"<p>1. Écris l'équation de combustion de \(\mathrm{C}_n\mathrm{H}_{2n+2}\mathrm{O}\).</p>"
               r"<p>2. Montre que la quantité d'alcool brûlé est \(n_A=n_{\mathrm{H_2O}}-n_{\mathrm{CO_2}}\). Déduis-en que la formule brute de \(A\) est \(\mathrm{C_3H_8O}\). "
               r"Vérifie avec la masse \(m\).</p>"
               r"<p>3. Écris les formules semi-développées, les noms et les classes des deux alcools possibles.</p>"
               r"<p>4. Ces deux alcools, \(A\) et \(A'\), chauffés avec de l'alumine à \(350\,^\circ\mathrm C\), donnent le même composé \(B\). Donne sa formule et son nom.</p>"
               r"<p>5. L'hydratation de \(B\) donne surtout \(A\). Identifie \(A\) et \(A'\), en justifiant.</p>"
               r"<p>6. On hydrate une masse \(m_B=4{,}2\g\) de \(B\) et on recueille \(m_A=4{,}5\g\) de \(A\). Exprime le rendement en fonction des masses et des masses molaires, puis calcule-le.</p>",
               r"<p>2. Avec \(n_A\) moles d'alcool, combien de moles de \(\mathrm{CO_2}\) et d'eau se forment ? 5. Où \(\mathrm H\) se fixe-t-il sur la double liaison ?</p>",
               r"""<p>1. \(\mathrm{C}_n\mathrm{H}_{2n+2}\mathrm{O}+\frac{3n}{2}\,\mathrm{O_2}\)</p><p>\(\longrightarrow n\,\mathrm{CO_2}+(n+1)\,\mathrm{H_2O}\)</p>
<p>2. \(n_{\mathrm{CO_2}}=n\,n_A\) et \(n_{\mathrm{H_2O}}=(n+1)\,n_A\). La différence donne <u>\(n_A=n_{\mathrm{H_2O}}-n_{\mathrm{CO_2}}\)</u>, puis <u>\(n=\dfrac{n_{\mathrm{CO_2}}}{n_A}\)</u>.</p>
<p>\(n_{\mathrm{CO_2}}=\dfrac{m_1}{M_{\mathrm{CO_2}}}=\dfrac{6{,}6}{44}=0{,}15\mol\) et \(n_{\mathrm{H_2O}}=\dfrac{m_2}{M_{\mathrm{H_2O}}}=\dfrac{3{,}6}{18}=0{,}20\mol\).</p>
<p>\(n_A=0{,}05\mol\) et \(n=\dfrac{0{,}15}{0{,}05}=3\) : <u>\(\mathrm{C_3H_8O}\)</u>.</p>
<p>Vérification : \(M=\dfrac{m}{n_A}=\dfrac{3{,}0}{0{,}05}=60\gmol\), et \(14\times3+18=60\). C'est cohérent.</p>
<p>3. [[CH3-CH2-CH2-OH]] : <u>propan-1-ol, primaire</u>. [[CH3-CH(OH)-CH3]] : <u>propan-2-ol, secondaire</u>.</p>
<p>4. Chaque alcool perd [[OH]] et un \(\mathrm H\) voisin : [[CH3-CH=CH2]], <u>le propène</u>.</p>
<p>5. Sur le propène, \(\mathrm H\) se fixe sur \(\mathrm{CH_2}\), qui a le plus de \(\mathrm H\), et [[OH]] sur \(\mathrm{CH}\). Le majoritaire est le propan-2-ol.
<u>\(A\) est le propan-2-ol et \(A'\) le propan-1-ol.</u></p>
<p>6. \(\mathrm{C_3H_6+H_2O\longrightarrow C_3H_8O}\) : une mole de \(B\) donne au mieux une mole de \(A\). <u>\(\eta=\dfrac{m_A}{M_A}\times\dfrac{M_B}{m_B}\)</u>.</p>
<p>Application numérique : \(\eta=\dfrac{4{,}5}{60}\times\dfrac{42}{4{,}2}\), <u>\(\eta=75\,\%\)</u>.</p>""",
               r"<p>À la question 2, « montre que » demande les deux lignes de calcul. Écrire seulement le résultat ne rapporte rien.</p>")
    + en_plus("l'alcène mystère (★★)", r"<p><strong>L'alcène mystère.</strong> Un alcène \(X\) a une densité de vapeur \(d=1{,}93\).</p>"
              r"<p>a) Exprime \(n\) en fonction de \(d\) pour un alcène \(\mathrm{C}_n\mathrm{H}_{2n}\), puis trouve sa formule brute.</p>"
              r"<p>b) Son hydratation donne deux alcools. Le majoritaire est tertiaire. Identifie \(X\) et les deux alcools.</p>",
              r"<p>a) \(M=29\,d\), et \(M=14n\) pour un alcène. b) Lequel des alcènes possibles a un carbone de [[C=C]] qui n'a aucun \(\mathrm H\) ?</p>",
              r"""<p>a) \(29\,d=14n\), donc <u>\(n=\dfrac{29\,d}{14}\)</u> \(=\dfrac{29\times1{,}93}{14}\approx4\) : <u>\(\mathrm{C_4H_8}\)</u>.</p>
<p>b) Pour obtenir un tertiaire, [[OH]] doit se fixer sur un carbone qui a déjà trois carbones voisins. Seul le <u>2-méthylpropène</u> [[(CH3)2C=CH2]] convient.</p>
<p>Majoritaire : <u>2-méthylpropan-2-ol</u>. Minoritaire : <u>2-méthylpropan-1-ol</u>.</p>"""),

    qcm("sortie", [
        (r"L'alcool [[CH3-CH(CH3)-CH(OH)-CH3]] est :",
         [r"primaire", r"secondaire", r"tertiaire"], 1,
         r"Le carbone qui porte [[OH]] est lié à deux carbones. La branche est sur le carbone d'à côté, elle ne compte pas."),
        (r"Son nom est :",
         [r"3-méthylbutan-2-ol", r"2-méthylbutan-3-ol", r"1,2-diméthylpropan-1-ol"], 0,
         r"La chaîne principale a 4 carbones, et on numérote du côté le plus proche de [[OH]]."),
        (r"L'hydratation du propène [[CH3-CH=CH2]] donne surtout :",
         [r"le propan-1-ol", r"le propan-2-ol", r"les deux en quantités égales"], 1,
         r"\(\mathrm H\) va sur \(\mathrm{CH_2}\), qui a déjà le plus de \(\mathrm H\). [[OH]] va sur le carbone du milieu."),
        (r"Pendant la déshydratation en alcène, l'eau est formée avec :",
         [r"[[OH]] et un \(\mathrm H\) du même carbone", r"[[OH]] et un \(\mathrm H\) d'un carbone voisin", r"[[OH]] de deux molécules"], 1,
         r"C'est ce qui permet aux deux carbones voisins de former la double liaison."),
        (r"\(0{,}20\mol\) d'alcène donnent \(0{,}15\mol\) d'alcool. Le rendement vaut :",
         [r"\(75\,\%\)", r"\(133\,\%\)", r"\(15\,\%\)"], 0,
         r"\(\eta=\dfrac{n'}{n}=\dfrac{0{,}15}{0{,}20}\). Un rendement ne dépasse jamais \(100\,\%\)."),
    ]),
    a_retenir([
        r"Alcool : [[OH]] sur un carbone à liaisons simples. \(\mathrm{C}_n\mathrm{H}_{2n+2}\mathrm{O}\), \(M=14n+18\).",
        r"Classe : je compte les carbones attachés au carbone fonctionnel. Un, deux, trois : primaire, secondaire, tertiaire.",
        r"Nom : la chaîne la plus longue qui porte [[OH]], numérotée du côté de [[OH]].",
        r"Hydratation : \(\mathrm H\) va sur le carbone qui a déjà le plus de \(\mathrm H\). Catalyseur : acide sulfurique dilué. Lente et limitée.",
        r"Alcène symétrique : un seul alcool.",
        r"Déshydratation : [[OH]] part avec un \(\mathrm H\) du carbone voisin. Alumine, \(350\,^\circ\mathrm C\).",
        r"Masse obtenue : \(m'=\eta\times\dfrac{m}{M}\times M'\). On passe toujours par les moles.",
    ]),
))


# ---------------------------------------------------------------- Étape 2 : l'oxydation ménagée
CORPS["oxydation"] = M(etape(
    qcm("entree", [
        (r"Le 2-méthylpropan-2-ol [[CH3-C(CH3)(OH)-CH3]] est un alcool :",
         [r"primaire", r"secondaire", r"tertiaire"], 2,
         r"Trois carbones sont attachés au carbone qui porte [[OH]]."),
        (r"Un oxydant est une espèce qui :",
         [r"capte des électrons", r"cède des électrons", r"cède des protons"], 0,
         r"L'oxydant capte les électrons que le réducteur cède. Ici, l'alcool sera le réducteur."),
        (r"Dans une demi-équation en milieu acide, on équilibre les atomes d'oxygène avec :",
         [r"\(\mathrm{O_2}\)", r"\(\mathrm{H_2O}\)", r"\(\mathrm{H^+}\)"], 1,
         r"L'oxygène avec \(\mathrm{H_2O}\), l'hydrogène avec \(\mathrm{H^+}\), puis les charges avec les électrons."),
    ]),

    # 1. Comprendre
    r"""<h4>Qui est dans chaque flacon ?</h4>
<p>Tu connais les quatre alcools \(\mathrm{C_4H_{10}O}\) de l'étagère. Mais lequel est dans quel flacon ? On verse dans chacun une solution <strong>orange</strong> de
dichromate de potassium, en milieu acide. Trois mélanges deviennent verts. <strong>Le quatrième reste orange.</strong></p>
<p>Tu vas comprendre pourquoi, écrire les équations, puis mettre un nom sur chaque flacon.</p>
"""
    + video("chi-oxydation.mp4", "L'oxydation ménagée : ce qui part, les équations, l'enquête sur les quatre flacons", "6 min 42")
    + retenir(corps=r"<p>L'oxydation est <strong>ménagée</strong> quand la chaîne de carbones reste entière. Seul le carbone fonctionnel est transformé.</p>"
              r"<p>L'alcool perd <strong>deux H</strong> : celui de [[OH]], et un H du carbone fonctionnel. À la place, une double liaison \(\mathrm{C{=}O}\) se forme.</p>",
              label="L'idée de l'étape")
    + figure("oxy-principe",
             alt="Alcool primaire : deux H sur le carbone fonctionnel. Secondaire : un H. Tertiaire : aucun H, pas de réaction.",
             legende=r"Je regarde le carbone fonctionnel, en jaune, et je compte ses H, en orange.")
    + p(r"<strong>Pourquoi le tertiaire ne réagit-il pas ?</strong> Son carbone fonctionnel n'a aucun H à perdre. Pour l'oxyder, il faudrait casser la chaîne : ce ne serait plus une oxydation ménagée.")
    + tableau(["Alcool", "En défaut", "En excès"], [
        [r"primaire", r"aldéhyde", r"<strong>acide</strong>"],
        [r"secondaire", r"cétone", r"cétone"],
        [r"tertiaire", r"rien", r"rien"],
      ])
    + modele("l'alcool secondaire",
             figure("oxy-secondaire",
                    alt="Le butan-2-ol perd le H de son groupe OH et le H de son carbone fonctionnel. Une double liaison C=O se forme : c'est la butanone.",
                    legende="En orange, les deux H qui partent et la double liaison qui se forme. En rose, le produit.")
             + p(r"<strong>Ce qui casse.</strong> \(\mathrm{O{-}H}\), et \(\mathrm{C{-}H}\) sur le carbone fonctionnel.",
                 r"<strong>Ce qui part.</strong> Deux H, c'est-à-dire deux \(\mathrm{H^+}\) et deux électrons. L'oxydant prend les électrons.",
                 r"<strong>Ce qui se lie.</strong> \(\mathrm C\) et \(\mathrm O\), une deuxième fois."),
             r"L'équation-bilan de l'oxydation du butan-2-ol par l'ion dichromate \(\mathrm{Cr_2O_7^{2-}}\) en milieu acide.",
             r"Deux demi-équations. Le nombre d'électrons cédés doit être égal au nombre d'électrons captés.",
             r"\[\mathrm{3\,C_4H_{10}O+Cr_2O_7^{2-}+8\,H^+}\]\[\mathrm{\longrightarrow3\,C_4H_8O+2\,Cr^{3+}+7\,H_2O}\]"
             r"<p>L'ion \(\mathrm{Cr_2O_7^{2-}}\) est <strong>orange</strong>, l'ion \(\mathrm{Cr^{3+}}\) est <strong>vert</strong> : le changement de couleur prouve que l'alcool a été oxydé.</p>",
             r"Oublier de simplifier les \(\mathrm{H^+}\). Il y en a 14 à gauche et 6 à droite : il en reste 8 à gauche.",
             r"""<p>L'alcool cède 2 électrons :</p><p>\(\mathrm{C_4H_{10}O\longrightarrow C_4H_8O+2\,H^++2\,e^-}\) \((\times3)\)</p>
<p>L'ion dichromate en capte 6 :</p><p>\(\mathrm{Cr_2O_7^{2-}+14\,H^++6\,e^-}\)</p><p>\(\mathrm{\longrightarrow2\,Cr^{3+}+7\,H_2O}\) \((\times1)\)</p>
<p>On ajoute, les électrons disparaissent, et on simplifie les \(\mathrm{H^+}\) :</p>
<p><u>\(\mathrm{3\,C_4H_{10}O+Cr_2O_7^{2-}+8\,H^+}\)</u></p><p><u>\(\mathrm{\longrightarrow3\,C_4H_8O+2\,Cr^{3+}+7\,H_2O}\)</u></p>
<p>Contrôle des charges : à gauche \(-2+8=+6\), à droite \(2\times3=+6\).</p>""",
             volet(r"Et si l'énoncé écrit \(\mathrm{H_3O^+}\) ?",
                   r"<p>\(\mathrm{H_3O^+}\), c'est \(\mathrm{H^+}\) porté par une molécule d'eau. On ajoute donc autant de \(\mathrm{H_2O}\) des deux côtés : ici, 8.</p>"
                   r"<p>\(\mathrm{3\,C_4H_{10}O+Cr_2O_7^{2-}+8\,H_3O^+}\)</p><p>\(\mathrm{\longrightarrow3\,C_4H_8O+2\,Cr^{3+}+15\,H_2O}\)</p>")),

    # 2. Les cas voisins
    p(r"<strong>Les cas voisins.</strong> Même méthode. Demande-toi : <strong>quelle classe ? L'oxydant est-il en excès ? Combien d'électrons l'alcool cède-t-il ?</strong>")
    + cas("L'alcool primaire",
          figure("oxy-primaire",
                 alt="Le butan-1-ol donne le butanal si l'oxydant est en défaut, et l'acide butanoïque si l'oxydant est en excès.",
                 legende="En rose, le produit. C'est la quantité d'oxydant qui décide."),
          r"Le produit, puis l'équation quand l'oxydant est en excès.",
          r"Le mot de l'énoncé. « En défaut » : aldéhyde. « En excès » : on écrit <strong>directement l'acide carboxylique</strong>, avec le couple acide / alcool.",
          r"<p><strong>En excès</strong>, l'alcool cède 4 électrons :</p>\[\mathrm{C_4H_{10}O+H_2O\longrightarrow C_4H_8O_2+4\,H^++4\,e^-}\]"
          r"\[\mathrm{3\,C_4H_{10}O+2\,Cr_2O_7^{2-}+16\,H^+}\]\[\mathrm{\longrightarrow3\,C_4H_8O_2+4\,Cr^{3+}+11\,H_2O}\]"
          r"<p><strong>En défaut</strong>, il en cède 2 et donne le butanal. L'équation est celle de la situation modèle, avec les mêmes coefficients.</p>",
          r"Garder 2 électrons pour l'acide. Il y a un \(\mathrm O\) de plus dans l'acide : il vient de l'eau, et le nombre d'électrons passe à 4.",
          r"""<p><strong>Dans certains alcootests, le conducteur souffle sur des cristaux orange de dichromate. S'il a bu, ils verdissent. L'oxydant est en excès. Écris l'équation.</strong></p>
<p>L'éthanol [[CH3-CH2-OH]] est primaire et l'oxydant est en excès : on obtient l'acide éthanoïque [[CH3-COOH]].</p>
<p>\(\mathrm{C_2H_6O+H_2O\longrightarrow C_2H_4O_2+4\,H^++4\,e^-}\) \((\times3)\)</p>
<p>\(\mathrm{Cr_2O_7^{2-}+14\,H^++6\,e^-}\)</p><p>\(\mathrm{\longrightarrow2\,Cr^{3+}+7\,H_2O}\) \((\times2)\)</p>
<p>12 électrons des deux côtés. On simplifie \(\mathrm{H^+}\) (\(28-12=16\)) et \(\mathrm{H_2O}\) (\(14-3=11\)) :</p>
<p><u>\(\mathrm{3\,C_2H_6O+2\,Cr_2O_7^{2-}+16\,H^+}\)</u></p><p><u>\(\mathrm{\longrightarrow3\,C_2H_4O_2+4\,Cr^{3+}+11\,H_2O}\)</u></p>""")
    + variante("Avec l'ion permanganate", "",
               r"L'oxydant est \(\mathrm{MnO_4^-}\), violet. Il capte 5 électrons et devient \(\mathrm{Mn^{2+}}\), incolore :</p><p>\(\mathrm{MnO_4^-+8\,H^++5\,e^-\longrightarrow Mn^{2+}+4\,H_2O}\)",
               r"Le même produit organique. Seuls les coefficients changent.",
               r"Copier les coefficients du dichromate. On refait toujours le compte des électrons.",
               r"""<p><strong>Équilibre l'oxydation du butan-2-ol par l'ion permanganate.</strong></p>
<p>L'alcool cède 2 électrons (\(\times5\)), \(\mathrm{MnO_4^-}\) en capte 5 (\(\times2\)). Total : 10.</p>
<p>\(\mathrm{H^+}\) : \(16-10=6\).</p>
<p><u>\(\mathrm{5\,C_4H_{10}O+2\,MnO_4^-+6\,H^+}\)</u></p><p><u>\(\mathrm{\longrightarrow5\,C_4H_8O+2\,Mn^{2+}+8\,H_2O}\)</u></p>
<p>Contrôle des charges : \(-2+6=+4\) et \(2\times2=+4\).</p>""")
    + cas("Reconnaître le produit : les tests",
          figure("oxy-arbre",
                 alt="Oxydant en excès. La solution ne verdit pas : alcool tertiaire. Elle verdit et le produit donne un précipité jaune avec la DNPH : cétone, alcool secondaire. "
                     "Pas de précipité : acide, alcool primaire.",
                 legende="L'enquête, quand l'oxydant est en excès. En rose, la conclusion."),
          r"La fonction du produit, puis la classe de l'alcool.",
          r"Les tests. La DNPH voit le groupe \(\mathrm{C{=}O}\) d'un aldéhyde <strong>ou</strong> d'une cétone. Les autres tests ne voient que l'aldéhyde.",
          tableau(["Test", "Aldéhyde", "Cétone"], [
              [r"DNPH", r"jaune", r"jaune"],
              [r"Schiff", r"rose violacé", r"rien"],
              [r"Fehling, à chaud", r"rouge brique", r"rien"],
              [r"Tollens", r"miroir d'argent", r"rien"],
          ]) + r"<p>L'acide carboxylique ne répond à aucun de ces tests. Il fait rougir le papier pH.</p>",
          r"Conclure « cétone » après la seule DNPH. Il faut aussi un test négatif : Schiff, Fehling ou Tollens. Quand l'oxydant est en excès, l'aldéhyde est exclu, et la DNPH suffit.",
          r"""<p><strong>Les quatre flacons. L'oxydant est en excès.</strong></p>
<p>Flacon 1 : reste orange. Alcool tertiaire : <u>2-méthylpropan-2-ol</u>.</p>
<p>Flacon 2 : verdit, précipité jaune avec la DNPH. Cétone, donc alcool secondaire : <u>butan-2-ol</u>.</p>
<p>Flacons 3 et 4 : verdissent, pas de précipité, papier pH rouge. Deux acides, donc les deux alcools primaires. L'oxydation ne les sépare pas.</p>
<p>On déshydrate alors chaque alcool, puis on hydrate l'alcène obtenu. Pour le flacon 3, on obtient surtout un alcool qui <strong>ne s'oxyde pas</strong> : un tertiaire. L'alcène était
le 2-méthylpropène, donc le flacon 3 contient <u>le 2-méthylpropan-1-ol</u>. Le flacon 4 contient <u>le butan-1-ol</u>.</p>""")
    + modele("le volume d'oxydant", "",
             r"Quel volume minimal \(V\) de solution de dichromate, de concentration \(C\), faut-il pour oxyder une masse \(m\) de butan-2-ol ?",
             r"Les coefficients de l'équation : 3 moles d'alcool pour 1 mole de \(\mathrm{Cr_2O_7^{2-}}\).",
             r"\[V=\frac{m}{3\,M\,C}\]",
             r"Écrire \(n_{\text{alcool}}=n_{\text{oxydant}}\). Les quantités ne sont égales que si les coefficients sont égaux.",
             r"""<p>Proportions de l'équation : \(\dfrac{n_{\text{alcool}}}{3}=\dfrac{n_{\text{oxydant}}}{1}\).</p>
<p>\(n_{\text{alcool}}=\dfrac{m}{M}\) et \(n_{\text{oxydant}}=C\,V\), donc \(C\,V=\dfrac{m}{3M}\) et <u>\(V=\dfrac{m}{3\,M\,C}\)</u>.</p>
<p>Avec \(m=4{,}44\g\), \(M=74\gmol\) et \(C=0{,}10\ \mathrm{mol\cdot L^{-1}}\) : \(V=\dfrac{4{,}44}{3\times74\times0{,}10}\), <u>\(V=0{,}20\ \mathrm L\)</u>.</p>""")
    + volet("Pour aller plus loin (facultatif) : oxyder l'éthanol avec l'air",
            r"<p>Un fil de cuivre chauffé, placé au-dessus de l'éthanol, reste rouge sans flamme : c'est la <strong>lampe sans flamme</strong>. Le cuivre est le catalyseur, le dioxygène de l'air est l'oxydant.</p>"
            r"<p>\(\mathrm{C_2H_6O+\tfrac12\,O_2\longrightarrow C_2H_4O+H_2O}\) : l'éthanal, qui rosit le réactif de Schiff.</p>"
            r"<p>\(\mathrm{C_2H_6O+O_2\longrightarrow C_2H_4O_2+H_2O}\) : l'acide éthanoïque, qui rougit le papier pH.</p>"
            r"<p>Avec beaucoup de dioxygène et une flamme, c'est la combustion : la chaîne est détruite. L'oxydation n'est plus ménagée.</p>"),

    # 3. Avec un guide
    guide_court(r"<p>On oxyde \(m=6{,}0\g\) d'un alcool \(A\) de formule \(\mathrm{C_3H_8O}\) par une solution acidifiée de permanganate de potassium <strong>en excès</strong>. "
        r"On obtient un composé \(B\) qui donne un précipité jaune avec la DNPH.</p><p>\(M_A=60\gmol\) ; \(M_B=58\gmol\).</p>", [
            (r"Quelle est la fonction de \(B\) ? En déduire la classe de \(A\).",
             r"<p>La DNPH positive laisse deux possibilités. Lequel des deux est impossible quand l'oxydant est en excès ?</p>",
             r"<p>La DNPH dit : aldéhyde ou cétone. L'oxydant est en excès, donc un alcool primaire aurait donné un acide. <u>\(B\) est une cétone</u>, et <u>\(A\) est un alcool secondaire</u>.</p>"),
            (r"Donne les formules semi-développées et les noms de \(A\) et de \(B\).",
             r"<p>Trois carbones, et [[OH]] sur un carbone qui a deux voisins : il n'y a qu'une place.</p>",
             r"<p>\(A\) : [[CH3-CH(OH)-CH3]], <u>propan-2-ol</u>.</p><p>\(B\) : [[CH3-CO-CH3]], <u>propanone</u> (ou acétone).</p>"),
            (r"Écris les deux demi-équations, puis l'équation-bilan.",
             r"<p>\(A\) perd 2 H : combien d'électrons ? \(\mathrm{MnO_4^-}\) en capte 5. Cherche le plus petit multiple commun.</p>",
             r"<p>\(\mathrm{C_3H_8O\longrightarrow C_3H_6O+2\,H^++2\,e^-}\) \((\times5)\)</p>"
             r"<p>\(\mathrm{MnO_4^-+8\,H^++5\,e^-}\)</p><p>\(\mathrm{\longrightarrow Mn^{2+}+4\,H_2O}\) \((\times2)\)</p>"
             r"<p><u>\(\mathrm{5\,C_3H_8O+2\,MnO_4^-+6\,H^+}\)</u></p><p><u>\(\mathrm{\longrightarrow5\,C_3H_6O+2\,Mn^{2+}+8\,H_2O}\)</u></p>"),
            (r"On recueille \(m_B=4{,}64\g\) de \(B\). Exprime le rendement, puis calcule-le.",
             r"<p>Les coefficients de \(A\) et de \(B\) sont égaux : une mole de \(A\) donne au mieux une mole de \(B\).</p>",
             r"<p><u>\(\eta=\dfrac{m_B}{M_B}\times\dfrac{M_A}{m}\)</u>. Application numérique : \(\eta=\dfrac{4{,}64}{58}\times\dfrac{60}{6{,}0}=0{,}080\times10\), <u>\(\eta=80\,\%\)</u>.</p>"),
        ], garde=3, sujet="cet exercice"),

    # 4. Seul
    exercice(1, "★★", r"<p><strong>L'enquête.</strong> Trois flacons \(A\), \(B\), \(C\) contiennent, dans le désordre : le pentan-3-ol, le 3-méthylbutan-1-ol et le 2-méthylbutan-2-ol. "
               r"On les traite par une solution acidifiée de dichromate de potassium en excès, puis on isole le produit et on le teste (DNPH, papier pH).</p>"
               + tableau(["", "Couleur finale", "DNPH", "pH"], [
                   [r"\(A\)", r"orange", r"—", r"—"], [r"\(B\)", r"verte", r"rien", r"rouge"], [r"\(C\)", r"verte", r"précipité jaune", r"inchangé"]])
               + r"<p>a) Associe chaque flacon à son alcool, en justifiant.</p>"
               r"<p>b) Donne la formule semi-développée et le nom des produits obtenus avec \(B\) et \(C\).</p>"
               r"<p>c) Un élève dit : « \(B\) ne donne rien avec la DNPH, donc \(B\) n'a pas réagi. » Que lui réponds-tu ?</p>",
               r"<p>Écris d'abord les trois formules et leur classe. Ensuite, suis l'arbre d'identification.</p>",
               r"""<p>a) Pentan-3-ol [[CH3-CH2-CH(OH)-CH2-CH3]] : secondaire. 3-méthylbutan-1-ol [[CH3-CH(CH3)-CH2-CH2-OH]] : primaire. 2-méthylbutan-2-ol : tertiaire.</p>
<p>\(A\) reste orange : pas de réaction, tertiaire. <u>\(A\) est le 2-méthylbutan-2-ol.</u></p>
<p>\(B\) donne un acide : primaire. <u>\(B\) est le 3-méthylbutan-1-ol.</u></p>
<p>\(C\) donne une cétone : secondaire. <u>\(C\) est le pentan-3-ol.</u></p>
<p>b) Avec \(B\) : [[CH3-CH(CH3)-CH2-COOH]], <u>acide 3-méthylbutanoïque</u>. Avec \(C\) : [[CH3-CH2-CO-CH2-CH3]], <u>pentan-3-one</u>.</p>
<p>c) La solution est devenue verte : l'alcool <strong>a</strong> réagi. La DNPH est négative parce que le produit est un acide, qu'elle ne détecte pas.</p>""",
               r"<p>Deux tests différents répondent à deux questions différentes. La couleur dit si l'alcool a réagi, la DNPH dit ce qu'il est devenu.</p>")
    + exercice(2, "★★★ type bac", r"<p><strong>L'alcool de l'arôme de banane.</strong> Un alcool \(B\), primaire et saturé, sert à fabriquer l'arôme de banane. On oxyde une masse \(m=2{,}20\g\) de \(B\) par du "
               r"dichromate de potassium acidifié en excès. L'acide \(D\) obtenu est isolé en totalité, puis dissous dans l'eau : on obtient une solution \(S\) de volume \(V=250\ \mathrm{mL}\).</p>"
               r"<p>On dose \(V_a=10{,}0\ \mathrm{mL}\) de \(S\) par une solution d'hydroxyde de sodium de concentration \(C_b=0{,}050\ \mathrm{mol\cdot L^{-1}}\). L'équivalence est atteinte pour \(V_b=20{,}0\ \mathrm{mL}\).</p>"
               + figure("oxy-dosage", alt="L'alcool B est oxydé en acide D, dissous dans la solution S. On prélève un volume Va, dosé par la soude.")
               + r"<p>1. Établis l'expression de la concentration \(C_a\) de \(S\), puis calcule-la.</p>"
               r"<p>2. Montre que la masse molaire de \(B\) est \(M=\dfrac{m\,V_a}{C_b\,V_b\,V}\). Calcule-la, puis donne la formule brute de \(B\).</p>"
               r"<p>3. La chaîne de \(B\) a une seule branche. Écris les deux formules possibles et nomme-les.</p>"
               r"<p>4. La déshydratation de \(B\) donne un alcène. L'hydratation de cet alcène donne surtout un alcool <strong>secondaire</strong>. Identifie \(B\).</p>"
               r"<p>5. Écris l'équation-bilan de l'oxydation de \(B\), avec les formules brutes.</p>"
               r"<p>6. Exprime, puis calcule le volume minimal \(V_0\) de solution de dichromate à \(C_0=0{,}10\ \mathrm{mol\cdot L^{-1}}\) nécessaire.</p>",
               r"<p>2. Une mole de \(B\) donne une mole de \(D\). Attention : \(D\) est dans toute la solution \(S\), pas seulement dans le prélèvement. 4. Déshydrate, puis hydrate chacun des deux candidats.</p>",
               r"""<p>1. À l'équivalence, l'acide et la soude ont réagi mole à mole : \(C_aV_a=C_bV_b\), donc <u>\(C_a=\dfrac{C_bV_b}{V_a}\)</u>.</p>
<p>\(C_a=\dfrac{0{,}050\times20{,}0}{10{,}0}\), <u>\(C_a=0{,}10\ \mathrm{mol\cdot L^{-1}}\)</u>.</p>
<p>2. Dans \(S\) : \(n_D=C_aV\). Une mole de \(B\) donne une mole de \(D\), donc \(n_B=n_D\).</p>
<p>\(M=\dfrac{m}{n_B}=\dfrac{m}{C_aV}\), donc <u>\(M=\dfrac{m\,V_a}{C_b\,V_b\,V}\)</u>.</p>
<p>\(M=\dfrac{2{,}20}{0{,}10\times0{,}250}\), <u>\(M=88\gmol\)</u>.</p>
<p>\(n=\dfrac{M-18}{14}=5\) : <u>\(\mathrm{C_5H_{12}O}\)</u>.</p>
<p>3. Alcool primaire, une seule branche :</p><p>[[CH3-CH2-CH(CH3)-CH2-OH]], <u>2-méthylbutan-1-ol</u> ;</p><p>[[CH3-CH(CH3)-CH2-CH2-OH]], <u>3-méthylbutan-1-ol</u>.</p>
<p>4. Le 2-méthylbutan-1-ol donne le 2-méthylbut-1-ène [[CH3-CH2-C(CH3)=CH2]], dont l'hydratation donne surtout un tertiaire. Exclu.</p>
<p>Le 3-méthylbutan-1-ol donne le 3-méthylbut-1-ène [[CH3-CH(CH3)-CH=CH2]], qui donne surtout le 3-méthylbutan-2-ol, secondaire. <u>\(B\) est le 3-méthylbutan-1-ol.</u></p>
<p>5. \(\mathrm{C_5H_{12}O+H_2O\longrightarrow C_5H_{10}O_2+4\,H^++4\,e^-}\) \((\times3)\), et la demi-équation du dichromate \((\times2)\) :</p>
<p><u>\(\mathrm{3\,C_5H_{12}O+2\,Cr_2O_7^{2-}+16\,H^+}\)</u></p><p><u>\(\mathrm{\longrightarrow3\,C_5H_{10}O_2+4\,Cr^{3+}+11\,H_2O}\)</u></p>
<p>6. \(\dfrac{n_B}{3}=\dfrac{C_0V_0}{2}\), donc <u>\(V_0=\dfrac{2\,m}{3\,M\,C_0}\)</u> \(=\dfrac{2\times2{,}20}{3\times88\times0{,}10}\), <u>\(V_0\approx0{,}17\ \mathrm L\)</u>.</p>""",
               r"<p>L'erreur la plus fréquente à la question 2 : garder le volume du prélèvement au lieu du volume total de \(S\).</p>")
    + en_plus("l'oxydant en défaut (★)", r"<p><strong>L'oxydant en défaut.</strong> On oxyde le 2-méthylpropan-1-ol par du dichromate de potassium acidifié <strong>en défaut</strong>.</p>"
              r"<p>a) Donne la formule et le nom du produit.</p><p>b) Que donne-t-il avec la DNPH ? Avec le réactif de Schiff ?</p><p>c) Écris l'équation-bilan.</p>",
              r"<p>Alcool primaire, oxydant en défaut. Combien d'électrons sont cédés ?</p>",
              r"""<p>a) [[CH3-CH(CH3)-CHO]], <u>2-méthylpropanal</u>, un aldéhyde.</p>
<p>b) Précipité jaune avec la DNPH, coloration rose violacé avec le réactif de Schiff.</p>
<p>c) L'alcool cède 2 électrons :</p><p><u>\(\mathrm{3\,C_4H_{10}O+Cr_2O_7^{2-}+8\,H^+}\)</u></p><p><u>\(\mathrm{\longrightarrow3\,C_4H_8O+2\,Cr^{3+}+7\,H_2O}\)</u></p>
<p>C'est la même équation, en formules brutes, que pour le butan-2-ol. Seules les formules semi-développées font la différence.</p>"""),

    qcm("sortie", [
        (r"Un alcool ne fait pas changer la couleur du dichromate acidifié. Il est :",
         [r"primaire", r"secondaire", r"tertiaire"], 2,
         r"Son carbone fonctionnel n'a pas de H à perdre."),
        (r"Le propan-1-ol, avec un oxydant <strong>en excès</strong>, donne :",
         [r"le propanal", r"l'acide propanoïque", r"la propanone"], 1,
         r"Alcool primaire et oxydant en excès : directement l'acide carboxylique."),
        (r"Un produit donne un précipité jaune avec la DNPH, et rien avec le réactif de Schiff. C'est :",
         [r"une cétone", r"un aldéhyde", r"un acide carboxylique"], 0,
         r"La DNPH dit « aldéhyde ou cétone ». Schiff négatif élimine l'aldéhyde."),
        (r"Quand un alcool primaire devient un acide carboxylique, une molécule d'alcool cède :",
         [r"2 électrons", r"4 électrons", r"6 électrons"], 1,
         r"2 électrons pour l'aldéhyde ou la cétone, 4 pour l'acide."),
        (r"Pendant la réaction, la solution de dichromate passe :",
         [r"du violet à l'incolore", r"du vert à l'orange", r"de l'orange au vert"], 2,
         r"\(\mathrm{Cr_2O_7^{2-}}\) est orange, \(\mathrm{Cr^{3+}}\) est vert. Le violet, c'est le permanganate."),
    ]),
    a_retenir([
        r"Oxydation ménagée : la chaîne reste entière. L'alcool perd le H de [[OH]] et un H du carbone fonctionnel.",
        r"Primaire : aldéhyde si l'oxydant est en défaut, directement l'acide carboxylique s'il est en excès.",
        r"Secondaire : cétone. Tertiaire : rien, car il n'a pas de H à perdre.",
        r"Électrons cédés : 2 pour l'aldéhyde ou la cétone, 4 pour l'acide. Captés : 6 par \(\mathrm{Cr_2O_7^{2-}}\), 5 par \(\mathrm{MnO_4^-}\).",
        r"DNPH : aldéhyde ou cétone. Schiff, Fehling, Tollens : aldéhyde seulement. Acide : papier pH rouge.",
        r"Volume d'oxydant : je divise chaque quantité par son coefficient, puis j'écris l'égalité.",
    ]),
))
