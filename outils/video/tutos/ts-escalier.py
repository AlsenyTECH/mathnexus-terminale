# -*- coding: utf-8 -*-
"""Chapitre 1, B3 : u(n+1)=f(u(n)), f(x)=x/2+2, u0=0 : l'escalier, puis une seule récurrence."""
from tspe import *
T = TUTO = Video("ts-escalier", "Suites définies par une fonction")
R = Repere(790, 600, 88, 88)
f = lambda x: x / 2 + 2

T.page("L'escalier", "On monte à la courbe de $f$, on va à la droite $y=x$, on descend.")
T.dit("Bonjour ! Voici une suite définie par u zéro égale zéro, et u, n plus un, égale f de u, n, avec f de x égale un demi de x, plus deux.",
      T.f(r"u_0=0,\quad u_{n+1}=f(u_n)", a=0.15, h=55), T.f(r"f(x)=\tfrac12x+2", a=0.65, h=75))
T.dit("On va lire la suite sur un dessin. On trace la représentation de f, en bleu, et la droite y égale x, en gris.",
      *R.axes(5.1, 5.5, a=0.1), R.seg("df", 0, 2, 5, 4.5, couleur="bleu", a=0.45), ecrire("ndf", 1236, R.Y(4.5) - 12, "$f$", taille=28, a=0.5),
      R.seg("dx", 0, 0, 5, 5, couleur="gris", a=0.75), ecrire("ndx", 1130, R.Y(5.4), "$y=x$", couleur="gris", taille=26, a=0.8))
def marche(k, a0, x, y, coul="orange"):
    return [fleche("v%d" % k, R.X(x), R.Y(x if k else 0), R.X(x), R.Y(y), couleur=coul, a=a0),
            fleche("h%d" % k, R.X(x), R.Y(y), R.X(y), R.Y(y), couleur=coul, a=a0 + 0.3)]
def lu(k, x, a):
    return [trait("p%d" % k, R.X(x), R.Y(x), R.X(x), 600, couleur="vert", a=a, epaisseur=1.8), ecrire("u%d" % k, R.X(x) - 14, 606, "$u_%d$" % k, couleur="vert", taille=26, a=a + 0.05)]
T.dit("On part de u zéro égale zéro, sur l'axe des abscisses. On monte jusqu'à la courbe de f : la hauteur, c'est f de u zéro, donc u un. On va horizontalement jusqu'à la droite y égale x : là, l'abscisse est égale à la hauteur. On redescend, et on lit u un sur l'axe : deux.",
      ecrire("u0", R.X(0) - 14, 606, "$u_0$", couleur="vert", taille=26, a=0.08),
      fleche("v0", R.X(0), R.Y(0), R.X(0), R.Y(2), couleur="orange", a=0.25), fleche("h0", R.X(0), R.Y(2), R.X(2), R.Y(2), couleur="orange", a=0.5), *lu(1, 2, 0.85),
      T.l("$u_1=f(0)=2$", a=0.9))
T.dit("On recommence. De u un, on monte à la courbe, on va jusqu'à la droite, et on lit u deux : trois.",
      *marche(1, 0.15, 2, 3), *lu(2, 3, 0.75), T.l("$u_2=f(2)=3$", a=0.8))
T.dit("Encore une fois : u trois égale trois virgule cinq. L'escalier monte, avec des marches de plus en plus petites.",
      *marche(2, 0.05, 3, 3.5), *lu(3, 3.5, 0.45), T.l("$u_3=f(3)=3{,}5$", a=0.45, h=75))
T.dit("Il s'approche du point où les deux droites se coupent. En ce point, f de x égale x. C'est pour x égale quatre : la moitié de quatre, plus deux, quatre.",
      R.pt("fix", 4, 4, couleur="rouge", r=8, a=0.2), T.f(r"f(4)=4", a=0.75, h=70, couleur="rouge"))
T.dit("On devine deux choses : la suite est croissante, et elle ne dépasse pas quatre.",
      T.l("On devine : croissante, majorée par 4.", a=0.3, couleur="rouge"))

T.page("Tout démontrer en une seule récurrence", "$f$ croissante : elle garde l'ordre.")
T.dit("L'astuce, c'est de démontrer les deux en même temps, dans une seule propriété. P de n : zéro inférieur ou égal à u, n, inférieur ou égal à u, n plus un, inférieur ou égal à quatre.",
      T.l("$P(n)$ : « $0\\leq u_n\\leq u_{n+1}\\leq4$ »", a=0.4, h=65, couleur="rouge", taille=32))
