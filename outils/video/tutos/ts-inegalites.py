# -*- coding: utf-8 -*-
"""Chapitre 1, A3 : inégalités (3^n >= 1+2n ; u0=1, u(n+1)=racine(u(n)+6))."""
from tspe import *
T = TUTO = Video("ts-inegalites", "Récurrence et inégalités")

T.page("Une inégalité avec des puissances", "Si $A\\geq B$ et $B\\geq C$, alors $A\\geq C$.")
T.dit("Bonjour ! On va démontrer que pour tout entier n, trois puissance n est supérieur ou égal à un plus deux n.",
      T.l("$P(n)$ : « $3^n\\geq1+2n$ »", a=0.4, h=65, couleur="rouge"))
T.dit("Initialisation. Trois puissance zéro égale un. Et un plus deux fois zéro égale un. Un est bien supérieur ou égal à un. P de zéro est vraie.",
      T.l("Initialisation.  $3^0=1$ et $1+2\\times0=1$ : $P(0)$ est vraie.", a=0.15, h=62))
T.dit("Hérédité. On suppose que trois puissance n est supérieur ou égal à un plus deux n. Le but : trois puissance n plus un, supérieur ou égal à un plus deux fois n plus un, c'est-à-dire trois plus deux n.",
      T.l("Hérédité.  Soit $n\\in\\mathbb N$ tel que $3^n\\geq1+2n$.", a=0.1, h=55), T.l("But, au brouillon : $3^{n+1}\\geq1+2(n+1)=3+2n$", a=0.5, h=65, x=70, couleur="gris"))
T.dit("Comment passer de trois puissance n à trois puissance n plus un ? On multiplie par trois. Trois est positif, donc le sens de l'inégalité ne change pas. On obtient trois plus six n.",
      T.f(r"\times3>0\ :\qquad 3^{n+1}\geq3(1+2n)=3+6n", a=0.4, h=65))
T.dit("On voulait trois plus deux n, et on a trois plus six n. Est-ce un problème ? Non ! Six n est plus grand que deux n, puisque n est positif ou nul.",
      T.f(r"6n\geq2n\ \ (n\geq0)\quad\text{donc}\quad 3+6n\geq3+2n", a=0.5, h=70))

T.dit("Regarde : trois puissance n plus un est plus grand que trois plus six n, qui est lui-même plus grand que trois plus deux n. On enchaîne. C'est gagné.",
      T.f(r"3^{n+1}\ \geq\ 3+6n\ \geq\ 3+2n=1+2(n+1)", a=0.05, h=80, cadre="vert"))
T.y += 5
T.dit("P de n plus un est vraie. Conclusion : l'inégalité est vraie pour tout entier n. Retiens ceci : avec une égalité, il faut tomber juste. Avec une inégalité, on a le droit de perdre un peu.",
      T.l("Donc $P(n+1)$ est vraie.  Conclusion : pour tout $n\\in\\mathbb N$, $3^n\\geq1+2n$.", a=0.05, couleur="rouge"))

T.page("Encadrer une suite récurrente", "On part de $u_n$ et on construit $u_{n+1}$, opération par opération.")
T.dit("Deuxième situation, très fréquente au bac. u zéro égale un, et u, n plus un, égale racine de u, n plus six. On veut montrer que tous les termes sont entre zéro et trois.",
      T.f(r"u_0=1\quad\text{et}\quad u_{n+1}=\sqrt{u_n+6}", a=0.2, h=62), T.l("$P(n)$ : « $0\\leq u_n\\leq3$ »", a=0.8, h=65, couleur="rouge"))
T.dit("Initialisation : u zéro égale un, et un est bien entre zéro et trois.",
      T.l("Initialisation.  $0\\leq1\\leq3$ : $P(0)$ est vraie.", a=0.3, h=62))
T.dit("Hérédité. On suppose que u, n est entre zéro et trois. On écrit cet encadrement. Puis on fait subir à u, n ce que fait la formule : d'abord ajouter six, ensuite prendre la racine.",
      T.l("Hérédité.  Soit $n\\in\\mathbb N$ tel que :", a=0.05, h=55), T.f(r"0\leq u_n\leq3", a=0.3, h=60, x=120),
      ecrire("op1", 480, T.y - 58, "+ 6", couleur="orange", taille=30, a=0.75), ecrire("op2", 480, T.y + 5, "racine carrée (croissante)", couleur="orange", taille=30, a=0.9))
T.dit("On ajoute six partout. Zéro plus six, six. Trois plus six, neuf.",
      T.f(r"6\leq u_n+6\leq9", a=0.3, h=60, x=120))
T.dit("On prend la racine carrée. La fonction racine est croissante sur les nombres positifs, donc l'ordre ne change pas. Racine de neuf, c'est trois. Et au milieu, on reconnaît u, n plus un.",
      T.f(r"\sqrt6\leq\underbrace{\sqrt{u_n+6}}_{u_{n+1}}\leq3", a=0.1, h=100, x=120))
T.dit("Racine de six est positive. Donc u, n plus un est bien entre zéro et trois. L'hérédité est démontrée, et tous les termes sont entre zéro et trois.",
      T.l("$\\sqrt6\\geq0$, donc $0\\leq u_{n+1}\\leq3$ : $P(n+1)$ est vraie.", a=0.1, couleur="vert"))
T.dit("Et n'oublie pas de nommer la règle : le correcteur attend la phrase « la fonction racine carrée est croissante ».")

T.page("Les règles sur l'ordre", "Conservé, ou renversé ? Dis toujours pourquoi.")
R = [["ajouter un nombre", "conservé"], ["multiplier par un nombre positif", "conservé"], ["multiplier par un nombre négatif", "renversé"], ["racine, carré (nombres positifs)", "conservé"], ["inverse (nombres strictement positifs)", "renversé"]]
T.dit("Voici les règles à citer. Ajouter un nombre : l'ordre est conservé. Multiplier par un nombre positif : conservé. Par un nombre négatif : renversé.",
      table("r", 60, 100, R, entetes=["opération", "ordre"], taille=30, a=0.05), cellule("r", 3, 1, couleur="rouge", fond="jaune", a=0.85))
T.dit("Racine et carré, entre nombres positifs : conservé. Et l'inverse, entre nombres strictement positifs : renversé. Deux est plus petit que quatre, mais un demi est plus grand qu'un quart.",
      cellule("r", 5, 1, couleur="rouge", fond="jaune", a=0.5))
T.y = 430
T.pause("$2\\leq v\\leq3$. Encadre $\\dfrac1v$.", 7)
T.dit("L'inverse renverse l'ordre : un tiers est inférieur ou égal à un sur v, qui est inférieur ou égal à un demi.",
      T.f(r"2\leq v\leq3\quad\Rightarrow\quad\dfrac13\leq\dfrac1v\leq\dfrac12", a=0.2))
T.resume(("On écrit le but au brouillon.", "On écrit le but au brouillon."),
         ("Avec des puissances : on multiplie l'hypothèse, puis on compare avec le but.", "Puissances : on multiplie l'hypothèse, puis on compare au but."),
         ("Avec une suite récurrente : on part de l'encadrement de u, n, et on construit u, n plus un.", "Suite récurrente : on construit $u_{n+1}$ à partir de l'encadrement de $u_n$."),
         ("À chaque opération, on dit si l'ordre est conservé ou renversé, et pourquoi.", "À chaque opération : ordre conservé ou renversé, et pourquoi."))
