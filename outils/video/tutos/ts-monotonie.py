# -*- coding: utf-8 -*-
"""Chapitre 1, B2 : sens de variation, trois méthodes (différence, quotient, fonction)."""
from tspe import *
T = TUTO = Video("ts-monotonie", "Suite croissante ou décroissante : trois méthodes")

T.page("Ce que l'on compare", "On compare toujours deux termes qui se suivent : $u_n$ et $u_{n+1}$.")
T.dit("Bonjour ! Une suite est croissante quand chaque terme est plus grand que le précédent, ou égal. On compare donc toujours u, n plus un, et u, n.",
      T.l("Croissante : pour tout $n$, $u_{n+1}\\geq u_n$.", a=0.3, couleur="vert", h=62), )
T.dit("Elle est décroissante quand chaque terme est plus petit que le précédent, ou égal. Et monotone, cela veut dire : l'un ou l'autre.",
      T.l("Décroissante : pour tout $n$, $u_{n+1}\\leq u_n$.", a=0.1, couleur="rouge", h=62), T.l("Monotone : croissante ou décroissante.", a=0.7, h=85))
T.dit("Pour comparer deux nombres, on peut regarder leur différence, ou leur quotient. Et parfois, on peut utiliser une fonction. Voilà nos trois méthodes. Le plus important est de savoir laquelle choisir.",
      T.l("1. Le signe de la différence $u_{n+1}-u_n$", a=0.2), T.l("2. Le quotient $\\frac{u_{n+1}}{u_n}$ comparé à 1", a=0.4, h=60), T.l("3. La fonction $f$, quand $u_n=f(n)$", a=0.55))

T.page("Méthode 1 : la différence", "Différence positive : la suite monte. Différence négative : elle descend.")
T.dit("Première méthode : la différence. Elle marche presque toujours. Prenons u, n égale n carré moins quatre n.",
      T.f(r"u_n=n^2-4n", a=0.6, h=65))
T.dit("D'abord, le terme suivant. On remplace n par n plus un, avec des parenthèses, et on développe : n carré plus deux n plus un, moins quatre n moins quatre. Donc n carré moins deux n moins trois.",
      T.f(r"u_{n+1}=(n+1)^2-4(n+1)=n^2-2n-3", a=0.2, h=65))
T.dit("On soustrait u, n. Les n carré s'en vont. Moins deux n plus quatre n, deux n. Il reste deux n moins trois.",
      T.f(r"u_{n+1}-u_n=n^2-2n-3-n^2+4n=2n-3", a=0.1, h=75, cadre="vert"))
T.y += 12
T.dit("Maintenant, le signe. Pour n égale zéro, moins trois : ça descend. Pour n égale un, moins un : ça descend encore. À partir de n égale deux, c'est positif : ça monte.",
      table("s", 60, T.y, [["$n$", "0", "1", "2", "3", "4"], ["$2n-3$", "−3", "−1", "1", "3", "5"], ["$u_n$", "0", "−3", "−4", "−3", "0"]], taille=32, entete_ligne=True, a=0.05),
      *[cellule("s", 1, c, couleur="rouge", a=0.3) for c in (1, 2)], *[cellule("s", 1, c, couleur="vert", a=0.75) for c in (3, 4, 5)])
T.y += 160
T.dit("Conclusion : la suite est croissante à partir du rang deux. Cette précision, à partir du rang deux, est importante.",
      T.l("La suite est croissante à partir du rang 2.", a=0.15, couleur="rouge"))

T.page("Méthode 2 : le quotient", "Seulement si tous les termes sont strictement positifs.")
T.dit("Deuxième méthode : le quotient. Elle est pratique avec des puissances. Prenons trois puissance n, sur n plus un.",
      T.f(r"u_n=\dfrac{3^n}{n+1}", a=0.6, h=95))
T.dit("Avant tout, on vérifie que tous les termes sont strictement positifs. C'est le cas ici. Sans cette condition, la méthode est fausse.",
      T.l("Pour tout $n$, $u_n>0$ : on a le droit d'utiliser le quotient.", a=0.15, h=62, couleur="orange"))
T.dit("On calcule u, n plus un, sur u, n. Diviser par une fraction, c'est multiplier par son inverse. Trois puissance n plus un, sur trois puissance n, cela fait trois.",
      T.f(r"\dfrac{u_{n+1}}{u_n}=\dfrac{3^{n+1}}{n+2}\times\dfrac{n+1}{3^n}=\dfrac{3(n+1)}{n+2}=\dfrac{3n+3}{n+2}", a=0.15, h=100))
T.dit("On compare à un. Trois n plus trois est plus grand que n plus deux, donc le quotient est supérieur à un. Et comme u, n est positif, u, n plus un est plus grand que u, n. La suite est croissante.",
      T.f(r"3n+3\geq n+2\quad\text{donc}\quad\dfrac{u_{n+1}}{u_n}\geq1", a=0.1, h=92), T.l("$u_n>0$, donc $u_{n+1}\\geq u_n$ : la suite est croissante.", a=0.6, couleur="rouge"))

T.page("Méthode 3 : la fonction", "$u_n=f(n)$ : la suite suit la fonction. $u_{n+1}=f(u_n)$ : attention !")
T.dit("Troisième méthode. Si u, n égale f de n, et si la fonction f est croissante sur zéro, plus l'infini, alors la suite est croissante.",
      T.l("Si $u_n=f(n)$ et $f$ croissante sur $[0;+\\infty[$, alors $(u_n)$ est croissante.", a=0.3, h=65, couleur="vert"))
T.dit("Par exemple, deux n plus un, sur n plus un. On dérive la fonction : un sur, x plus un, au carré. C'est positif. La suite est croissante.",
      T.f(r"u_n=\dfrac{2n+1}{n+1}\qquad f'(x)=\dfrac{2(x+1)-(2x+1)}{(x+1)^2}=\dfrac1{(x+1)^2}>0", a=0.1, h=105))
T.dit("Et voici le piège du chapitre. Ici, c'est u, n égale f de n. Mais si on te donne u, n plus un, égale f de u, n, ce n'est plus du tout la même situation.",
      T.l("Piège : $u_{n+1}=f(u_n)$, ce n'est pas $u_n=f(n)$.", a=0.5, h=65, couleur="rouge"))
T.dit("Prends f de x égale x sur deux. Cette fonction est croissante. Pourtant, si u zéro égale un, on obtient un, un demi, un quart : la suite est décroissante ! Pour ces suites, on fera une récurrence. C'est la vidéo suivante.",
      T.l("$f(x)=\\frac x2$ est croissante, mais avec $u_0=1$ :", a=0.05, h=55), T.f(r"1\,;\quad 0{,}5\,;\quad 0{,}25\,;\quad 0{,}125\ \dots\quad\text{décroissante !}", a=0.35))
T.pause("$u_n=\\dfrac{2^n}{5}$ : quelle méthode choisis-tu ?", 7)
T.dit("Il y a une puissance, et tous les termes sont positifs : le quotient. Il vaut deux, il est plus grand que un. La suite est croissante.",
      )
T.resume(("Un polynôme en n : la différence.", "Polynôme en $n$ : la différence $u_{n+1}-u_n$, et son signe."),
         ("Des puissances et des termes strictement positifs : le quotient, comparé à un.", "Puissances, termes strictement positifs : le quotient, comparé à 1."),
         ("u, n égale f de n : on étudie la fonction.", "$u_n=f(n)$ : on étudie la fonction $f$."),
         ("u, n plus un, égale f de u, n : on fait une récurrence.", "$u_{n+1}=f(u_n)$ : on fait une récurrence."))
