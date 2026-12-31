# Parcours Dynamique (TS2) : plan, règles et état

Dossier : `plateforme/physique-dynamique` (slug `physique-dynamique`). Il réunit P2 et P3. `physique-p2-dynamique` n'est pas
modifié : on y reprend seulement les bons exercices.

## Plan (clé : contenu)

1. **outils** : principe d'inertie, TCI, actions réciproques, TEC, énergie mécanique, quantité de mouvement ; méthode (système,
   référentiel, bilan des forces, loi, projection) ; quel outil choisir selon la question.
2. **chocs** : choc mou, choc élastique, recul d'une arme.
3. **rectilignes** : plan horizontal (traction, freinage), plan incliné (descente, montée, avec et sans frottement), chute libre
   et lancer vertical.
4. **circulaires-1** : Frenet, arc en creux, quart de cercle descendant, arc montant, arc avec frottement, pendule simple.
   **circulaires-2** : arc en bosse et décollage, looping, cercle horizontal (pendule conique, virage).
5. **projectile** : tir oblique depuis le sol ou une hauteur, tir horizontal, portée, flèche, obstacle, cible, rencontre de deux
   mobiles, tir au-dessus d'un plan incliné.
6. **particule-e** : E parallèle à v0 (accélération), E perpendiculaire à v0 (déviation, condition de sortie, écran), entrée
   oblique, sphère soumise à g et E.
7. **solides-relies** : fil et poulie, remorque, fil coupé, pendule dans un véhicule qui accélère.
8. **chute-fluide** : Archimède, frottement fluide, équation différentielle, vitesse limite, temps caractéristique.
9. **problemes-bac** : enchaînements (plan incliné, piste, projectile ; pendule, choc, projectile ; accélération, déviation,
   écran). Puis **evaluation-1** et **evaluation-2** (2 h chacune).

## Règles

- Cours court. Une fiche par cas : schéma des forces, ce que je cherche, outil, résultat, piège, un exemple corrigé.
  Démonstrations dans un volet à déplier.
- **Chaque étape commence par le réflexe de l'étape 1** : « Que me demande-t-on, et quel outil je prends ? », avec le tableau de
  choix (figure `outils-choisir`). On part d'une question concrète ; l'outil arrive quand la question l'exige, jamais avant.
- Exception pour l'étape `outils` : le cours est le trajet d'un chariot, en cinq questions, et les fiches sont un simple
  aide-mémoire, sans exemple.
- **L'objectif d'abord, dans le cours et au début de chaque vidéo** (Alseny, 25/12/2026) : où l'on va, pourquoi, comment, et à quel
  chapitre sert l'outil. L'élève doit savoir ce qu'on fait et pourquoi.
- **Rien sans justification** : projeter sur (Ox) et (Oy) ; dire pourquoi un terme est nul (v_A = 0, réaction perpendiculaire,
  hauteur nulle) ; montrer d'où vient h (sin α = h/AB).
- **Montrer les deux façons** quand il y en a deux : durée par a = Δv/Δt ou par l'équation horaire ; vitesse par le TEC (méthode
  habituelle en TS2, en premier) ou par l'énergie mécanique.
