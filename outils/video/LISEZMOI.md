# Les tutos vidéo de Terminale

Même fabrique que les tutos du parcours prépa (dépôt `parcours-algebre-lineaire`, `outils/video`), avec des objets de physique.
Un tuto est un fichier Python de `tutos/` : une réplique dite par la voix, et les gestes faits au tableau pendant qu'elle est dite.

    cd outils/video && npm install && npm install --no-save playwright && pip install edge-tts soundfile numpy
    python3 tuto.py tutos/dyn-outils-1.py --brouillon /tmp/images   # une image par réplique, pour contrôler la mise en page
    python3 tuto.py tutos/dyn-outils-1.py --edge                    # la vidéo et ses sous-titres, dans videos/
    python3 tuto.py tutos/dyn-outils-1.py --texte                   # le texte à lire, pour enregistrer une vraie voix

`CHROME=/chemin/chrome` utilise un Chrome déjà installé.

Différences avec la version prépa : gestes `piste`, `roule`, `poly`, `chariot`, `jauges` ; dans une longue réplique, chaque geste
suit la phrase où il tombe (`a` est une fraction du texte entier) ; une image fixe n'est pas recapturée.

`dynamique.py` : gestes communs aux tutos de dynamique (objectif, question, pente en gros plan, résumé).

`cours.py` : la couche à utiliser pour un nouveau tuto (une étape = un tuto). `Lecon(nom, titre, parcours=…)`, puis `objectif`, `choix`
(tableau de choix), `page` (tableau neuf, avec une figure SVG du cours à droite), `l` (une phrase et ses lignes au tableau), `atoi`,
`resume`. Modèles : `tutos/dyn-*.py` et `tutos/cin-*.py`.

    python3 controle.py tutos/cin-outils.py /tmp/planche.png        # durée estimée, formules fausses, débordements, planche des pages

Gestes ajoutés : `mobile` (balle, point, caisse, bus, moto, bonhomme ; `ancre` dessine un fil), `suit` (le mobile suit une liste de
points calculés, avec ou sans trace), `image` (une figure du cours). En KaTeX, écrire `{\vec v_1}'` et jamais `\vec v_1\,'`.

**`prof.py` : la façon de faire validée le 30/12/2026, à utiliser pour toute nouvelle vidéo.** Un seul problème, un schéma vivant qui reste
à l'écran (`pente`, `zoom`, réglés par `regle`), une équation dont on surligne puis barre les termes (`surligne`, `barre`), et une voix lue
par paragraphes entiers. Un geste se place dans la phrase, juste avant le mot où il doit tomber. Modèles : `tutos/dyn-mouvements-rectilignes.py` (une seule vidéo par sujet : une situation à fond, puis ses transformations).

    python3 prof.py tutos/dyn-mouvements-rectilignes.py --images /tmp/x      # une image par paragraphe
    python3 prof.py tutos/dyn-mouvements-rectilignes.py                      # la vidéo et ses sous-titres

Schéma vivant du cercle : `cercle(id, th=…, …)` (`dessineCercle` dans `tableau.html`). `th` est l'angle depuis la verticale du bas, positif à gauche ;
fil (`fil`), piste creuse (`pi`, `p1`, `p2`), dôme (`bo`, avec `sens=-1`, `rs=-1`, `haut=1`), rampe d'élan (`ra`). Modèles : `tutos/dyn-cercle-creux.py`, `-bosse.py`.

Dessins simples (`prof.py`) : `ligne`, `vec`, `lettre`, `disque`, `mobile`, `suit`, `echant`. Résumé et modèles : `METHODE-PARCOURS.md`, à la racine.
