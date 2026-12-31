# Méthode des parcours de sciences physiques (TS2)

À lire au début de toute conversation qui écrit un parcours. Validé par Alseny le 30/12/2026 sur la dynamique.

## Ce que veut Alseny

- **Pédagogie d'abord, pour un élève moyen.** On n'aligne jamais des résultats : chaque terme est questionné avant d'être écrit (d'où il vient,
  pourquoi il est nul, quel côté du triangle). Une grandeur nouvelle se comprend avec des mots avant sa formule.
- **Une seule vidéo par sujet** : une situation expliquée à fond, puis on la transforme pour passer tous les cas en revue. Rien n'est répété.
- **À chaque nouveau schéma, la routine complète est réécrite** (en mécanique : forces, TCI, projection sur chaque axe terme par terme, zéros compris).
- **Le juste milieu** : 4 à 10 min de vidéo, 40 à 50 min par étape. Essentiel bien dit, bon rythme ; le reste en facultatif.
- **Les lettres d'abord, les nombres à la fin** (31/12/2026), à l'écrit comme en vidéo : chaque grandeur a son expression littérale soulignée ou encadrée, puis
  seulement l'application numérique. Jamais un mélange des deux dans une même suite de lignes : certains exercices ne demandent que l'expression.
- **Une primitive s'écrit avec sa constante** (C1, C2, puis C3, C4), trouvée par les conditions initiales. Les vecteurs s'écrivent avec une accolade. La formule directe
  (½at² + v₀t + x₀ sur chaque axe) vient ensuite, comme deuxième façon.
- **La figure montre ce qu'on cherche**, en rose (style `cherche` du préambule, avec « ? ») : hauteur, distance, angle. Un élève qui n'a pas vu la vidéo doit comprendre
  l'écrit seul. Si la figure des forces est chargée, on fait une figure à part pour la géométrie (`circ-montee-h`, `rect-descente-h`…).
- **Aucune formule sans son origine** (31/12/2026) : on part de la relation connue, on isole, on obtient la formule, puis un mini-exemple chiffré. Elle est rappelée là où on s'en sert,
  même si elle a été vue plus haut. Une lettre n'a qu'un sens : `n` seul = nombre de carbones, les moles portent un indice (`n_alcool`, `n_CO2`).
- **Condensé et pratique** (31/12/2026) : une idée par ligne, avec un mot-clé (`points(...)`, `serre(...)`), pas de résultat répété après la copie, pas de grands blancs.
  En chimie, `M()` resserre les titres et les formules isolées (`contenu/_molecules.py`).
- Montrer les deux façons quand il y en a deux. TEC d'abord en TS2 (l'énergie mécanique sert rarement). g = 10 m/s² en dynamique.
- Programme officiel S2 seulement : https://officedubac.sn/wp-content/uploads/2026/01/Programme_Sciences-Physiques_Tle_LS.pdf
- Sources du projet (Wahab Diop, fascicules, annales) = inspiration ; énoncés réécrits, jamais recopiés. Calculs contrôlés par un script `outils/verif_*.py`.
- Carte blanche : tout part en brouillon dans l'app, il relit et publie lui-même. Voix actuelle : Henri, -12 % (sa propre voix viendra plus tard).

## Une étape

`etape(qcm entrée, comprendre, cas voisins, guide, seul, qcm sortie, à retenir)`, avec les briques de `plateforme/physique-dynamique/contenu/_fiches.py` :

1. **Comprendre** : l'accroche (une situation, une question), `video(...)`, la ou les formules (`retenir`), puis la situation modèle rédigée (`copie` ou `modele`).
2. **Cas voisins** : `variante` (ce qui change / ce que cela donne / le piège) ou `cas` ; exemple corrigé replié. Cas rares dans `volet("Pour aller plus loin (facultatif)…")`.
3. **Avec un guide** : `guide_court(enonce, questions, garde=3)`.
4. **Seul** : un exercice ★★ et un type bac ; les autres en `en_plus`.