T.dit("On a besoin d'une seule information sur f : elle est croissante, parce que c'est une fonction affine de coefficient un demi, positif. Croissante, cela veut dire qu'elle garde l'ordre.",
      T.l("$f$ est affine, de coefficient $\\frac12>0$ : $f$ est croissante.", a=0.25, h=65))
T.dit("Initialisation. u zéro égale zéro, u un égale deux. Zéro, zéro, deux, quatre : c'est bien rangé. P de zéro est vraie.",
      T.l("Initialisation.  $0\\leq0\\leq2\\leq4$ : $P(0)$ est vraie.", a=0.3, h=65))
T.dit("Hérédité. On suppose P de n vraie, pour un entier n. On a donc quatre nombres rangés dans l'ordre. On applique f aux quatre. Comme f est croissante, ils restent dans l'ordre.",
      T.l("Hérédité.  Soit $n\\in\\mathbb N$ tel que $0\\leq u_n\\leq u_{n+1}\\leq4$.  $f$ est croissante :", a=0.1, h=60),
      T.f(r"f(0)\leq f(u_n)\leq f(u_{n+1})\leq f(4)", a=0.65, h=62, x=120))
T.dit("Maintenant on lit. f de zéro, c'est deux. f de u, n, c'est u, n plus un. f de u, n plus un, c'est u, n plus deux. Et f de quatre, c'est quatre.",
      T.f(r"\ \ 2\ \ \leq\ u_{n+1}\ \leq\ \ u_{n+2}\ \ \leq\ \ 4", a=0.2, h=65, x=120, couleur="vert"))
T.dit("Zéro est plus petit que deux, donc on a bien zéro, u, n plus un, u, n plus deux, quatre, dans l'ordre. C'est P de n plus un.",
      T.l("Comme $0\\leq2$ : $0\\leq u_{n+1}\\leq u_{n+2}\\leq4$, donc $P(n+1)$ est vraie.", a=0.15, h=65))
T.dit("Conclusion : pour tout n, u, n est inférieur ou égal à u, n plus un, donc la suite est croissante. Et tous les termes sont entre zéro et quatre, donc elle est bornée. Deux résultats pour une seule récurrence !",
      T.l("Conclusion.  $(u_n)$ est croissante et bornée par 0 et 4.", a=0.2, couleur="rouge"))

T.page("Pourquoi la suite monte", "Le sens est décidé par la première comparaison : $u_0$ et $u_1$.")
T.dit("Une dernière question. Une fonction croissante donne-t-elle toujours une suite croissante ? Non ! Reprenons la même fonction, mais partons de u zéro égale huit.",
      T.f(r"f(x)=\tfrac12x+2,\qquad u_0=8", a=0.65, h=70))
T.pause("Calcule $u_1$, $u_2$ et $u_3$. La suite monte-t-elle ?", 9)
T.dit("La moitié de huit, plus deux : six. Puis cinq. Puis quatre et demi. Cette fois, la suite descend.",
      T.f(r"8\,;\quad 6\,;\quad 5\,;\quad 4{,}5\ \dots\quad\text{décroissante}", a=0.1, h=75, couleur="rouge"))
T.dit("Pourquoi ? Une fonction croissante garde l'ordre. Si u zéro est plus petit que u un, elle garde cet ordre à chaque étape, et la suite monte. Si u zéro est plus grand que u un, elle garde cet ordre-là, et la suite descend.",
      T.l("$u_0\\leq u_1$ et $f$ croissante : la suite est croissante.", a=0.3, h=60, couleur="vert"), T.l("$u_0\\geq u_1$ et $f$ croissante : la suite est décroissante.", a=0.7, h=60, couleur="orange"))
T.dit("Dans ce cas, on écrit la propriété dans l'autre sens : quatre inférieur ou égal à u, n plus un, inférieur ou égal à u, n, inférieur ou égal à huit.",
      T.f(r"P(n)\ :\ 4\leq u_{n+1}\leq u_n\leq8", a=0.3))
T.resume(("On lit la suite sur le dessin : à la courbe, à la droite y égale x, puis on descend.", "Dessin : jusqu'à $f$, jusqu'à $y=x$, puis on descend."),
         ("On vérifie que f est croissante sur l'intervalle.", "On vérifie que $f$ est croissante sur l'intervalle."),
         ("Une seule propriété, avec u, n et u, n plus un rangés entre les deux bornes.", "Une seule propriété : $a\\leq u_n\\leq u_{n+1}\\leq b$."),
         ("Dans l'hérédité, on applique f aux quatre nombres.", "Hérédité : on applique $f$ aux quatre nombres."))