- Toute grandeur nouvelle est expliquée avec des mots avant sa formule (quantité de mouvement : masse × vitesse, l'élan).
- Par étape : un exercice guidé avec indices, puis des exercices seul, dont un type bac.
- Un schéma TikZ pour chaque cas. Tous les calculs contrôlés par un script dans `outils/`.
- Programme S2 seulement : pas de dynamique de rotation (S1). Prendre g = 10 m/s², sauf sujet de bac.
- Sources : documents du projet et Drive (Terminale S2 / SCIENCES PHYSIQUES). S'en inspirer sans recopier.
- Les clés des étapes ne changent jamais.
- **Vidéos : des tutos au tableau, comme ceux des probabilités de la prépa** (demande d'Alseny, 25/12/2026). Un ou plusieurs par
  étape, 4 à 5 min chacun, placés dans le cours à l'endroit qu'ils expliquent. Rythme lent (`lent=True`), « En résumé » à la fin.
  Fabrique : `outils/video/` (copie de celle du parcours prépa, avec piste, chariots, sols et jauges en plus). Voix gratuite
  Henri (`--edge`) ; la voix d'Alseny se branche avec `--voix narration.mp3`.
- Montrer le contenu à Alseny avant de pousser. Puis branche, pull request, étape en « publie » pour qu'il la relise en brouillon
  dans l'app, et mise à jour de ce fichier.

## Format court (Alseny, 30/12/2026) : étape pilote `rectilignes` validée par Alseny le 30/12/2026, à appliquer partout

- **On explique à fond une seule fois.** Une étape = une situation modèle, puis les cas voisins en trois lignes : ce qui change, ce que
  cela donne, le piège (`variante` dans `_fiches.py`, exemple corrigé dans un volet).
- **Vidéo** : un seul problème suivi du début à la fin, chaque terme questionné avant d'être écrit (pourquoi il est nul, d'où vient mgh,
  comment on trouve h, où se place l'angle), les nombres à la fin. 5 à 10 min ; ce qui est déjà expliqué ailleurs se rappelle en une phrase.
  **Une seule vidéo par sujet** (Alseny, 30/12/2026) : ne jamais refaire les forces, l'axe et l'angle dans une deuxième vidéo ; après la
  situation modèle, passer toutes les situations du sujet en revue par transformation (rampe → vers le haut → sol plat → corde → chute libre).
  **À chaque nouveau schéma, réécrire toute la routine** (Alseny, 30/12/2026, « un élève moyen ») : TCI avec les forces du schéma, projection sur Ox,
  projection sur Oy, terme par terme dans l'ordre des forces (zéros compris), puis a. Donner les formules utiles a = Δv/Δt et a = Δ(v²)/(2d).
  Fabrique : `outils/video/prof.py`. Voix Henri, paragraphes entiers, -12 % (gardée par Alseny).
- **Pratiquer** : un exercice guidé court, puis deux exercices seul (un ★★, un type bac). Le reste en facultatif (`en_plus`).
- **Facultatif** : tir au-dessus d'un plan incliné, particule qui entre de travers, pendule dans un véhicule, pendule conique, virage
  (absents des 19 sujets de bac S2 du projet). `solides-relies` : étape courte, « complément ».
- Évaluation 1 à la fin du chapitre ; évaluation 2 en révision, quelques semaines plus tard.

## État

| Clé | Étape | Texte | Calculs contrôlés | Script vidéo | Vidéo | Statut dans le registre |
|---|---|---|---|---|---|---|
| outils | Les outils de la dynamique | validé par Alseny le 25/12/2026 | `outils/verif_dynamique_outils.py` | `outils/video/tutos/dyn-outils-1.py` à `-3.py` | 3 tutos validés | publie (à relire en brouillon dans l'app) |
| chocs | Chocs et recul | **format court** le 30/12/2026, à relire par Alseny dans l'app | `outils/verif_dynamique_chocs.py` | `outils/video/tutos/dyn-choc.py` (avec `prof.py`) | `dyn-choc.mp4`, 5 min 37, à relire | publie (brouillon dans l'app) |
| rectilignes | Mouvements rectilignes | **format court** écrit le 30/12/2026, validé par Alseny le 30/12/2026 | `outils/verif_dynamique_suite.py` | `outils/video/tutos/dyn-mouvements-rectilignes.py` (avec `prof.py`) | `dyn-mouvements-rectilignes.mp4` (10 min 22), remplace `dyn-rectilignes-1` et `-2`, validée le 30/12/2026 | publie (brouillon dans l'app) |
| circulaires-1 | Mouvements circulaires (1) | **format court** écrit le 30/12/2026, à valider par Alseny dans l'app | `outils/verif_dynamique_suite.py` | `outils/video/tutos/dyn-cercle-creux.py` (avec `prof.py`) | `dyn-cercle-creux.mp4`, 10 min 17, à relire | publie (brouillon dans l'app) |
| circulaires-2 | Mouvements circulaires (2) | **format court** écrit le 30/12/2026, à valider par Alseny dans l'app | `outils/verif_dynamique_suite.py` | `outils/video/tutos/dyn-cercle-bosse.py` (avec `prof.py`) | `dyn-cercle-bosse.mp4`, 6 min 45, à relire | publie (brouillon dans l'app) |
| projectile | Le projectile | **format court** le 30/12/2026, à relire par Alseny dans l'app | `outils/verif_dynamique_suite.py` | `outils/video/tutos/dyn-tir.py` (avec `prof.py`) | `dyn-tir.mp4`, 4 min 58, à relire | publie (brouillon dans l'app) |
| particule-e | Particule dans un champ électrique | **format court** le 30/12/2026, à relire par Alseny dans l'app | `outils/verif_dynamique_suite.py` | `outils/video/tutos/dyn-champ-e.py` (avec `prof.py`) | `dyn-champ-e.mp4`, 4 min 33, à relire | publie (brouillon dans l'app) |
| solides-relies | Solides reliés | **format court** le 30/12/2026, à relire par Alseny dans l'app | `outils/verif_dynamique_suite.py` | `outils/video/tutos/dyn-poulie.py` (avec `prof.py`) | `dyn-poulie.mp4`, 4 min 31, à relire | publie (brouillon dans l'app) |
| chute-fluide | Chute dans un fluide | **format court** le 30/12/2026, à relire par Alseny dans l'app | `outils/verif_dynamique_suite.py` | `outils/video/tutos/dyn-fluide.py` (avec `prof.py`) | `dyn-fluide.mp4`, 4 min 12, à relire | publie (brouillon dans l'app) |
| problemes-bac | Problèmes type bac | **format court** le 30/12/2026, à relire par Alseny dans l'app | `outils/verif_dynamique_suite.py` | `outils/video/tutos/dyn-bac.py` (avec `prof.py`) | `dyn-bac.mp4`, 2 min 57, à relire | publie (brouillon dans l'app) |
| evaluation-1 | Évaluation 1 (entraînement) | écrit le 26/12/2026, à valider par Alseny dans l'app | `outils/verif_dynamique_suite.py` | sans vidéo | — | publie (brouillon dans l'app) |
| evaluation-2 | Évaluation 2 (contrôle) | écrit le 26/12/2026, à valider par Alseny dans l'app | `outils/verif_dynamique_suite.py` | sans vidéo | — | publie (brouillon dans l'app) |

