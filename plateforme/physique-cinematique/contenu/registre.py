from moteur.registre import Etape as E, Partie

# Cinématique (slug physique-cinematique). Les clés ne changent JAMAIS, même en brouillon (PLAN-cinematique.md).
# « publie » ici : la plateforme reçoit l'étape en brouillon, et Alseny la publie dans l'app.

PARTIES = [
    Partie(1, 'Les outils', "Où, à quelle vitesse, avec quelle accélération ?", [
        E('outils', 'Les outils de la cinématique', 40, "Connaître les cinq outils et choisir le bon selon la question.", statut="publie"),
        E('vecteurs', 'Mouvement dans le plan', 40, "Dériver, remonter par les primitives, trouver la trajectoire.", ['outils'], statut="publie"),
    ], cle='les-outils'),
    Partie(2, 'Les mouvements rectilignes', "Uniforme, uniformément varié, puis deux mobiles.", [
        E('rectilignes', 'Mouvements rectilignes', 45, "Uniforme, uniformément varié, freinage, trajet en plusieurs phases.", ['outils'], statut="publie"),
        E('deux-mobiles', 'Deux mobiles et graphiques', 45, "Rencontre, poursuite, enregistrements, lecture d'une courbe.", ['rectilignes'], statut="publie"),
    ], cle='rectilignes'),
    Partie(3, 'Cercles et oscillations', "Base de Frenet, mouvements circulaires, mouvement sinusoïdal.", [
        E('circulaires', 'Frenet et mouvements circulaires', 45, "Accélérations tangentielle et normale, uniforme et uniformément varié.", ['vecteurs'], statut="publie"),
        E('sinusoidal', 'Le mouvement rectiligne sinusoïdal', 45, "Équation x(t), phase, vitesse, dates de passage.", ['outils'], statut="publie"),
    ], cle='cercles-et-oscillations'),
    Partie(4, 'Vers le bac', "Problèmes, puis deux évaluations.", [
        E('problemes-bac', 'Problèmes', 60, "Enchaîner plusieurs mouvements dans un même problème.", ['deux-mobiles', 'circulaires', 'sinusoidal'], statut="publie"),
        E('evaluation-1', 'Évaluation 1 (entraînement)', 120, "Tout le chapitre, comme un devoir de deux heures.", ['problemes-bac'], statut="publie"),
        E('evaluation-2', 'Évaluation 2 (contrôle)', 120, "Tout le chapitre, quelques jours plus tard.", ['evaluation-1'], statut="publie"),
    ], cle='vers-le-bac'),
]
