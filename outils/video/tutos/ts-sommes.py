# -*- coding: utf-8 -*-
"""Chapitre 1, A2 : démontrer la valeur d'une somme (1+2+...+n, puis les impairs)."""
from tspe import *
T = TUTO = Video("ts-sommes", "Démontrer la valeur d'une somme")

T.page("Une somme gagne un terme", "La clé : $S_{n+1}=S_n+$ le nouveau terme.")
T.dit("Bonjour ! Combien vaut un plus deux plus trois, et ainsi de suite, jusqu'à n ? La formule est connue : n fois n plus un, sur deux. Aujourd'hui, on la démontre par récurrence.",
      T.f(r"1+2+3+\dots+n=\dfrac{n(n+1)}2", a=0.4, h=95, couleur="rouge", taille=32))
esc, c = [], ["bleu", "vert", "orange", "bleu", "vert"]
for k in range(1, 6):
    for j in range(k):
        esc.append(rect("q%d_%d" % (k, j), 800 + 62 * (k - 1), 520 - 58 * j, 54, 50, couleur="rouge" if k == 5 else "bleu", a=(0.02 + 0.07 * k) if k < 5 else 0.0, d=0.3))
q4, q5 = [g for g in esc if not g["id"].startswith("q5")], [g for g in esc if g["id"].startswith("q5")]
T.dit("Notons S, n cette somme. Dessinons S quatre avec des carrés : un, puis deux, puis trois, puis quatre. En tout, dix carrés.",
      T.l("$S_n=1+2+\\dots+n$", a=0.05), T.l("$S_4=1+2+3+4=10$", a=0.6, h=62), *q4)
T.dit("Pour passer à S cinq, on ne recompte pas tout. On ajoute seulement la dernière colonne : cinq carrés. S cinq égale S quatre plus cinq.",
      T.l("$S_5=S_4+5=15$", a=0.55, h=62, couleur="rouge"), *[dict(g, a=0.4) for g in q5])
T.dit("C'est vrai à chaque étape : S, n plus un, égale S, n, plus le nouveau terme, qui est n plus un. Voilà la clé de toutes ces démonstrations.",
      T.f(r"S_{n+1}=S_n+(n+1)", a=0.2, cadre="vert", h=90, taille=32))

T.page("La démonstration", "On factorise par $n+1$ avant de développer.")
T.dit("On écrit la propriété. P de n : un plus deux jusqu'à n, égale n fois n plus un, sur deux.",
      T.l("Soit $P(n)$ : « $1+2+\\dots+n=\\frac{n(n+1)}2$ », pour $n\\geq1$.", a=0.3, h=58, couleur="rouge"))
T.dit("Initialisation. Ici on commence à un. À gauche, la somme vaut un. À droite, un fois deux sur deux, un aussi. P de un est vraie.",
      T.l("Initialisation.  Somme : $1$.  Formule : $\\frac{1\\times2}2=1$.  $P(1)$ est vraie.", a=0.3, h=58))
T.dit("Hérédité. Soit n un entier, au moins égal à un, tel que P de n est vraie. Le but, au brouillon : on remplace n par n plus un dans la formule. n devient n plus un, et n plus un devient n plus deux.",
      T.l("Hérédité.  Soit $n\\geq1$ tel que $P(n)$ est vraie.", a=0.1, h=55),
      T.l("But, au brouillon : arriver à $\\frac{(n+1)(n+2)}2$", a=0.55, h=62, x=70, couleur="gris"))
T.dit("On part de la grande somme. Les premiers termes, jusqu'à n, valent n fois n plus un sur deux : c'est l'hypothèse de récurrence. Et il reste n plus un.",
      T.f(r"\underbrace{1+2+\dots+n}_{\text{hypothèse}}+(n+1)=\dfrac{n(n+1)}2+(n+1)", a=0.2, h=105))
T.dit("On met tout sur deux. n plus un, c'est deux fois n plus un, sur deux.",
      T.f(r"=\dfrac{n(n+1)+2(n+1)}2", a=0.3, h=80, x=100))
T.dit("Et maintenant, le bon réflexe : n plus un est présent dans les deux morceaux. On le met en facteur. Il reste n, plus deux. C'est exactement le but.",
      T.f(r"=\dfrac{(n+1)(n+2)}2", a=0.5, h=80, x=100, couleur="vert"))
T.dit("Donc P de n plus un est vraie. Conclusion : la formule est vraie pour tout entier n, à partir de un.",
      T.l("Donc $P(n+1)$ est vraie.  Conclusion : la formule est vraie pour tout $n\\geq1$.", a=0.2, couleur="rouge"))
T.dit("Pourquoi factoriser, et pas développer ? Parce que le but contient n plus un. Si tu développes, tu fais disparaître ce que tu cherches, et tu devras refaire le chemin à l'envers.")

T.page("À toi : les nombres impairs", "Le nouveau terme : on remplace $n$ par $n+1$ dans le dernier terme.")
T.dit("Un deuxième exemple. On additionne les n premiers nombres impairs : un plus trois plus cinq, jusqu'à deux n moins un.",
      T.f(r"S_n=1+3+5+\dots+(2n-1)", a=0.4, h=65))
T.dit("Un. Un plus trois, quatre. Quatre plus cinq, neuf. Neuf plus sept, seize. Ce sont les carrés ! On devine : S, n égale n au carré.",
      T.l("$S_1=1,\\ S_2=4,\\ S_3=9,\\ S_4=16$", a=0.05), T.l("On devine $S_n=n^2$.", a=0.75, couleur="rouge", h=65))
T.pause("Quel terme ajoute-t-on pour passer de $S_n$ à $S_{n+1}$ ?", 8)
T.dit("Le dernier terme de S, n est deux n moins un. On remplace n par n plus un : deux fois, n plus un, moins un, c'est deux n plus un.",
      T.f(r"\text{Nouveau terme : }\ 2(n+1)-1=2n+1", a=0.35, h=62, couleur="vert"))
T.dit("Alors, si S, n égale n au carré, S, n plus un, égale n au carré plus deux n plus un. C'est une identité remarquable : n plus un, au carré. L'hérédité est démontrée.",
      T.f(r"S_{n+1}=S_n+(2n+1)=n^2+2n+1=(n+1)^2", a=0.25, h=75, cadre="vert"))
T.y += 8
T.dit("Avec l'initialisation, S un égale un égale un au carré, la formule est démontrée pour tous les entiers.",
      T.l("Avec $S_1=1=1^2$, la formule est vraie pour tout $n\\geq1$.", a=0.1))
T.resume(("La nouvelle somme, c'est l'ancienne plus un terme.", "$S_{n+1}=S_n+$ le nouveau terme."),
         ("On trouve ce terme en remplaçant n par n plus un dans le dernier.", "Nouveau terme : $n$ devient $n+1$ dans le dernier terme."),
         ("On écrit le but au brouillon, pour savoir où aller.", "On écrit le but au brouillon, pour savoir où aller."),
         ("On factorise avant de développer.", "On factorise avant de développer."))
