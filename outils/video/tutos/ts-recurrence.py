# -*- coding: utf-8 -*-
"""Chapitre 1, A1 : le principe de récurrence (u0=1, u(n+1)=2u(n)+1)."""
from tspe import *
T = TUTO = Video("ts-recurrence", "Le raisonnement par récurrence")

T.page("Le problème", "Vérifier quelques termes ne prouve rien : il y a une infinité d'entiers.")
T.dit("Bonjour ! Voici une suite. u zéro égale un, et pour passer d'un terme au suivant, on multiplie par deux et on ajoute un.",
      T.f(r"u_0=1\quad\text{et}\quad u_{n+1}=2u_n+1", a=0.35, h=70))
T.dit("Calculons. Un. Puis deux fois un plus un, trois. Puis sept. Puis quinze. Puis trente et un.",
      table("t", 60, T.y, [["$n$", "0", "1", "2", "3", "4"], ["$u_n$", "1", "3", "7", "15", "31"]], taille=34, entete_ligne=True, a=0.1))
T.y += 120
T.dit("Regarde ces nombres. Deux, quatre, huit, seize, trente-deux : ce sont les puissances de deux, moins un. On devine donc une formule : u, n égale deux puissance n plus un, moins un.",
      T.f(r"\text{On devine : }\ u_n=2^{n+1}-1", a=0.65, h=80, couleur="rouge"))
T.dit("Mais deviner n'est pas démontrer. On a vérifié cinq termes, et il y en a une infinité. Il existe des propriétés vraies quarante fois de suite, et fausses la fois d'après ! Il nous faut un raisonnement qui traite tous les entiers d'un seul coup.",
      T.l("Cinq vérifications ne prouvent rien : il reste une infinité d'entiers.", a=0.15))

T.page("L'idée de l'échelle", "Monter sur le premier barreau, et savoir passer d'un barreau au suivant.")
ech = [trait("m1", 900, 620, 900, 110, couleur="noir", a=0.1), trait("m2", 1060, 620, 1060, 110, couleur="noir", a=0.12)]
for i in range(6):
    ech.append(trait("b%d" % i, 900, 590 - 85 * i, 1060, 590 - 85 * i, couleur="noir", a=0.18 + 0.03 * i, d=0.3))
for i, t in enumerate(["P(0)", "P(1)", "P(2)", "P(3)", "P(4)"]):
    ech.append(ecrire("e%d" % i, 1080, 568 - 85 * i, "$%s$" % t, couleur="gris", taille=28, a=0.35 + 0.05 * i))
T.dit("Imagine une échelle sans fin. Chaque barreau est un entier : zéro, un, deux, trois. Sur le barreau n, il y a la propriété P de n. Être sur le barreau, cela veut dire : la propriété est vraie.", *ech)
T.dit("Pour monter aussi haut qu'on veut, il suffit de savoir faire deux choses. Un : atteindre le premier barreau.",
      T.l("1. Atteindre le premier barreau.", a=0.6, h=60, couleur="vert"), entoure("o0", 900, 570, 160, 40, couleur="vert", a=0.75))
T.dit("Deux : passer d'un barreau, n'importe lequel, au barreau suivant.",
      T.l("2. Passer d'un barreau au suivant.", a=0.1, h=85, couleur="orange"),
      fleche("s0", 885, 590, 885, 508, couleur="orange", a=0.3), fleche("s1", 885, 505, 885, 423, couleur="orange", a=0.5), fleche("s2", 885, 420, 885, 338, couleur="orange", a=0.7))
T.dit("Si on sait faire ces deux choses, alors on atteint tous les barreaux. C'est exactement le raisonnement par récurrence. Le premier barreau s'appelle l'initialisation. Le passage au suivant s'appelle l'hérédité. Et on termine par une conclusion.",
      T.l("Initialisation : $P(0)$ est vraie.", a=0.45), T.l("Hérédité : si $P(n)$ est vraie, alors $P(n+1)$ aussi.", a=0.65),
      T.l("Conclusion : $P(n)$ est vraie pour tout $n$.", a=0.88, couleur="rouge"))

