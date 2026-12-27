# -*- coding: utf-8 -*-
"""Chapitre 1, B4 : suite auxiliaire (u0=1, u(n+1)=0,8u(n)+3, v=u-15)."""
from tspe import *
T = TUTO = Video("ts-auxiliaire", "La suite auxiliaire")

T.page("Ni arithmétique, ni géométrique", "On multiplie ET on ajoute : aucune formule de Première ne s'applique.")
T.dit("Bonjour ! Voici une suite : u zéro égale un, et u, n plus un, égale zéro virgule huit fois u, n, plus trois.",
      T.f(r"u_0=1\quad\text{et}\quad u_{n+1}=0{,}8\,u_n+3", a=0.25, h=70))
T.dit("Combien vaut u cinquante ? On multiplie et on ajoute : ce n'est ni une suite arithmétique, ni une suite géométrique. On n'a pas de formule.",
      T.l("$\\times\\,0{,}8$ et $+\\,3$ : ni arithmétique, ni géométrique.", a=0.3, h=75))
T.dit("L'idée : enlever le même nombre à tous les termes, pour que la nouvelle suite, elle, soit géométrique. Ici, ce nombre est quinze. On pose v, n égale u, n moins quinze.",
      T.f(r"v_n=u_n-15", a=0.75, h=80, cadre="vert", taille=33))
T.y += 8
T.dit("Regarde les premiers termes. Un. Trois virgule huit. Six virgule zéro quatre. Et v : moins quatorze, moins onze virgule deux, moins huit virgule quatre-vingt-seize. Chaque v est le précédent, multiplié par zéro virgule huit.",
      table("t", 60, T.y, [["$n$", "0", "1", "2"], ["$u_n$", "1", "3,8", "6,04"], ["$v_n=u_n-15$", "−14", "−11,2", "−8,96"]], taille=32, entete_ligne=True, a=0.05),
      *[cellule("t", 2, c, fond="jaune", a=0.65 + 0.05 * c) for c in (1, 2, 3)])
T.dit("Au bac, l'énoncé te donne toujours cette suite auxiliaire. Ton travail, c'est de démontrer qu'elle est géométrique, puis de revenir à u, n.")

T.page("Montrer que v est géométrique", "Le but : arriver à $v_{n+1}=0{,}8\\times v_n$.")
T.dit("On part toujours de v, n plus un. Par définition, c'est u, n plus un, moins quinze.",
      T.f(r"v_{n+1}=u_{n+1}-15", a=0.4, h=62))
T.dit("On remplace u, n plus un par ce que donne l'énoncé : zéro virgule huit u, n, plus trois. Et trois moins quinze, moins douze.",
      T.f(r"=0{,}8\,u_n+3-15=0{,}8\,u_n-12", a=0.3, h=62, x=125))
T.dit("Voici le moment important. On veut voir apparaître u, n moins quinze. On met zéro virgule huit en facteur. Douze divisé par zéro virgule huit, c'est quinze. Le quinze revient !",
      T.f(r"=0{,}8\,\Big(u_n-\dfrac{12}{0{,}8}\Big)=0{,}8\,(u_n-15)", a=0.45, h=88, x=125, couleur="vert"))
T.dit("Et u, n moins quinze, c'est v, n. Donc v, n plus un, égale zéro virgule huit v, n.",
      T.f(r"v_{n+1}=0{,}8\,v_n", a=0.4, h=80, cadre="vert", taille=33))
T.y += 8
T.dit("La suite v est géométrique, de raison zéro virgule huit. Son premier terme : v zéro égale u zéro moins quinze, donc un moins quinze, moins quatorze.",
      T.l("$(v_n)$ est géométrique de raison $0{,}8$, de premier terme $v_0=1-15=-14$.", a=0.1, couleur="rouge", h=65))
T.dit("Si tu ne retrouves pas quinze dans la parenthèse, c'est qu'il y a une erreur de calcul au-dessus. C'est une vérification gratuite.")

T.page("Revenir à la suite de départ", "$v_n=u_n-15$, donc $u_n=v_n+15$.")
T.dit("Une suite géométrique, on sait l'écrire : v, n égale v zéro fois q puissance n. Donc moins quatorze fois zéro virgule huit puissance n.",
      T.f(r"v_n=v_0\times q^{\,n}=-14\times0{,}8^n", a=0.35, h=70))
T.dit("On revient à u, n. On avait enlevé quinze, on le remet : u, n égale v, n plus quinze.",
      T.f(r"u_n=v_n+15=15-14\times0{,}8^n", a=0.4, h=85, cadre="rouge", taille=33))
T.y += 10
T.dit("On vérifie avec n égale zéro : quinze moins quatorze, un. C'est bien u zéro. Avec n égale un : quatorze fois zéro virgule huit, onze virgule deux. Quinze moins onze virgule deux, trois virgule huit. C'est bien u un.",
      T.l("Vérification :  $15-14=1=u_0$   et   $15-11{,}2=3{,}8=u_1$", a=0.15, h=70, couleur="vert"))
T.dit("Maintenant, u cinquante se calcule en une seule ligne, sans passer par les quarante-neuf termes d'avant. On trouve environ quatorze virgule neuf cent quatre-vingt-dix-neuf neuf... presque quinze.".replace("quatorze virgule neuf cent quatre-vingt-dix-neuf neuf... presque quinze", "quatorze virgule neuf cent quatre-vingt-dix-neuf huit, presque quinze").replace("On trouve environ quatorze virgule neuf cent quatre-vingt-dix-neuf huit, presque quinze", "On trouve un nombre très proche de quinze"),
      T.f(r"u_{50}=15-14\times0{,}8^{50}\approx14{,}9998", a=0.1))

T.page("D'où vient le 15 ?", "Le nombre à enlever vérifie $\\ell=a\\ell+b$.")
T.dit("L'énoncé donne quinze, mais d'où vient-il ? C'est le nombre que la formule ne change pas. Si un terme vaut quinze, le suivant vaut zéro virgule huit fois quinze, douze, plus trois, quinze.",
      T.f(r"0{,}8\times15+3=12+3=15", a=0.65, h=70))
T.dit("On le trouve en résolvant l'équation : l égale zéro virgule huit l, plus trois. Zéro virgule deux l égale trois. l égale quinze.",
      T.f(r"\ell=0{,}8\,\ell+3\ \iff\ 0{,}2\,\ell=3\ \iff\ \ell=15", a=0.25, h=80))
T.pause("$u_{n+1}=0{,}5\\,u_n+4$. Quel nombre faut-il enlever ?", 9)
T.dit("l égale zéro virgule cinq l, plus quatre. Zéro virgule cinq l égale quatre. l égale huit. On poserait donc v, n égale u, n moins huit.",
      T.f(r"\ell=0{,}5\,\ell+4\ \iff\ 0{,}5\,\ell=4\ \iff\ \ell=8\qquad v_n=u_n-8", a=0.1, couleur="vert"))
T.resume(("On part de v, n plus un, et on remplace u, n plus un.", "On part de $v_{n+1}=u_{n+1}-\\ell$ et on remplace $u_{n+1}$."),
         ("On met la raison en facteur pour retrouver v, n.", "On met $a$ en facteur pour retrouver $v_n$."),
         ("On écrit v, n égale v zéro fois q puissance n.", "$v_n=v_0\\times a^n$, sans oublier de calculer $v_0$."),
         ("On revient à u, n, et on vérifie avec n égale zéro.", "On revient à $u_n=v_n+\\ell$, et on vérifie avec $n=0$."))
