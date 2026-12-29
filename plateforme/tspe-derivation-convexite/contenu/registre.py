from moteur.registre import Etape as E, Partie

PARTIES = [
    Partie(1, 'Bienvenue', "", [
        E('accueil', 'Comment utiliser ce parcours', None, "", statut="publie", acces='public'),
    ], cle='introduction'),
    Partie(2, 'Compléments sur la dérivation', "", [
        E('at', "Test d'entrée : la dérivation de Première", 8, "", statut="publie", acces='inscrit'),
        E('a1', 'Sommes, produits, quotients', 30, "", statut="publie", acces='inscrit'),
        E('a2', 'Du signe de la dérivée aux variations', 40, "", statut="publie", acces='inscrit'),
        E('a3', 'Composer deux fonctions', 20, "", statut="publie", acces='inscrit'),
        E('a4', 'Dériver une fonction composée', 40, "", statut="publie", acces='inscrit'),
        E('eval-a-cours', 'Évaluation de partie A : cours et démonstrations', 15, "", statut="publie", acces='inscrit'),
        E('eval-a-exos', 'Évaluation de partie A : exercices', 25, "", statut="publie", acces='inscrit'),
    ], cle='partie-a'),
    Partie(3, 'Convexité', "", [
        E('bt', "Test d'entrée : lire une courbe, comparer deux courbes", 8, "", statut="publie", acces='inscrit'),
        E('b1', 'Convexe ou concave : sécantes et tangentes', 30, "", statut="publie", acces='inscrit'),
        E('b2', 'Convexité et variations de la dérivée', 25, "", statut="publie", acces='inscrit'),
        E('b3', "Dérivée seconde et point d'inflexion", 40, "", statut="publie", acces='inscrit'),
        E('b4', 'Inégalités par la convexité', 25, "", statut="publie", acces='inscrit'),
        E('b5', 'Deux problèmes type bac', 45, "", statut="publie", acces='inscrit'),
        E('eval-b-cours', 'Évaluation de partie B : cours et démonstrations', 15, "", statut="publie", acces='inscrit'),
        E('eval-b-exos', 'Évaluation de partie B : exercices', 25, "", statut="publie", acces='inscrit'),
    ], cle='partie-b'),
    Partie(4, 'Pour finir', "", [
        E('copie', 'Ce que le correcteur attend', 6, "", statut="publie", acces='inscrit'),
    ], cle='pour-finir'),
]
