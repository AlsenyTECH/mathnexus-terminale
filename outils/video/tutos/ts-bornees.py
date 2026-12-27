# -*- coding: utf-8 -*-
"""Chapitre 1, B1 : suites majorées, minorées, bornées (u(n)=5-3/(n+1))."""
from tspe import *
T = TUTO = Video("ts-bornees", "Suites majorées, minorées, bornées")
R = Repere(800, 600, 54, 85)
U = [5 - 3 / (n + 1) for n in range(8)]

T.page("Une bande horizontale", "Bornée : tous les points restent entre deux droites horizontales.")
T.dit("Bonjour ! Voici une suite : u, n égale cinq moins trois sur, n plus un. Plaçons ses points. Pour n égale zéro, deux. Pour n égale un, trois et demi. Puis quatre. Et les points montent de moins en moins vite.",
      T.f(r"u_n=5-\dfrac3{n+1}", a=0.12, h=100), *R.axes(8.2, 5.8, a=0.3),
      ecrire("o", 775, 600, "0", couleur="noir", taille=24, a=0.3), ecrire("xn", 1235, 606, "$n$", couleur="noir", taille=26, a=0.3),
      *[R.pt("p%d" % n, n, U[n], a=min(0.45 + 0.13 * n, 0.95)) for n in range(8)],
      T.l("$u_0=2,\\quad u_1=3{,}5,\\quad u_2=4$", a=0.45, h=70))
T.dit("Tous ces points sont en dessous de la droite y égale cinq. On dit que cinq est un majorant, et que la suite est majorée.",
      R.seg("M", 0, 5, 7.9, 5, couleur="rouge", a=0.1), ecrire("tM", 755, R.Y(5) - 20, "5", couleur="rouge", taille=28, a=0.15),
      T.l("Majorée : il existe $M$ tel que", a=0.6, couleur="rouge", h=46), T.l("pour tout $n\\in\\mathbb N$, $u_n\\leq M$.", a=0.7, couleur="rouge", x=150, h=66))
T.dit("Et ils sont tous au-dessus de la droite y égale deux. Deux est un minorant : la suite est minorée.",
      R.seg("m", 0, 2, 7.9, 2, couleur="vert", a=0.1), ecrire("tm", 755, R.Y(2) - 20, "2", couleur="vert", taille=28, a=0.15),
      T.l("Minorée : il existe $m$ tel que", a=0.5, couleur="vert", h=46), T.l("pour tout $n\\in\\mathbb N$, $u_n\\geq m$.", a=0.65, couleur="vert", x=150, h=66))
T.dit("Quand une suite est à la fois majorée et minorée, on dit qu'elle est bornée. Tous ses points sont enfermés dans une bande.",
      T.l("Bornée : majorée et minorée.", a=0.4))

T.page("Le démontrer par le calcul", "On construit $u_n$ morceau par morceau, en partant de $n\\geq0$.")
T.dit("Le dessin ne montre que quelques points. Pour tous les traiter, on calcule. L'idée : partir de ce qu'on sait sur n, et construire u, n morceau par morceau.",
      T.f(r"u_n=5-\dfrac3{n+1}", a=0.5, h=100))
T.dit("On sait que n est positif ou nul. Donc n plus un est supérieur ou égal à un.",
      T.l("$n\\geq0$, donc $n+1\\geq1$.", a=0.3, h=62))
T.dit("On prend l'inverse. Entre nombres strictement positifs, l'ordre se renverse : un sur, n plus un, est inférieur ou égal à un. Et il reste strictement positif.",
      T.f(r"0<\dfrac1{n+1}\leq1", a=0.35, h=88), ecrire("r1", 420, T.y - 75, "inverse : ordre renversé", couleur="orange", taille=27, a=0.3))
T.dit("On multiplie par moins trois. C'est un nombre négatif : l'ordre se renverse encore. On obtient entre moins trois et zéro.",
      T.f(r"-3\leq-\dfrac3{n+1}<0", a=0.45, h=88), ecrire("r2", 420, T.y - 75, "$\\times(-3)$ : ordre renversé", couleur="orange", taille=27, a=0.15))
T.dit("Enfin on ajoute cinq. Moins trois plus cinq, deux. Zéro plus cinq, cinq. Et au milieu, c'est u, n.",
      T.f(r"2\leq u_n<5", a=0.45, h=78, cadre="vert", taille=33))
T.y += 10
T.dit("Pour tout entier n, u, n est entre deux et cinq : la suite est bornée. C'est démontré pour tous les termes d'un coup.",
      T.l("Pour tout $n\\in\\mathbb N$, $2\\leq u_n<5$ : la suite est bornée.", a=0.1, couleur="rouge"))

T.page("Le piège : le majorant est un nombre fixe", "$M$ est choisi une fois pour toutes. Il ne dépend pas de $n$.")
T.dit("Attention à ce piège. Pour la suite n au carré, on a toujours n carré inférieur ou égal à n carré plus un. Est-elle majorée ?",
      T.f(r"n^2\leq n^2+1\quad\text{pour tout }n", a=0.3, h=70))
T.dit("Non ! Un, quatre, neuf, seize, vingt-cinq : elle dépasse n'importe quel nombre. n carré plus un n'est pas un majorant, parce qu'il change avec n. Un majorant, c'est un seul nombre, qui marche pour tous les termes.",
      T.l("$0\\,;\\ 1\\,;\\ 4\\,;\\ 9\\,;\\ 16\\,;\\ 25\\ \\dots$ : pas majorée.", a=0.05, h=62, couleur="rouge"), T.l("$n^2+1$ dépend de $n$ : ce n'est pas un majorant.", a=0.45, h=75))
T.dit("En revanche, il n'est pas unique. Si cinq majore la suite, alors six aussi, et cent aussi.",
      T.l("Si 5 est un majorant, alors 6 et 100 aussi.", a=0.3, couleur="vert", h=85))
T.dit("Comment montrer qu'une suite n'est pas majorée ? Prenons deux n plus un. Quelqu'un te propose un nombre M. Toi, tu choisis un entier naturel n plus grand que M. Alors deux n plus un est plus grand que n, donc plus grand que M. Aucun M ne résiste.",
      T.l("$u_n=2n+1$. Soit $M$ un réel. On choisit un entier naturel $n>M$ :", a=0.2, h=58), T.f(r"u_n=2n+1>n>M", a=0.6, h=60), T.l("Aucun $M$ ne convient : la suite n'est pas majorée.", a=0.85, couleur="rouge"))
T.resume(("Majorée : tous les termes sont sous un même nombre M.", "Majorée : $u_n\\leq M$ pour tout $n$, avec $M$ fixe."),
         ("Minorée : tous les termes sont au-dessus d'un même nombre m.", "Minorée : $u_n\\geq m$ pour tout $n$, avec $m$ fixe."),
         ("Bornée : les deux à la fois.", "Bornée : les deux à la fois."),
         ("Pour le démontrer, on construit u, n morceau par morceau, en surveillant l'ordre.", "On construit $u_n$ morceau par morceau, en surveillant l'ordre."))
