# -*- coding: utf-8 -*-
"""Dynamique, étape « circulaires-2 ». Valeurs contrôlées par outils/verif_dynamique_suite.py."""
from cours import *

T = TUTO = Lecon("dyn-circulaires-2", "Décollage, looping et virage")
T.objectif([
    ("Bonjour ! On continue les cercles, avec les cas où l'objet peut quitter sa trajectoire : la bosse et le looping. Puis les cercles horizontaux.", "La bosse, le looping, les cercles horizontaux."),
    ("Les questions : où décolle-t-il ? De quelle hauteur faut-il partir pour réussir le tour ?", "Où décolle-t-il ? De quelle hauteur partir ?"),
    ("Les outils ne changent pas : T E C, puis T C I sur n. Avec une seule idée nouvelle : l'objet touche la piste tant que la réaction est positive.", ["Toujours : TEC, puis TCI sur $\\vec n$.", "!Contact tant que $R_N\\geq0$"]),
    ("Pourquoi ? Une piste peut pousser l'objet. Elle ne peut jamais le tirer.", "~Une piste pousse. Elle ne tire jamais."),
])
# looping : 60 px = 0,1 m environ ; R = 150 px pour 0,4 m
R, CX, CY = 150, 800, 440
BAS = CY + R
def tour(h, n=130):
    """h en rayons ; rend les points (dans le temps) depuis le bas, et l'éventuel décrochage."""
    g, th, pts, dt = 10 / .4, 0.0, [], .0006
    v2_0, k = 2 * g * h, 0
    vol = None
    while len(pts) < 900:
        if vol is None:
            v2 = v2_0 - 2 * g * (1 - cos(th))
            if v2 + g * cos(th) <= 0 or v2 <= 0:
                vol = [CX + (R - 13) * sin(th), CY + (R - 13) * cos(th), sqrt(max(v2, 0)) * cos(th) * R, -sqrt(max(v2, 0)) * sin(th) * R]
                continue
            th += sqrt(v2) * dt
            q = (CX + (R - 13) * sin(th), CY + (R - 13) * cos(th))
            if th >= 2 * pi: break
        else:
            vol[0] += vol[2] * dt; vol[1] += vol[3] * dt; vol[3] += g * R * dt
            q = (vol[0], vol[1])
            if vol[1] > BAS - 13 or (hypot(vol[0] - CX, vol[1] - CY) > R - 11 and k > 40 and vol[1] > CY): break
        k += 1
        if k % 12 == 0: pts.append(q)
    return pts
from math import hypot
XD = 330
def rampe(h):
    H = h * R
    d = [(XD - 170, BAS - H), (XD, BAS)]
    n = 40
    return [(XD - 170 + 170 * (i / n) ** 2, BAS - 13 - H * (1 - (i / n) ** 2)) for i in range(n + 1)] + [(XD + (CX - XD) * i / 26, BAS - 13) for i in range(1, 27)]
import tuto as _t
def piste_loop(h):
    p = echant(lambda u: (CX + R * sin(u), CY + R * cos(u)), 0, 2 * pi, 60)
    return [mobile("cer", "point", CX, BAS, r=1, couleur="noir"), suit("cer", p, 0.05, trace="noir"), trait("r1", XD - 170, BAS - h * R, XD, BAS, couleur="noir", d=0.1), trait("r2", XD, BAS, 1180, BAS, couleur="noir", d=0.1)]
