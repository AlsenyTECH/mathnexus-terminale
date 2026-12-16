# Le parcours pour la plateforme MathNexus

Chaque dossier est un parcours au format du moteur (`AlsenyTECH/mathnexus-moteur`), migré le 07/12/2026 depuis
le paquet déjà préchargé sur la plateforme avec `moteur importer` :

- `contenu/etapes/<clé>.html` : le texte de chaque étape, **tel quel** (aucune réécriture) ;
- `contenu/registre.py` : parties et étapes, avec les **mêmes clés** que sur la plateforme (la progression des
  élèves y est accrochée : ne jamais les changer) ; `cles.lock` les garde ;
- `parcours.toml` : identité (slug, matière, thème, couverture).

Les pages du site (GitHub Pages) restent la source de travail pour l'instant ; pour mettre à jour la plateforme,
modifier le fichier de l'étape ici, puis pousser : la tâche « Plateforme » construit le paquet (contrôlé par la
plateforme) et, si le secret `MATHNEXUS_CLE_DEPLOIEMENT` existe, l'envoie en brouillon.

## Les figures (TikZ fixes)

Les étapes réécrites n'ont plus de graphique à curseur : leurs figures sont écrites en **TikZ** (courbes, asymptotes,
tableaux de signes et de variation avec `tkz-tab`), comme dans un manuel.

- `<slug>/figures/_preambule.tex` : le style commun (couleurs MathNexus, repère, tableaux) ;
- `<slug>/figures/<nom>.tex` : une figure = un environnement `tikzpicture` ;
- `<slug>/figures/<nom>.svg` : l'image compilée, **committée** (la tâche « Plateforme » n'a pas besoin de LaTeX) ;
- dans le cours : `figure("<nom>", alt="…", legende="…")` de `contenu/_figures.py`, qui met l'image dans l'étape
  (URL `data:image/svg+xml`, acceptée par le contrôle de la plateforme) : rien à téléverser, lisible hors ligne.

Après avoir modifié une figure (il faut `pdflatex`, et `pdftocairo` ou `dvisvgm`) :

```bat
python outils\figures.py plateforme\etude-de-fonction            :: compile les figures modifiées
python outils\figures.py plateforme\etude-de-fonction --verifier :: dit si une image est en retard sur sa source
```

Pour l'instant, le PDF du moteur écrit « Figure en ligne » à la place de l'image (à faire dans le moteur : reprendre
la source TikZ).

En local :

```bat
pip install "mathnexus-moteur @ git+https://github.com/AlsenyTECH/mathnexus-moteur@v0.6.0"
moteur paquet --dossier plateforme\<slug>
moteur pdf --dossier plateforme\<slug>
```
