# -*- coding: utf-8 -*-
"""Chapitre 1, B5 : un problème type bac (le lac : u0=800, u(n+1)=0,8u(n)+240)."""
from tspe import *
T = TUTO = Video("ts-probleme-bac", "Un problème type bac : le lac")

T.page("1. Traduire l'énoncé", "Perdre 20 %, c'est garder 80 % : on multiplie par $0{,}8$.")
T.dit("Bonjour ! On va faire un problème complet, comme au bac. Si tu ne l'as pas encore cherché, arrête la vidéo et essaie d'abord seul.")
T.dit("Un lac contient huit cents poissons au début de l'année 2026. Chaque année, vingt pour cent des poissons disparaissent, puis on en ajoute deux cent quarante. u, n est le nombre de poissons au début de l'année 2026 plus n.",
      T.l("2026 : 800 poissons.  Chaque année : 20 % disparaissent, puis on ajoute 240.", a=0.1, h=60), T.l("$u_n$ : nombre de poissons au début de l'année $2026+n$.", a=0.7, h=75))
T.dit("Perdre vingt pour cent, c'est garder quatre-vingts pour cent. On multiplie donc par zéro virgule huit. Ensuite seulement, on ajoute deux cent quarante.",
      T.f(r"u_n\ \xrightarrow{\ \times0{,}8\ }\ 0{,}8\,u_n\ \xrightarrow{\ +240\ }\ 0{,}8\,u_n+240", a=0.3, h=78), T.f(r"u_0=800\quad\text{et}\quad u_{n+1}=0{,}8\,u_n+240", a=0.8, h=85, cadre="vert"))
T.dit("Les premiers termes : zéro virgule huit fois huit cents, six cent quarante, plus deux cent quarante, huit cent quatre-vingts. Puis neuf cent quarante-quatre.",
      T.f(r"u_1=640+240=880", a=0.1, h=55), T.f(r"u_2=704+240=944", a=0.75))

T.page("2. Croissante et majorée", "Une seule récurrence pour les deux.")
T.dit("Question deux. Démontrer que pour tout n, u, n est inférieur ou égal à u, n plus un, lui-même inférieur ou égal à mille deux cents.",
      T.l("$P(n)$ : « $u_n\\leq u_{n+1}\\leq1200$ »", a=0.3, h=65, couleur="rouge", taille=32))
T.dit("Initialisation : huit cents, huit cent quatre-vingts, mille deux cents. C'est rangé dans l'ordre.",
      T.l("Initialisation.  $800\\leq880\\leq1200$ : $P(0)$ est vraie.", a=0.15, h=65))
T.dit("Hérédité. On suppose P de n vraie. On fait subir aux trois nombres ce que fait la formule : on multiplie par zéro virgule huit, qui est positif, puis on ajoute deux cent quarante. L'ordre est conservé.",
      T.l("Hérédité.  Soit $n\\in\\mathbb N$ tel que $u_n\\leq u_{n+1}\\leq1200$.", a=0.05, h=62),
      T.f(r"0{,}8u_n\leq0{,}8u_{n+1}\leq960", a=0.5, h=58, x=120), T.f(r"0{,}8u_n+240\leq0{,}8u_{n+1}+240\leq1200", a=0.75, h=62, x=120))
T.dit("À gauche, on reconnaît u, n plus un. Au milieu, u, n plus deux. C'est P de n plus un.",
      T.f(r"u_{n+1}\leq u_{n+2}\leq1200", a=0.2, h=65, x=120, couleur="vert"))
T.dit("Conclusion : la suite est croissante, et majorée par mille deux cents.",
      T.l("Conclusion.  $(u_n)$ est croissante et majorée par 1200.", a=0.15, couleur="rouge"))

T.page("3. La suite auxiliaire", "On retrouve $v_n$ en mettant $0{,}8$ en facteur.")
T.dit("Question trois. On pose v, n égale u, n moins mille deux cents. Montrons qu'elle est géométrique. On part de v, n plus un, et on remplace.",
      T.f(r"v_n=u_n-1200", a=0.15, h=65), T.f(r"v_{n+1}=u_{n+1}-1200=0{,}8u_n+240-1200=0{,}8u_n-960", a=0.75, h=65))