## Décisions

- 26/12/2026 (Alseny) : `physique-dynamique` remplace `physique-p2-dynamique`, qui n'est plus envoyé à l'app (retiré de
  `plateforme.yml`). Le dossier reste dans le dépôt : rien n'est effacé.
- 26/12/2026 (Alseny) : toute la dynamique est envoyée en brouillon, il relit et valide dans l'app. Les textes d'abord, les vidéos
  ensuite.
- 26/12/2026 (Alseny) : les vidéos sont faites et insérées sans attendre la relecture (« s'il y a des soucis, je corrigerai »).

- 30/12/2026 (Alseny) : on continue étape par étape avec ce format (circulaires, puis chocs, projectile, particule, solides reliés, chute dans un
  fluide, problèmes). Une fois la dynamique épuisée, retour sur la cinématique pour voir ce qu'il faut changer.

- 31/12/2026 : toutes les étapes de cours sont au format court ; la dynamique s'arrête là. La gravitation (`PLAN-gravitation.md`) et la chimie (`PLAN-chimie.md`) se font
  dans d'autres conversations (demande d'Alseny). Reste : relecture, évaluations inchangées, puis retour sur la cinématique au format court (7 étapes, `PLAN-cinematique.md`).
- 31/12/2026 (Alseny, relecture de la v12) : ajouter le choc élastique à deux dimensions (billard) ; donner les expressions littérales avant les nombres partout ; figures qui
  montrent la grandeur cherchée ; projectile refait avec les constantes d'intégration et la deuxième façon directe ; questions écrites à l'écran dans les vidéos ; « M. » corrigé.
  Les neuf vidéos `dyn-*` au format court ont été refaites. Formules contrôlées par `outils/verif_dynamique_litteral.py`.
- Règles communes à tous les parcours : `METHODE-PARCOURS.md`.

## Technique

- Moteur : celui de `.github/workflows/plateforme.yml` (v0.5.0, format 3). Les exercices suivis et graphiques du format 4
  demandent la v0.7.0 : ne pas les utiliser tant que le dépôt n'y est pas passé.
- Le moteur refuse un paquet sans aucune étape en « publie » : ne pas fusionner le parcours avec tout en brouillon.
- `contenu/_fiches.py` : `fiche`, `memo`, `volet`, `guide`, `copie`, à réutiliser dans chaque étape. `figures/_preambule.tex` : une
  couleur par force.
