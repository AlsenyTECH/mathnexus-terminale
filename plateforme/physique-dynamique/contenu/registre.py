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
        E('chocs', 'Chocs et recul', 40, "Trouver les vitesses juste après un choc mou, un choc élastique ou un tir, et enchaîner avec la suite.", ['outils'],
          statut="publie"),
        E('rectilignes', 'Mouvements rectilignes', 45,
          "Plan horizontal, plan incliné avec et sans frottement, chute libre et lancer vertical.", ['outils']),
    ], cle='chocs-et-rectilignes'),

    Partie(3, 'Mouvements circulaires', "Repère de Frenet, arcs en creux et en bosse, looping, cercle horizontal.", [
        E('circulaires-1', 'Mouvements circulaires (1)', 45,
          "Frenet, arc en creux, quart de cercle, arc montant, arc avec frottement, pendule simple.",
          ['rectilignes']),
        E('circulaires-2', 'Mouvements circulaires (2)', 45,
          "Arc en bosse et décollage, looping, pendule conique, virage.", ['circulaires-1']),
    ], cle='circulaires'),

    Partie(4, 'Champs uniformes', "Projectile dans le champ de pesanteur, particule dans un champ électrique.", [
        E('projectile', 'Le projectile', 50,
          "Tir oblique, tir horizontal, portée, flèche, obstacle, cible, rencontre, tir au-dessus d'un plan incliné.",
          ['rectilignes']),
        E('particule-e', 'Particule dans un champ électrique', 50,
          "Accélération, déviation, condition de sortie, écran, entrée oblique, sphère soumise à g et E.",
          ['projectile']),
    ], cle='champs-uniformes'),

    Partie(5, 'Solides reliés et chute dans un fluide', "Fil et poulie, remorque, véhicule accéléré ; vitesse limite.", [
        E('solides-relies', 'Solides reliés', 40,
          "Fil et poulie, remorque, fil coupé, pendule dans un véhicule qui accélère.", ['rectilignes']),
        E('chute-fluide', 'Chute dans un fluide', 40,
          "Archimède, frottement fluide, équation différentielle, vitesse limite, temps caractéristique.",
          ['rectilignes']),
    ], cle='relies-et-fluide'),

    Partie(6, 'Vers le bac', "Problèmes qui enchaînent les situations, puis deux évaluations.", [
        E('problemes-bac', 'Problèmes type bac', 60,
          "Plan, piste, projectile ; pendule, choc, projectile ; accélération, déviation, écran.",
          ['chocs', 'circulaires-2', 'particule-e']),
        E('evaluation-1', 'Évaluation 1 (entraînement)', 120, "Tout le chapitre, comme un devoir de deux heures.",
          ['problemes-bac']),
        E('evaluation-2', 'Évaluation 2 (contrôle)', 120, "Tout le chapitre, quelques jours plus tard.",
          ['evaluation-1']),
    ], cle='vers-le-bac'),
]
