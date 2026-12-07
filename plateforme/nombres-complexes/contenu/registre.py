from moteur.registre import Etape as E, Partie

PARTIES = [
    Partie(1, 'Bienvenue', "", [
        E('accueil', 'Comment utiliser ce parcours', None, "", statut="publie", acces='public'),
    ], cle='introduction'),
    Partie(2, 'La forme algébrique', "", [
        E('carte', "La carte d'un exercice de bac", 6, "", statut="publie", acces='inscrit'),
        E('algebrique', 'Calculer avec la forme algébrique', 16, "", statut="publie", acces='inscrit'),
        E('conjugue', 'Le conjugué et les quotients', 14, "", statut="publie", acces='inscrit'),
        E('plan', 'Le plan complexe : points et vecteurs', 14, "", statut="publie", acces='inscrit'),
        E('eval-p1', 'Évaluation de la partie 1', 45, "", statut="publie", acces='inscrit'),
    ], cle='partie-1'),
    Partie(3, 'Les équations', "", [
        E('racines', "Les racines carrées d'un complexe", 14, "", statut="publie", acces='inscrit'),
        E('second-degre', "L'équation du second degré", 14, "", statut="publie", acces='inscrit'),
        E('polynomes', 'Les équations de degré 3', 16, "", statut="publie", acces='inscrit'),
        E('eval-p2', 'Évaluation de la partie 2', 50, "", statut="publie", acces='inscrit'),
    ], cle='partie-2'),
]
