from moteur.registre import Etape as E, Partie

# Dynamique (slug physique-dynamique). Les clés ne changent JAMAIS, même en brouillon (PLAN-dynamique.md).
# Une étape rédigée passe en « publie » sur sa branche ; la plateforme la reçoit en brouillon et Alseny la publie.

PARTIES = [
    Partie(1, 'Les outils', "Cinq outils, une méthode, et comment choisir.", [
        E('outils', 'Les outils de la dynamique', 40,
          "Connaître les cinq outils, la méthode en cinq temps, et choisir le bon outil selon la question.",
          statut="publie"),
    ], cle='les-outils'),

    Partie(2, 'Chocs et mouvements rectilignes', "Choc mou, choc élastique, recul ; plans et chute libre.", [
        E('chocs', 'Chocs et recul', 40, "Trouver les vitesses juste après un choc mou, un choc élastique (de face ou au billard) ou un tir, et enchaîner avec la suite.", ['outils'],
          statut="publie"),
        E('rectilignes', 'Mouvements rectilignes', 50,
          "Plan horizontal, plan incliné avec et sans frottement, chute libre et lancer vertical.", ['outils'],
          statut="publie"),
    ], cle='chocs-et-rectilignes'),

    Partie(3, 'Mouvements circulaires', "Pendule, piste creuse, dôme et looping.", [
        E('circulaires-1', 'Mouvements circulaires (1)', 50,
          "Le pendule, puis la piste creuse : la vitesse par l'énergie cinétique, la force par le TCI sur la normale.",
          ['rectilignes'],
          statut="publie"),
        E('circulaires-2', 'Mouvements circulaires (2)', 50,
          "Quand l'objet peut quitter le cercle : le dôme, le looping, la condition de contact.", ['circulaires-1'],
          statut="publie"),
    ], cle='circulaires'),

    Partie(4, 'Champs uniformes', "Projectile dans le champ de pesanteur, particule dans un champ électrique.", [
        E('projectile', 'Le projectile', 50,
          "Tir oblique, tir horizontal, portée, flèche, obstacle, cible, rencontre, tir au-dessus d'un plan incliné.",
          ['rectilignes'],
          statut="publie"),
        E('particule-e', 'Particule dans un champ électrique', 50,
          "Accélération, déviation, condition de sortie, écran, entrée oblique, sphère soumise à g et E.",
          ['projectile'],
          statut="publie"),
    ], cle='champs-uniformes'),

    Partie(5, 'Solides reliés et chute dans un fluide', "Fil et poulie, remorque, véhicule accéléré ; vitesse limite.", [
        E('solides-relies', 'Solides reliés', 40,
          "Fil et poulie, remorque, fil coupé, pendule dans un véhicule qui accélère.", ['rectilignes'],
          statut="publie"),
        E('chute-fluide', 'Chute dans un fluide', 40,
          "Archimède, frottement fluide, équation différentielle, vitesse limite, temps caractéristique.",
          ['rectilignes'],
          statut="publie"),
    ], cle='relies-et-fluide'),

    Partie(6, 'Vers le bac', "Problèmes qui enchaînent les situations, puis deux évaluations.", [
        E('problemes-bac', 'Problèmes type bac', 60,
          "Plan, piste, projectile ; pendule, choc, projectile ; accélération, déviation, écran.",
          ['chocs', 'circulaires-2', 'particule-e'],
          statut="publie"),
        E('evaluation-1', 'Évaluation 1 (entraînement)', 120, "Tout le chapitre, comme un devoir de deux heures.",
          ['problemes-bac'],
          statut="publie"),
        E('evaluation-2', 'Évaluation 2 (contrôle)', 120, "Tout le chapitre, quelques jours plus tard.",
          ['evaluation-1'],
          statut="publie"),
    ], cle='vers-le-bac'),
]
