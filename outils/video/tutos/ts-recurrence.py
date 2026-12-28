# -*- coding: utf-8 -*-
"""Chapitre 1, A1 : le raisonnement par récurrence, en partant de la propriété P(n) (u0=2, u(n+1)=5u(n)-4, u(n)=5^n+1)."""
from tspe import *
T = TUTO = Video("ts-recurrence", "Le raisonnement par récurrence")

T.page("La suite et la question", "Une formule devinée n'est pas encore une formule démontrée.")
T.dit("Bonjour ! Voici une suite. u zéro égale deux. Et pour passer d'un terme au suivant, on multiplie par cinq, puis on enlève quatre.",
      T.f(r"u_0=2\quad\text{et}\quad u_{n+1}=5u_n-4", a=0.35, h=70))
T.dit("Calculons. Cinq fois deux, dix, moins quatre : six. Cinq fois six, trente, moins quatre : vingt-six. Puis cent vingt-six. Puis six cent vingt-six.",
      table("t", 60, T.y, [["$n$", "0", "1", "2", "3", "4"], ["$u_n$", "2", "6", "26", "126", "626"], ["$5^n$", "1", "5", "25", "125", "625"]], taille=34, entete_ligne=True, a=0.05))
T.y += 165
T.dit("Compare avec les puissances de cinq : un, cinq, vingt-cinq, cent vingt-cinq. À chaque fois, il y a juste un de plus. On devine la formule : u, n égale cinq puissance n, plus un.",
      *[cellule("t", 2, c, fond="jaune", a=0.15 + 0.06 * c) for c in range(1, 6)],
      T.f(r"\text{On devine : }\ u_n=5^n+1", a=0.75, h=75, couleur="rouge"))
T.dit("On l'a vérifiée pour cinq termes. Est-elle vraie pour tous les entiers ? Pour répondre, il faut d'abord dire très précisément ce qu'on veut démontrer. C'est le rôle de la propriété P de n.",
      T.l("Est-ce vrai pour tous les entiers $n$ ?", a=0.2))

T.page("Définir la propriété P(n)", "$P(n)$ est une phrase qui dépend de $n$. Elle est vraie ou fausse.")
T.dit("Une propriété, c'est une phrase qui parle de l'entier n, et qui est soit vraie, soit fausse. On lui donne un nom : P de n. Et on l'écrit entre guillemets.",
      T.l("$P(n)$ : une phrase sur l'entier $n$, vraie ou fausse.", a=0.1, h=65))
T.dit("Ici, la phrase est : u, n égale cinq puissance n, plus un. On écrit donc : pour n entier naturel, soit P de n la propriété, entre guillemets : u, n égale cinq puissance n, plus un.",
      T.l("Pour $n\\in\\mathbb N$, soit $P(n)$ la propriété : « $u_n=5^n+1$ ».", a=0.4, h=85, couleur="rouge", cadre="rouge"))
T.y += 5
T.dit("Pour chaque valeur de n, on obtient une phrase différente. Remplaçons n par zéro. P de zéro dit : u zéro égale cinq puissance zéro, plus un. C'est-à-dire deux égale un plus un. C'est vrai.",
      T.l("$P(0)$ : « $u_0=5^0+1$ », vraie car $2=1+1$.", a=0.35, h=58))
T.dit("P de un dit : u un égale cinq puissance un, plus un. Six égale cinq plus un : c'est vrai aussi.",
      T.l("$P(1)$ : « $u_1=5^1+1$ », vraie car $6=5+1$.", a=0.15, h=58))
T.pause("Remplace $n$ par $n+1$ partout : que dit $P(n+1)$ ?", 8)
T.dit("P de n plus un. On remplace n par n plus un, partout : dans l'indice, et dans l'exposant. Elle dit : u, n plus un, égale cinq à la puissance n plus un, et on ajoute un.",
      T.l("$P(n+1)$ : « $u_{n+1}=5^{\\,n+1}+1$ »", a=0.3, h=65, couleur="orange"))
T.dit("Garde bien ces deux phrases sous les yeux : P de n, et P de n plus un. Toute la démonstration consiste à passer de l'une à l'autre.")

T.page("Deux erreurs sur P(n)", "$P(n)$ n'est pas un nombre, et « pour tout $n$ » reste en dehors des guillemets.")
T.dit("Deux erreurs font perdre des points. La première : écrire P de n égale cinq puissance n plus un. P de n n'est pas un nombre, c'est une phrase. On met deux points et des guillemets, jamais le signe égal.",
      T.l("Faux :  $P(n)=5^n+1$", a=0.2, h=58, couleur="rouge"), T.l("Juste :  $P(n)$ : « $u_n=5^n+1$ »", a=0.7, h=95, couleur="vert"))
T.dit("La deuxième : mettre « pour tout n » à l'intérieur des guillemets. P de n parle d'un seul entier, celui qu'on a choisi. « Pour tout n », c'est ce qu'on dira à la fin, dans la conclusion.",
      T.l("Faux :  $P(n)$ : « pour tout $n$, $u_n=5^n+1$ »", a=0.05, h=58, couleur="rouge"), T.l("Juste :  $P(n)$ : « $u_n=5^n+1$ »", a=0.45, h=70, couleur="vert"))