T.dit("On met zéro virgule huit en facteur. Neuf cent soixante divisé par zéro virgule huit : mille deux cents. On retrouve v, n.",
      T.f(r"=0{,}8\,(u_n-1200)=0{,}8\,v_n", a=0.35, h=68, x=130, couleur="vert"))
T.dit("v est géométrique de raison zéro virgule huit. v zéro égale huit cents moins mille deux cents, moins quatre cents.",
      T.l("$(v_n)$ est géométrique de raison $0{,}8$, et $v_0=800-1200=-400$.", a=0.1, h=65))
T.dit("Donc v, n égale moins quatre cents fois zéro virgule huit puissance n. Et on remet les mille deux cents pour avoir u, n.",
      T.f(r"v_n=-400\times0{,}8^n\qquad\text{donc}\qquad u_n=1200-400\times0{,}8^n", a=0.1, h=85, cadre="rouge"))
T.y += 5
T.dit("Vérification : pour n égale zéro, mille deux cents moins quatre cents, huit cents. C'est bon.",
      T.l("Pour $n=0$ : $1200-400=800=u_0$.", a=0.3, couleur="vert"))

T.page("4. La fonction Python", "« while » : on continue tant que le but n'est PAS atteint.")
code = ["def seuil():", "    n = 0", "    u = 800", "    while u < 1100:", "        n = n + 1", "        u = 0.8*u + 240", "    return n"]
T.dit("Question quatre. En quelle année y aura-t-il au moins mille cent poissons ? On nous donne une fonction Python à compléter. n compte les années, u compte les poissons.",
      *[ecrire("c%d" % i, 60, 100 + 44 * i, "`%s`" % c, couleur="noir", taille=27, a=0.35, d=0.5) for i, c in enumerate(code) if i not in (3, 5)],
      ecrire("c3", 60, 232, "`    while ....... :`", couleur="gris", taille=27, a=0.35, d=0.5), ecrire("c5", 60, 320, "`        u = .......`", couleur="gris", taille=27, a=0.35, d=0.5))
T.pause("Que faut-il écrire à la place des pointillés ?", 9)
T.dit("While se lit : tant que. On veut atteindre mille cent. Donc on continue tant qu'on est en dessous : u strictement inférieur à mille cent. C'est le contraire de l'objectif.",
      efface(["c3"], a=0.55, d=0.2), ecrire("k3", 60, 232, "`    while u < 1100:`", couleur="rouge", taille=27, a=0.65))
T.dit("Et à chaque tour, u devient zéro virgule huit u, plus deux cent quarante.",
      efface(["c5"], a=0.1, d=0.2), ecrire("k5", 60, 320, "`        u = 0.8*u + 240`", couleur="rouge", taille=27, a=0.25))
T.dit("À la calculatrice : u six vaut environ mille quatre-vingt-quinze, ce n'est pas assez. u sept vaut environ mille cent seize. La suite est croissante, donc le premier rang est sept. 2026 plus sept : au début de l'année 2033.",
      ecrire("a1", 700, 130, "$u_6\\approx1095<1100$", taille=30, a=0.05), ecrire("a2", 700, 190, "$u_7\\approx1116\\geq1100$", taille=30, a=0.35),
      ecrire("a3", 700, 265, "$n=7$ : début 2033", taille=32, couleur="rouge", a=0.8))
T.dit("Question cinq : le lac peut-il dépasser mille deux cents poissons ? Non. On l'a déjà démontré à la question deux : tous les termes sont inférieurs ou égaux à mille deux cents. Pense toujours à relire les questions d'avant.",
      T.l("", h=335), T.l("5. Non : d'après la question 2, $u_n\\leq1200$ pour tout $n$.", a=0.35, couleur="rouge"))
T.resume(("Vingt pour cent de moins, c'est multiplier par zéro virgule huit.", "20 % de moins : on multiplie par $0{,}8$."),
         ("Une récurrence donne à la fois la monotonie et le majorant.", "Une seule récurrence : monotonie et majorant."),
         ("La suite auxiliaire donne la formule de u, n.", "La suite auxiliaire donne $u_n$ en fonction de $n$."),
         ("While : la condition est le contraire de l'objectif.", "`while` : la condition est le contraire de l'objectif."))
