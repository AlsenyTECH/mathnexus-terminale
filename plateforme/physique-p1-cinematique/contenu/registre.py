from moteur.registre import Etape as E, Partie

PARTIES = [
    Partie(1, 'Bienvenue', "", [
        E('accueil', 'Comment travailler', None, "", statut="publie", acces='public'),
    ], cle='introduction'),
    Partie(2, 'Repérage, vitesse et accélération', "", [
        E('p1-a1', 'Repère, équations horaires et trajectoire', None, "", statut="publie", acces='inscrit'),
        E('p1-a2', 'Vecteurs vitesse et accélération', None, "", statut="publie", acces='inscrit'),
        E('p1-eval-a', 'Évaluation de la partie A', None, "", statut="publie", acces='inscrit'),
    ], cle='partie-a'),
    Partie(3, 'La base de Frenet', "", [
        E('p1-b1', 'Accélérations tangentielle et normale, rayon de courbure', None, "", statut="publie", acces='inscrit'),
        E('p1-eval-b', 'Évaluation de la partie B', None, "", statut="publie", acces='inscrit'),
    ], cle='partie-b'),
    Partie(4, 'Les mouvements rectilignes', "", [
        E('p1-c1', 'Le mouvement rectiligne uniforme', None, "", statut="publie", acces='inscrit'),
        E('p1-c2', 'Le mouvement rectiligne uniformément varié', None, "", statut="publie", acces='inscrit'),
        E('p1-c3', 'Enregistrements et graphes', None, "", statut="publie", acces='inscrit'),
        E('p1-eval-c', 'Évaluation de la partie C', None, "", statut="publie", acces='inscrit'),
    ], cle='partie-c'),
    Partie(5, 'Le mouvement rectiligne sinusoïdal', "", [
        E('p1-d1', "Équation horaire et phase à l'origine", None, "", statut="publie", acces='inscrit'),
        E('p1-d2', 'Vitesse, dates de passage et relation v² = f(x²)', None, "", statut="publie", acces='inscrit'),
        E('p1-eval-d', 'Évaluation de la partie D', None, "", statut="publie", acces='inscrit'),
    ], cle='partie-d'),
    Partie(6, 'Les mouvements circulaires', "", [
        E('p1-e1', 'Le mouvement circulaire uniforme', None, "", statut="publie", acces='inscrit'),
        E('p1-e2', 'Le mouvement circulaire uniformément varié', None, "", statut="publie", acces='inscrit'),
        E('p1-eval-e', 'Évaluation de la partie E', None, "", statut="publie", acces='inscrit'),
    ], cle='partie-e'),
    Partie(7, 'Bilan du chapitre', "", [
        E('p1-eval-z1', 'Évaluation 1 (entraînement)', None, "", statut="publie", acces='inscrit'),
        E('p1-eval-z2', 'Évaluation 2 (contrôle)', None, "", statut="publie", acces='inscrit'),
    ], cle='bilan-du-chapitre'),
]
