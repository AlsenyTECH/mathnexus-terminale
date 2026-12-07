from moteur.registre import Etape as E, Partie

PARTIES = [
    Partie(1, 'Bienvenue', "", [
        E('accueil', 'Comment travailler', None, "", statut="publie", acces='public'),
    ], cle='introduction'),
    Partie(2, "Centre d'inertie et référentiels", "", [
        E('p2-a1', "Centre d'inertie et quantité de mouvement", None, "", statut="publie", acces='inscrit'),
        E('p2-a2', "Référentiels galiléens et principe de l'inertie", None, "", statut="publie", acces='inscrit'),
        E('p2-eval-a', 'Évaluation de la partie A', None, "", statut="publie", acces='inscrit'),
    ], cle='partie-a'),
    Partie(3, "Le théorème du centre d'inertie", "", [
        E('p2-b1', "Le théorème du centre d'inertie et sa méthode", None, "", statut="publie", acces='inscrit'),
        E('p2-b2', 'Projeter sur deux axes : le plan incliné', None, "", statut="publie", acces='inscrit'),
        E('p2-eval-b', 'Évaluation de la partie B', None, "", statut="publie", acces='inscrit'),
    ], cle='partie-b'),
    Partie(4, 'Les théorèmes énergétiques', "", [
        E('p2-c1', "Travail et théorème de l'énergie cinétique", None, "", statut="publie", acces='inscrit'),
        E('p2-c2', 'Énergie potentielle et énergie mécanique', None, "", statut="publie", acces='inscrit'),
        E('p2-eval-c', 'Évaluation de la partie C', None, "", statut="publie", acces='inscrit'),
    ], cle='partie-c'),
    Partie(5, 'La conservation de la quantité de mouvement', "", [
        E('p2-d1', 'Système isolé et recul', None, "", statut="publie", acces='inscrit'),
        E('p2-d2', 'Chocs mous et chocs élastiques', None, "", statut="publie", acces='inscrit'),
        E('p2-eval-d', 'Évaluation de la partie D', None, "", statut="publie", acces='inscrit'),
    ], cle='partie-d'),
    Partie(6, 'Bilan du chapitre', "", [
        E('p2-eval-z1', 'Évaluation 1 (entraînement)', None, "", statut="publie", acces='inscrit'),
        E('p2-eval-z2', 'Évaluation 2 (contrôle)', None, "", statut="publie", acces='inscrit'),
    ], cle='bilan-du-chapitre'),
]
