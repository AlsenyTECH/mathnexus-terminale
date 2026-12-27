# -*- coding: utf-8 -*-
"""Chapitre 1, test d'entrée A : les suites de Première dont on a besoin."""
from tspe import *
T = TUTO = Video("ts-premiere", "Les suites : ce qu'il faut savoir de Première")

T.page("Une suite, deux façons de la donner", "Formule directe, ou passage d'un terme au suivant.")
T.dit("Bonjour ! Avant de commencer le chapitre, on révise ce qu'il faut savoir de Première. Une suite, c'est une liste de nombres numérotés : u zéro, u un, u deux, et ainsi de suite.",
      T.l("Une suite : $u_0\\,;\\ u_1\\,;\\ u_2\\,;\\ u_3\\,;\\ \\dots$", a=0.55, h=75))
T.dit("On peut la donner de deux façons. Première façon : une formule directe. Par exemple, u, n égale trois n moins cinq. Pour avoir u quatre, on remplace n par quatre : douze moins cinq, sept.",
      T.l("1. Formule directe", couleur="vert", a=0.12), T.f(r"u_n=3n-5", a=0.35, h=50), T.f(r"u_4=3\times4-5=7", a=0.7, h=80))
T.dit("Deuxième façon : on donne le premier terme, et la règle pour passer d'un terme au suivant. Par exemple, u zéro égale deux, et u, n plus un, égale trois fois u, n, moins un. Alors u un vaut trois fois deux moins un, cinq. Et u deux vaut trois fois cinq moins un, quatorze.",
      T.l("2. Relation de récurrence", couleur="vert", a=0.05), T.f(r"u_0=2\quad\text{et}\quad u_{n+1}=3u_n-1", a=0.3, h=50),
      T.f(r"u_1=3\times2-1=5", a=0.62, h=50), T.f(r"u_2=3\times5-1=14", a=0.8))
T.dit("Ici, pour connaître u cent, il faudrait calculer tous les termes d'avant. C'est justement ce problème qu'on va apprendre à résoudre dans ce chapitre.")

T.page("Le terme suivant", "uₙ₊₁ est le terme d'après. uₙ + 1, c'est uₙ augmenté de 1.".replace("uₙ₊₁", "$u_{n+1}$").replace("uₙ + 1", "$u_n+1$").replace("uₙ augmenté", "$u_n$ augmenté"))
T.dit("Voici l'erreur numéro un. Reprenons u, n égale trois n moins cinq. On demande le terme suivant, celui de rang n plus un.",
      T.f(r"u_n=3n-5", a=0.3, h=75))
T.dit("On remplace n par n plus un, avec des parenthèses. Trois fois, n plus un, moins cinq. On développe : trois n plus trois moins cinq, donc trois n moins deux.",
      T.f(r"u_{n+1}=3(n+1)-5=3n+3-5", a=0.25, h=55), T.f(r"u_{n+1}=3n-2", a=0.75, h=85, cadre="vert"))
T.dit("Ne confonds pas avec u, n, plus un. Là, on prend le terme de rang n, et on lui ajoute un : trois n moins quatre. Ce n'est pas du tout la même chose.",
      T.f(r"u_n+1=3n-5+1=3n-4", a=0.35, couleur="rouge", h=75))
T.dit("Regarde l'indice. Si le plus un est en bas, dans l'indice, on change de rang. S'il est en haut, à côté, on ajoute un.",
      T.l("$+1$ dans l'indice : on change de rang.   $+1$ à côté : on ajoute 1.", couleur="vert", a=0.2))
T.pause("$u_n=n^2$. Que vaut $u_{n+1}$ ?", 7)
T.dit("On remplace n par n plus un, partout : u, n plus un, égale, n plus un, au carré. Si on développe, c'est n carré plus deux n plus un.",
      T.f(r"u_n=n^2\ \Rightarrow\ u_{n+1}=(n+1)^2=n^2+2n+1", a=0.3))

T.page("Arithmétique ou géométrique", "On ajoute toujours le même nombre, ou on multiplie toujours par le même nombre.")
T.dit("Deux familles sont à connaître par cœur. Une suite est arithmétique quand on ajoute toujours le même nombre, la raison r. Alors u, n égale u zéro plus n fois r.",
      T.l("Arithmétique : on ajoute $r$", couleur="vert", a=0.25), T.f(r"u_{n+1}=u_n+r\qquad u_n=u_0+n\,r", a=0.65, h=60))
T.dit("Exemple : u zéro égale quatre, et la raison est moins trois. Pour aller de zéro à dix, on fait dix pas. Donc u dix égale quatre plus dix fois moins trois : moins vingt-six.",
      T.f(r"u_0=4,\ r=-3\ :\quad u_{10}=4+10\times(-3)=-26", a=0.5, h=85))
T.dit("Une suite est géométrique quand on multiplie toujours par le même nombre, la raison q. Alors u, n égale u zéro fois q puissance n.",
      T.l("Géométrique : on multiplie par $q$", couleur="vert", a=0.2), T.f(r"v_{n+1}=q\,v_n\qquad v_n=v_0\,q^{\,n}", a=0.65, h=60))
T.dit("Exemple : v zéro égale cinq et la raison est deux. Alors v, n égale cinq fois deux puissance n, et v quatre égale cinq fois seize, quatre-vingts.",
      T.f(r"v_0=5,\ q=2\ :\quad v_n=5\times2^n,\quad v_4=5\times16=80", a=0.3))

T.page("Les puissances", "Un facteur de plus, c'est un exposant de plus.")
T.dit("Dernier outil : les puissances. Trois fois trois puissance n. On a déjà n facteurs trois, on en met un de plus : cela fait trois puissance n plus un.",
      T.f(r"3\times3^n=3^{n+1}", a=0.7, h=75, cadre="vert", taille=34))
T.y += 15
T.dit("Attention, ce n'est pas neuf puissance n. Vérifie avec n égale deux : trois fois neuf, vingt-sept. Alors que neuf au carré, c'est quatre-vingt-un.",
      T.f(r"\text{Pas }9^n\ :\quad 3\times3^2=27\quad\text{et}\quad 9^2=81", a=0.1, couleur="rouge", h=85))
T.dit("Et deux puissance n plus un, moins deux puissance n ? On écrit que deux puissance n plus un, c'est deux fois deux puissance n. On en enlève un : il en reste un. La réponse est deux puissance n.",
      T.f(r"2^{n+1}-2^n=2\times2^n-1\times2^n=2^n", a=0.45))
T.resume(("Le terme suivant : on remplace n par n plus un, partout, avec des parenthèses.", "Terme suivant : on remplace $n$ par $n+1$ partout, avec des parenthèses."),
         ("Arithmétique : u, n égale u zéro plus n r.", "Arithmétique : $u_n=u_0+n\\,r$."),
         ("Géométrique : u, n égale u zéro fois q puissance n.", "Géométrique : $u_n=u_0\\times q^{\\,n}$."),
         ("Trois fois trois puissance n égale trois puissance n plus un.", "$3\\times3^n=3^{n+1}$, et pas $9^n$."))