Sur téléphone : une équation par ligne, pas de longue égalité en ligne. Les clés des étapes et le slug ne changent jamais.

## Une vidéo (`outils/video/prof.py`)

Paragraphes entiers, gestes placés dans la phrase juste avant le mot. Formules à gauche (x de 40 à 640), schéma à droite (x de 640 à 1260), y de 95 à 640.
Dessins : `ligne` (qui se trace, `fond=` pour remplir), `vec` (vecteur nommé), `lettre`, `disque`, `mobile` + `suit` (animation, `echant(f, a, b)`), `table`/`cellule`
(la ligne 0 est l'en-tête), `formule`, `ecrire`, `efface` ; schémas vivants `pente`, `zoom`, `cercle`. Modèles courts : `tutos/dyn-tir.py`, `dyn-choc.py`, `dyn-fluide.py`.
**La question traitée est toujours écrite à l'écran** : `T.question("Question 1 : …")` après `T.section(...)` la met en haut, à la place du titre, jusqu'à la suivante.
Ne jamais finir une phrase par « M. » (la voix lit « monsieur ») : écrire « le point M du schéma ».
KaTeX : `{\vec v}^{\,\prime}`, jamais `\vec v\,'`. Lire les symboles en toutes lettres dans la voix.

    python3 prof.py tutos/X.py --images /tmp/x && python3 ../controle/planche.py /tmp/x 1 40 /tmp/planche.png   # regarder CHAQUE paragraphe
    python3 prof.py tutos/X.py                                                                                  # rendu : environ 4 min, deux en parallèle possibles

**Chimie** (31/12/2026) : `molecule(p, x, y, atomes, liens)` pose une formule semi-développée dont chaque morceau a son nom ; `bouge` déplace un groupe, `casse` barre une
liaison, `liaison(…, double=True)` se casse à moitié en effaçant `id + "b"`. Modèles : `tutos/chi-alcools.py`, `chi-oxydation.py`. Ne pas donner à une liaison le nom d'un atome (`uo` serait l'atome o de la molécule u). Dans la voix, écrire « O H », « C H trois », et dire les noms plutôt que les formules.
Dans le texte des étapes, `[[CH3-CH(OH)-CH3]]` devient la formule en couleur (`contenu/_molecules.py`) : le site ne connaît pas `\textcolor`.

## Installation dans une nouvelle session

    git clone https://github.com/AlsenyTECH/mathnexus-terminale && git clone https://github.com/AlsenyTECH/mathnexus-moteur
    python3 -m venv /home/claude/v5 && (cd mathnexus-moteur && git checkout 5e08ad637a9466495824e2bdd330dfb0bfd82d1e && /home/claude/v5/bin/pip install .)
    pip install --break-system-packages edge-tts soundfile numpy pillow playwright
    export NODE_PATH=$(npm root -g) CHROME=/usr/bin/google-chrome PYTHONDONTWRITEBYTECODE=1   # adapter le chemin de Chrome
    # outils/video a besoin de node_modules (commander, katex) : npm install dans outils/video. Ne jamais les ajouter au dépôt.

    /home/claude/v5/bin/moteur verifier --dossier plateforme/X
    /home/claude/v5/bin/moteur construire --dossier plateforme/X --sortie /tmp/site && python3 outils/controle/telephone.py "Premier titre de l'étape"

## Envoi

Branche `contenu/…`, demande de fusion par l'API (`gh api repos/AlsenyTECH/mathnexus-terminale/pulls -f title -f head -f base -f body`), `bash outils/controle/ci.sh`,
puis fusion si tout est vert. Chaque poussée crée une version **brouillon** dans l'app ; les vidéos ne sont servies qu'une fois sur `main`.
Un nouveau parcours doit être ajouté à la ligne `dossiers:` de `.github/workflows/plateforme.yml`. Lancer les commandes `gh` après `add_repo` en écriture.
