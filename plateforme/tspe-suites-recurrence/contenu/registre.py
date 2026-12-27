from moteur.registre import Etape as E, Partie

PARTIES = [
    Partie(1, 'Bienvenue', "", [
        E('accueil', 'Comment utiliser ce parcours', None, "", statut="publie", acces='public'),
    ], cle='introduction'),
    Partie(2, 'Démonstration par récurrence', "", [
        E('at', "Test d'entrée : les suites de Première", 8, "", statut="publie", acces='inscrit'),
        E('a1', 'Le principe de récurrence', 20, "", statut="publie", acces='inscrit'),
        E('a2', 'Sommes et formules explicites', 30, "", statut="publie", acces='inscrit'),
        E('a3', 'Inégalités et encadrements', 30, "", statut="publie", acces='inscrit'),
        E('a4', 'Divisibilité', 18, "", statut="publie", acces='inscrit'),
        E('eval-a-cours', 'Évaluation de partie A : cours et démonstrations', 15, "", statut="publie", acces='inscrit'),
        E('eval-a-exos', 'Évaluation de partie A : exercices', 20, "", statut="publie", acces='inscrit'),
    ], cle='partie-a'),
    Partie(3, 'Suites bornées, suites monotones', "", [
        E('bt', "Test d'entrée : inégalités et dérivée", 8, "", statut="publie", acces='inscrit'),
        E('b1', 'Suites majorées, minorées, bornées', 25, "", statut="publie", acces='inscrit'),
        E('b2', 'Suites croissantes, suites décroissantes', 30, "", statut="publie", acces='inscrit'),
        E('b3', 'Les suites uₙ₊₁ = f(uₙ)', 30, "", statut="publie", acces='inscrit'),
        E('b4', 'Suites auxiliaires', 30, "", statut="publie", acces='inscrit'),
        E('b5', 'Deux problèmes type bac', 45, "", statut="publie", acces='inscrit'),
        E('eval-b-cours', 'Évaluation de partie B : cours et démonstrations', 15, "", statut="publie", acces='inscrit'),
        E('eval-b-exos', 'Évaluation de partie B : exercices', 25, "", statut="publie", acces='inscrit'),
    ], cle='partie-b'),
    Partie(4, 'Pour finir', "", [
        E('copie', 'Ce que le correcteur attend', 6, "", statut="publie", acces='inscrit'),
    ], cle='pour-finir'),
]