T.page("La démonstration, ligne par ligne", "On suppose $P(n)$ pour un seul entier $n$, et on démontre $P(n+1)$.")
T.dit("Faisons-le sur notre suite. On commence toujours par écrire la propriété, en entier, entre guillemets. P de n : u, n égale deux puissance n plus un, moins un.",
      T.l("Soit $P(n)$ : « $u_n=2^{n+1}-1$ ».", a=0.5, h=62, couleur="rouge"))
T.dit("Initialisation. On remplace n par zéro. La formule donne deux puissance un, moins un, c'est-à-dire un. L'énoncé dit u zéro égale un. C'est pareil : P de zéro est vraie.",
      T.l("Initialisation.  $2^{0+1}-1=1$ et $u_0=1$ : $P(0)$ est vraie.", a=0.25, h=62))
T.dit("Hérédité. On prend un entier n quelconque, et on suppose que P de n est vraie. C'est l'hypothèse de récurrence. On a donc le droit d'utiliser : u, n égale deux puissance n plus un, moins un.",
      T.l("Hérédité.  Soit $n\\in\\mathbb N$. On suppose $P(n)$ vraie : $u_n=2^{n+1}-1$.", a=0.1, h=62, id="hyp"))
T.dit("Au brouillon, on écrit le but. P de n plus un, c'est : u, n plus un, égale deux puissance n plus deux, moins un. Il faut arriver là.",
      T.l("But, au brouillon : $u_{n+1}=2^{n+2}-1$", a=0.3, h=62, x=70, couleur="gris"))
T.dit("On part de la définition : u, n plus un, égale deux u, n, plus un. Maintenant, on remplace u, n grâce à l'hypothèse, avec des parenthèses.",
      T.f(r"u_{n+1}=2u_n+1=2\,(2^{n+1}-1)+1", a=0.15, h=58), colore("hyp", "orange", a=0.65))
T.dit("On développe. Deux fois deux puissance n plus un, c'est deux puissance n plus deux. Et moins deux plus un, c'est moins un. On est arrivé au but : P de n plus un est vraie.",
      T.f(r"u_{n+1}=2^{n+2}-2+1=2^{n+2}-1", a=0.15, h=62), T.l("Donc $P(n+1)$ est vraie.", a=0.85, x=60, couleur="vert"))
T.dit("Conclusion. P de zéro est vraie, et la propriété est héréditaire. Donc pour tout entier n, u, n égale deux puissance n plus un, moins un.",
      T.l("Conclusion.  Pour tout $n\\in\\mathbb N$, $u_n=2^{n+1}-1$.", a=0.4, couleur="rouge"))

T.page("Pourquoi l'initialisation ?", "Sans le premier barreau, on ne monte jamais.")
T.dit("L'initialisation a l'air trop facile. Est-elle vraiment utile ? Regarde cette propriété : deux puissance n est un multiple de trois.",
      T.l("$P(n)$ : « $2^n$ est un multiple de 3 »", a=0.6, h=70, couleur="rouge"))
T.dit("L'hérédité marche ! Si deux puissance n est un multiple de trois, alors son double aussi. Or son double, c'est deux puissance n plus un.",
      T.l("Hérédité : si $2^n=3k$, alors $2^{n+1}=2\\times3k=3\\times2k$.  Juste !", a=0.2, h=70, couleur="vert"))
T.dit("Et pourtant : un, deux, quatre, huit, seize. Aucun n'est un multiple de trois. On sait passer d'un barreau au suivant, mais on n'est jamais monté sur l'échelle.",
      T.l("$1\\,;\\ 2\\,;\\ 4\\,;\\ 8\\,;\\ 16\\ \\dots$ : jamais un multiple de 3 !", a=0.1, h=70), T.l("Il manque le premier barreau.", a=0.75, couleur="rouge"))
T.resume(("On écrit P de n en entier, entre guillemets.", "On écrit $P(n)$ en entier, entre guillemets."),
         ("Initialisation : on vérifie le premier rang.", "Initialisation : on vérifie le premier rang."),
         ("Hérédité : on suppose P de n pour un entier n, et on démontre P de n plus un.", "Hérédité : on suppose $P(n)$ pour un entier $n$, on démontre $P(n+1)$."),
         ("Conclusion : la propriété est vraie pour tout n.", "Conclusion : la propriété est vraie pour tout $n$."))
