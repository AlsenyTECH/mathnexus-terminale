# -*- coding: utf-8 -*-
"""Chapitre 1, A4 : divisibilité (7^n - 1 multiple de 6 ; 4^n + 5 multiple de 3)."""
from tspe import *
T = TUTO = Video("ts-divisibilite", "Récurrence et divisibilité")

T.page("Traduire la phrase en égalité", "Multiple de 6 veut dire : égal à $6k$, avec $k$ entier.")
T.dit("Bonjour ! Sept moins un, six. Quarante-neuf moins un, quarante-huit. Trois cent quarante-trois moins un, trois cent quarante-deux. Ce sont tous des multiples de six. Est-ce toujours vrai ?",
      T.f(r"7^1-1=6=6\times1", a=0.05, h=55), T.f(r"7^2-1=48=6\times8", a=0.25, h=55), T.f(r"7^3-1=342=6\times57", a=0.5, h=80))
T.dit("On veut démontrer que pour tout entier n, sept puissance n moins un est un multiple de six.",
      T.l("$P(n)$ : « $7^n-1$ est un multiple de 6 »", a=0.4, h=75, couleur="rouge"))
T.dit("Problème : « être un multiple de six », c'est une phrase. On ne calcule pas avec une phrase. Alors on la traduit : il existe un entier k tel que sept puissance n moins un égale six k.",
      T.f(r"7^n-1=6k\quad\text{avec }k\text{ entier}", a=0.6, h=65))
T.dit("Et on isole la puissance, parce que c'est elle qu'on va remplacer : sept puissance n égale six k plus un.",
      T.f(r"7^n=6k+1", a=0.6, h=80, cadre="vert", taille=33))

T.page("La démonstration", "Isoler $7^n$, remplacer, puis mettre 6 en facteur.")
T.dit("Initialisation. Sept puissance zéro, c'est un. Un moins un, zéro. Et zéro est un multiple de six : c'est six fois zéro. P de zéro est vraie.",
      T.l("Initialisation.  $7^0-1=0=6\\times0$ : $P(0)$ est vraie.", a=0.15, h=65))
T.dit("Hérédité. Soit n un entier tel que P de n est vraie. Il existe donc un entier k tel que sept puissance n égale six k plus un.",
      T.l("Hérédité.  Soit $n\\in\\mathbb N$ tel que $P(n)$ est vraie :", a=0.05, h=55), T.l("il existe un entier $k$ tel que $7^n=6k+1$.", a=0.45, h=68, x=70, couleur="orange"))
T.dit("On regarde le rang suivant : sept puissance n plus un, moins un. On fait apparaître sept puissance n : c'est sept fois sept puissance n, moins un.",
      T.f(r"7^{n+1}-1=7\times7^n-1", a=0.2, h=60))
T.dit("On remplace sept puissance n par six k plus un, avec des parenthèses. On développe : quarante-deux k plus sept, moins un, donc quarante-deux k plus six.",
      T.f(r"=7\,(6k+1)-1=42k+7-1=42k+6", a=0.2, h=60, x=180))
T.dit("Et on met six en facteur : six fois, sept k plus un.",
      T.f(r"=6\,(7k+1)", a=0.3, h=70, x=180, couleur="vert"))
T.dit("Attention, il manque une petite phrase. Sept k plus un est un entier, car k est un entier. C'est ce mot, entier, qui prouve que c'est un multiple de six. Donc P de n plus un est vraie.",
      T.l("$7k+1$ est un entier, donc $P(n+1)$ est vraie.", a=0.25, h=65, cadre="vert"))
T.y += 12
T.dit("Conclusion : pour tout entier n, sept puissance n moins un est un multiple de six.",
      T.l("Conclusion.  Pour tout $n\\in\\mathbb N$, $7^n-1$ est un multiple de 6.", a=0.15, couleur="rouge"))
T.dit("Pourquoi faut-il le dire ? Parce que n'importe quel nombre s'écrit six fois quelque chose. Cinq, par exemple, c'est six fois cinq sixièmes. Mais cinq sixièmes n'est pas un entier.")

T.page("À toi : $4^n+5$".replace("$", "").replace("4^n", "4ⁿ"), "Même méthode, avec un signe à surveiller.")
T.dit("À toi de jouer. Démontre que quatre puissance n plus cinq est toujours un multiple de trois.",
      T.l("$P(n)$ : « $4^n+5$ est un multiple de 3 »", a=0.3, h=65, couleur="rouge"))
T.dit("L'initialisation : quatre puissance zéro plus cinq, six, c'est trois fois deux.",
      T.l("Initialisation.  $4^0+5=6=3\\times2$ : $P(0)$ est vraie.", a=0.2, h=65))
T.pause("Si $4^n+5=3k$, que vaut $4^n$ ? Puis calcule $4^{n+1}+5$.", 12)
T.dit("On isole quatre puissance n : trois k moins cinq. C'est moins cinq, car le plus cinq change de côté.",
      T.f(r"4^n=3k-5", a=0.2, h=62, couleur="orange"))
T.dit("Au rang suivant : quatre fois, trois k moins cinq, plus cinq. Cela fait douze k moins vingt plus cinq, donc douze k moins quinze.",
      T.f(r"4^{n+1}+5=4\,(3k-5)+5=12k-20+5=12k-15", a=0.15, h=62))
T.dit("Et trois se met en facteur : trois fois, quatre k moins cinq. Quatre k moins cinq est un entier : c'est démontré.",
      T.f(r"=3\,(4k-5)\quad\text{et }4k-5\text{ est un entier.}", a=0.2, h=62, x=180, couleur="vert"))
T.resume(("On traduit la phrase par une égalité, avec un entier k.", "Multiple de 6 : on écrit $6k$, avec $k$ entier."),
         ("On isole la puissance.", "On isole la puissance : $7^n=6k+1$."),
         ("On écrit sept puissance n plus un égale sept fois sept puissance n, et on remplace.", "$7^{n+1}=7\\times7^n$, et on remplace."),
         ("On met en facteur, et on dit que la parenthèse est un entier.", "On met en facteur, et on dit que la parenthèse est un entier."))
