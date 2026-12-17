# Sources de la vidéo d'accueil (version « tuto »)

- `notre.tex` : le sujet fil rouge mis en page comme une feuille de bac (compilé en image pour la vidéo).
- `scene.py` : la mise en scène (caméra, surlignages, notes de marge), calée sur les mots de la narration
  (`mots.json`, obtenu par transcription de la prise de voix). Écrit `scene.json`.
- `film.html` + `filmer.js` : la page filmée image par image (30 images/s), puis assemblée avec ffmpeg et la voix.
- Feuilles utilisées : sujets officiels du bac S2 2022, 2021 et 2019 (séries S2-S2A-S4-S5, 1er groupe), page du problème.

Les chemins des scripts sont ceux de la session de fabrication : à adapter pour les relancer.
