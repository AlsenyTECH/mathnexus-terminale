from moteur.registre import Etape as E, Partie

# Chimie organique (slug chimie-organique). Les clés ne changent JAMAIS, même en brouillon (PLAN-chimie.md).
# Une étape rédigée passe en « publie » sur sa branche ; la plateforme la reçoit en brouillon et Alseny la publie.

PARTIES = [
    Partie(1, 'Alcools et amines', "Reconnaître, nommer, fabriquer, puis identifier.", [
        E('alcools', 'Les alcools', 45,
          "Reconnaître un alcool, donner sa classe et son nom, le fabriquer par hydratation, le déshydrater, calculer une masse avec un rendement.",
          statut="publie"),
        E('oxydation', "L'oxydation ménagée", 50,
          "Écrire et équilibrer l'oxydation d'un alcool, et retrouver l'alcool grâce aux tests.", ['alcools'],
          statut="publie"),
        E('amines', 'Les amines', 35, "Donner la classe et le nom d'une amine, expliquer pourquoi c'est une base.", ['alcools']),
    ], cle='alcools-et-amines'),

    Partie(2, 'Acides carboxyliques et dérivés', "Des acides aux arômes, aux médicaments et au savon.", [
        E('acides-derives', "Acides carboxyliques, chlorures d'acyle, anhydrides", 45,
          "Nommer un acide et ses dérivés, passer de l'un à l'autre, dire pourquoi on s'en sert.", ['oxydation']),
        E('esters', 'Estérification et hydrolyse', 50,
          "Fabriquer un ester de trois façons, comparer les réactions, calculer un rendement.", ['acides-derives']),
        E('amides', 'Les amides', 35, "Fabriquer un amide avec un dérivé d'acide, ou en chauffant un sel.", ['amines', 'acides-derives']),
        E('saponification', 'La saponification', 40,
          "Écrire la saponification d'un ester et d'un corps gras, calculer une masse de savon.", ['esters']),
    ], cle='acides-et-derives'),

    Partie(3, 'Vers le bac', "Identifier un composé, choisir la bonne réaction, puis deux évaluations.", [
        E('bac-organique', 'Problèmes type bac', 60, "Identifier un composé, puis choisir la bonne synthèse.",
          ['saponification', 'amides']),
        E('evaluation-1', 'Évaluation 1 (entraînement)', 120, "Tout le chapitre, comme un devoir de deux heures.", ['bac-organique']),
        E('evaluation-2', 'Évaluation 2 (contrôle)', 120, "Tout le chapitre, quelques semaines plus tard.", ['evaluation-1']),
    ], cle='vers-le-bac'),
]