T.section("Regarde", "Arriver en haut ne suffit pas : il faut y arriver assez vite.")
T.fait(efface(), duree=0.6)
T.dit("Regarde ce looping. On lâche la bille exactement à la hauteur du sommet. Deux rayons. Est-ce que ça passe ?", ecrire("ti", 40, 82, "Départ à la hauteur du sommet :  h = 2R", couleur="rouge", taille=36), *piste_loop(2), mobile("b", "balle", *rampe(2)[0], couleur="rouge", r=13))
T.fait(suit("b", rampe(2), 1.6), duree=1.6)
T.fait(suit("b", tour(2), 2.2, trace="rouge", tirets=True), duree=2.6)
T.dit("Non. Elle décroche avant le sommet. Maintenant, partons un peu plus haut.")
T.fait(efface(), duree=0.5)
T.fait(ecrire("ti", 40, 82, "Départ plus haut :  h = 2,6 R", couleur="vert", taille=36, d=0.6), *piste_loop(2.6), mobile("b", "balle", *rampe(2.6)[0], couleur="vert", r=13), duree=0.8)
T.fait(suit("b", rampe(2.6), 1.6), duree=1.6)
T.fait(suit("b", tour(2.6), 2.4, trace="vert", tirets=True), duree=2.6)
T.dit("Cette fois, elle fait le tour. Voyons pourquoi, et calculons la hauteur minimale.")
T.page("Le looping", "Au sommet, le centre est en dessous. Donc n est vers le bas. Et les deux forces aussi : le poids et la réaction.", fig="circ-looping", w=500, hmax=380, fx=750, section="Le looping", note="Au sommet, il faut encore de la vitesse.")
T.l("La vitesse au sommet, avec le T E C. La bille est descendue de h moins deux R.", "TEC :  $v_S^2=2g(h-2R)$")
T.l("Puis le T C I sur n : m g plus la réaction égale m v carré sur R.", "TCI :  $mg+R_N=m\\dfrac{v_S^2}{R}$")
T.l("Elle touche la piste si la réaction est positive. Donc v carré doit être au moins g R.", "$R_N\\geq0$   donc   $v_S^2\\geq gR$")
T.l("On remplace : deux g, fois h moins deux R, plus grand que g R. On trouve h plus grand que cinq demi de R.", "$2g(h-2R)\\geq gR$", "!$h\\geq\\frac52R$")
T.l("Pas deux R : deux R et demi. Il faut arriver en haut avec de la vitesse.", "*Piège : croire que $h=2R$ suffit.")
T.page("La bosse", "Deuxième cas : la bosse. Un solide part du sommet, presque sans vitesse, et glisse. À quel angle décolle-t-il ?", fig="circ-dome", w=460, hmax=330, fx=780, section="La bosse", note="Décollage : la réaction s'annule.")
T.l("Le centre est en bas. C'est donc le poids qui est vers le centre, et la réaction vers l'extérieur. Le signe a changé.", "Vers le centre : $mg\\cos\\theta-R_N=m\\dfrac{v^2}{R}$")
T.l("Le T E C donne v carré : deux g R, fois un moins cosinus thêta.", "TEC :  $v^2=2gR(1-\\cos\\theta)$")
T.l("On remplace. La réaction vaut m g, fois trois cosinus thêta moins deux.", "$R_N=mg(3\\cos\\theta-2)$")
T.l("Il décolle quand elle s'annule : cosinus thêta égale deux tiers. Quarante-huit degrés. Quelle que soit la masse, quel que soit le rayon.", "$R_N=0$   donne", "!$\\cos\\theta=\\frac23$ ,  $\\theta\\approx48^\\circ$")
T.page("Les cercles horizontaux", "Dernier cas : le cercle horizontal. Le pendule qui tourne, ou la voiture dans un virage relevé. La hauteur ne change pas, la vitesse non plus. Le T E C ne sert à rien.", fig="circ-virage", w=560, hmax=260, fx=690,
       section="Cercle horizontal", note="L'accélération est horizontale : les axes sont l'horizontale et la verticale.")
T.l("On écrit seulement le T C I, sur deux axes. La verticale, et n, horizontal, vers le centre.", "Verticale :  $R_N\\cos\\alpha=mg$", "Vers le centre :  $R_N\\sin\\alpha=m\\dfrac{v^2}{R}$")
T.l("On divise la deuxième équation par la première. La réaction et la masse disparaissent.", "!$\\tan\\alpha=\\dfrac{v^2}{Rg}$")
T.l("À vingt mètres par seconde, dans un virage de cent mètres de rayon, il faut relever la route de vingt-deux degrés environ.", "20 m/s, R = 100 m :  $\\alpha\\approx22^\\circ$")
T.l("Le piège : prendre les axes le long de la pente. Ici, l'accélération est horizontale.", "*Piège : projeter le long de la pente.")
T.atoi("À toi. Le calcul te donne une réaction de moins trois newtons en un point de la piste. Qu'est-ce que cela veut dire ?", "Une piste ne peut pas tirer. Donc l'objet a déjà quitté la piste avant ce point.", "+$R_N<0$ : l'objet a déjà quitté la piste.",
       ecrit="Le calcul donne $R_N=-3$ N en un point de la piste. Qu'est-ce que cela veut dire ?")
T.resume([
    ("Un : contact, réaction positive. Décollage, réaction nulle.", "Contact : $R_N\\geq0$. Décollage : $R_N=0$."),
    ("Deux : looping, il faut partir d'au moins deux rayons et demi.", "Looping : $h\\geq\\frac52R$."),
    ("Trois : sur une bosse, le centre est en bas, et le signe change.", "Bosse : le centre est en bas, le signe change."),
    ("Quatre : cercle horizontal, pas de T E C. Je projette sur la verticale et vers le centre.", "Cercle horizontal : verticale et centre."),
], "À toi : les fiches, puis le wagonnet de l'exercice guidé. À bientôt !")
