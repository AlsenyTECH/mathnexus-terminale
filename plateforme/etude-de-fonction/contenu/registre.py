from moteur.registre import Etape as E, Partie

PARTIES = [
    Partie(1, 'Bienvenue', "", [
        E('accueil', 'Comment utiliser ce parcours', None, "", statut="publie", acces='public'),
    ], cle='introduction'),
    Partie(2, 'Domaine et limites', "", [
        E('carte', "La carte d'un problème", 6, "", statut="publie", acces='inscrit'),
        E('domaine', 'Le domaine de définition', 12, "", statut="publie", acces='inscrit'),
        E('regles', 'Limites : les règles de base', 14, "", statut="publie", acces='inscrit'),
        E('factoriser', 'Lever une indétermination en factorisant', 12, "", statut="publie", acces='inscrit'),
        E('conjuguee', 'La quantité conjuguée', 14, "", statut="publie", acces='inscrit'),
        E('trigo', 'Limites trigonométriques et comparaison', 14, "", statut="publie", acces='inscrit'),
        E('bornes', 'Les limites aux bornes du domaine', 14, "", statut="publie", acces='inscrit'),
        E('asymptotes', 'Les asymptotes', 14, "", statut="publie", acces='inscrit'),
        E('branches', 'Les branches infinies', 14, "", statut="publie", acces='inscrit'),
    ], cle='partie-1'),
]
