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
