# Vérification du sujet fil rouge de l'accueil « Fonctions algébriques » (parties A à D).
# Lancer : python3 outils/verif_fonctions_accueil.py (nécessite sympy).
from sympy import Abs, N, Rational, diff, limit, nsolve, oo, simplify, sqrt, symbols

x, y = symbols('x y', real=True)
ok = lambda c, m: print(('OK      ' if c else 'ERREUR  ') + m)
R = Rational

g = x**3 - 3*x - 4
fg = x - 2 + sqrt(x**2 - 4*x)          # x <= 0 : |x| = -x
fd = (x**3 + 2) / (x**2 - 1)           # x > 0
alpha = nsolve(g, x, 2.2)

# Partie A
ok(diff(g, x) == 3*x**2 - 3 and g.subs(x, 0) == -4 and g.subs(x, 1) == -6, "A.1 : g' = 3x²−3, g(0) = −4, minimum g(1) = −6")
ok(g.subs(x, R(219, 100)) < 0 < g.subs(x, R(220, 100)), "A.2 : g(2,19) < 0 < g(2,20)")
ok(all(g.subs(x, v) < 0 for v in (0, R(1, 2), 1, 2)) and g.subs(x, 3) > 0, "A.3 : g < 0 sur [0;α[, g > 0 après α")
# Partie B
ok(all((v**2 + 4*abs(v)) >= 0 for v in (0, -1, -7, -100)), "B.1 : x² + 4|x| ≥ 0")
ok(abs(N(fg.subs(x, -10**6))) < 1e-5 and abs(N(fg.subs(x, -10**9))) < 1e-8, "B.2 : limite 0 en −∞ (asymptote y = 0)")
ok(limit(fd, x, 1, '-') == -oo and limit(fd, x, 1, '+') == oo and limit(fd, x, oo) == oo, "B.2 : −∞ en 1⁻, +∞ en 1⁺, +∞ en +∞")
ok(simplify(fd - x - (x + 2)/(x**2 - 1)) == 0, "B.3 a : f(x) = x + (x+2)/(x²−1)")
ok(limit(fd - x, x, oo) == 0, "B.3 b : y = x asymptote en +∞")
ok(((x + 2)/(x**2 - 1)).subs(x, R(1, 2)) < 0 < ((x + 2)/(x**2 - 1)).subs(x, 2), "B.3 b : courbe sous (D) sur ]0;1[, au-dessus sur ]1;+∞[")
ok(fg.subs(x, 0) == -2 and limit(fd, x, 0, '+') == -2, "B.4 a : f continue en 0, f(0) = −2")
ok(N(((fg + 2)/x).subs(x, -R(1, 10**8))) < -10**3 and limit((fd + 2)/x, x, 0, '+') == 0,
   "B.4 b : taux → −∞ à gauche (demi-tangente verticale), 0 à droite (demi-tangente horizontale)")
ok(all(N(diff(fg, x).subs(x, v)) < 0 for v in (-R(1, 100), -1, -10, -1000)), "B.5 a : f' < 0 pour x < 0")
ok(simplify(diff(fd, x) - x*g/(x**2 - 1)**2) == 0, "B.5 b : f'(x) = x g(x)/(x²−1)²")
ok(abs(N(fd.subs(x, alpha)) - N(3*(alpha + 2)/(alpha**2 - 1))) < 1e-12, "B.6 : f(α) = 3(α+2)/(α²−1)")
# Partie C
ok(fg.subs(x, -R(1, 2)) == -1, "C.2 : h(−1/2) = −1")
ok(diff(fg, x).subs(x, -R(1, 2)) == -R(2, 3), "C.2 : h'(−1/2) = −2/3, donc (h⁻¹)'(−1) = −3/2")
hinv = y/2 + 2 + 2/y
ok(all(abs(N(fg.subs(x, hinv.subs(y, v))) - v) < 1e-12 for v in (-2, -R(3, 2), -1, -R(1, 10))), "C.1 : J = [−2;0[ (h⁻¹(y) = y/2 + 2 + 2/y)")
# Partie D
phi = sqrt(3 + 4/x)
ok(abs(N(phi.subs(x, alpha)) - alpha) < 1e-12, "D.1 : φ(α) = α")
ok(2 <= N(phi.subs(x, 3)) <= N(phi.subs(x, 2)) <= 3, "D.2 : φ(K) ⊂ K (φ décroissante, φ(2) = √5, φ(3) = √(13/3))")
ok(all(N(Abs(diff(phi, x)).subs(x, 2 + R(k, 100))) <= R(1, 4) for k in range(101)), "D.2 : |φ'| ≤ 1/4 sur K")
u = 2.0
for n in range(8):
    assert abs(u - alpha) <= 0.25**n
    u = (3 + 4/u)**0.5
ok(abs(u - alpha) < 1e-4, "D.3 : |u_n − α| ≤ (1/4)^n et u_n → α ≈ %.4f" % alpha)