T.page("Le plan de la démonstration", "Monter sur le premier barreau, et savoir passer d'un barreau au suivant.")
ech = [trait("m1", 900, 620, 900, 110, couleur="noir", a=0.1), trait("m2", 1060, 620, 1060, 110, couleur="noir", a=0.12)]
for i in range(6):
    ech.append(trait("b%d" % i, 900, 590 - 85 * i, 1060, 590 - 85 * i, couleur="noir", a=0.18 + 0.03 * i, d=0.3))
for i in range(5):
    ech.append(ecrire("e%d" % i, 1080, 568 - 85 * i, "$P(%d)$" % i, couleur="gris", taille=30, a=0.35 + 0.05 * i))
T.dit("On veut que toutes ces phrases soient vraies : P de zéro, P de un, P de deux, et ainsi de suite. Imagine-les comme les barreaux d'une échelle sans fin.", *ech)
T.dit("Première chose : monter sur le premier barreau. On vérifie que P de zéro est vraie. C'est l'initialisation.",
      T.l("1. Initialisation :", a=0.3, h=46, couleur="vert"), T.l("$P(0)$ est vraie.", a=0.5, h=75, x=80, couleur="vert"), entoure("o0", 900, 570, 160, 40, couleur="vert", a=0.4))
T.dit("Deuxième chose : savoir passer d'un barreau au suivant. Si P de n est vraie, alors P de n plus un est vraie. C'est l'hérédité.",
      T.l("2. Hérédité :", a=0.1, h=46, couleur="orange"), T.l("si $P(n)$ est vraie, alors $P(n+1)$ est vraie.", a=0.45, h=75, x=80, couleur="orange"),
      fleche("s0", 885, 590, 885, 508, couleur="orange", a=0.5), fleche("s1", 885, 505, 885, 423, couleur="orange", a=0.65), fleche("s2", 885, 420, 885, 338, couleur="orange", a=0.8))
T.dit("Avec ces deux choses, on atteint tous les barreaux. C'est la conclusion : P de n est vraie pour tout entier n.",
      T.l("3. Conclusion :", a=0.3, h=46, couleur="rouge"), T.l("$P(n)$ est vraie pour tout $n\\in\\mathbb N$.", a=0.5, x=80, couleur="rouge"))

T.page("La démonstration rédigée", "Dans l'hérédité, on suppose $P(n)$ et on démontre $P(n+1)$.")
T.dit("Rédigeons, comme sur une copie. On commence par la propriété.",
      T.l("Pour $n\\in\\mathbb N$, soit $P(n)$ : « $u_n=5^n+1$ ».", a=0.4, h=60, couleur="rouge"))
T.dit("Initialisation. Cinq puissance zéro plus un, c'est un plus un, deux. Et l'énoncé donne u zéro égale deux. Donc P de zéro est vraie.",
      T.l("Initialisation.  $5^0+1=2$ et $u_0=2$ : $P(0)$ est vraie.", a=0.15, h=60))
T.dit("Hérédité. Soit n un entier naturel. On suppose que P de n est vraie, c'est-à-dire : u, n égale cinq puissance n plus un. C'est l'hypothèse de récurrence.",
      T.l("Hérédité.  Soit $n\\in\\mathbb N$. On suppose $P(n)$ vraie : $u_n=5^n+1$.", a=0.1, h=58, id="hyp"))
T.dit("On veut démontrer P de n plus un, c'est-à-dire : u, n plus un, égale cinq à la puissance n plus un, et on ajoute un.",
      T.l("On veut $P(n+1)$ : $u_{n+1}=5^{\\,n+1}+1$.", a=0.1, h=62, x=70, couleur="gris"))
T.dit("On part de l'énoncé : u, n plus un, égale cinq u, n, moins quatre. On remplace u, n grâce à l'hypothèse, avec des parenthèses.",
      T.f(r"u_{n+1}=5\,u_n-4=5\,(5^n+1)-4", a=0.15, h=58), colore("hyp", "orange", a=0.6))
T.dit("On développe. Cinq fois cinq puissance n, c'est cinq à la puissance n plus un. Cinq fois un, cinq. Et cinq moins quatre, un.",
      T.f(r"u_{n+1}=5^{\,n+1}+5-4=5^{\,n+1}+1", a=0.2, h=62))
T.dit("C'est exactement la phrase P de n plus un. Elle est donc vraie.",
      T.l("C'est $P(n+1)$ : elle est vraie.", a=0.2, h=60, x=60, couleur="vert"))
T.dit("Conclusion. P de zéro est vraie, et P est héréditaire. Donc, pour tout entier naturel n, u, n égale cinq puissance n plus un.",
      T.l("Conclusion.  Pour tout $n\\in\\mathbb N$, $u_n=5^n+1$.", a=0.45, couleur="rouge"))
T.dit("Remarque où l'on a utilisé l'hypothèse : au moment de remplacer u, n. Dans une récurrence, ce moment doit toujours se voir.")
T.resume(("On définit P de n : une phrase, entre guillemets, qui parle d'un seul entier n.", "On définit $P(n)$ : une phrase entre guillemets, pour un seul entier $n$."),
         ("Initialisation : on vérifie que P de zéro est vraie.", "Initialisation : on vérifie que $P(0)$ est vraie."),
         ("Hérédité : on suppose P de n, et on démontre P de n plus un.", "Hérédité : on suppose $P(n)$, on démontre $P(n+1)$."),
         ("Conclusion : P de n est vraie pour tout entier n.", "Conclusion : $P(n)$ est vraie pour tout $n\\in\\mathbb N$."))
