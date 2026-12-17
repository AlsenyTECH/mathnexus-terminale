# Vérification du sujet fil rouge de l'accueil « Fonctions algébriques » (parties A à D).
#   f(x) = sqrt(x² − 2x) − x si x ≤ 0 ; f(x) = (x³ + x²)/(x² − 4) si x > 0 ; g(x) = x³ − 12x − 8.
# Lancer : python3 outils/verif_fonctions_accueil.py (nécessite sympy).
from sympy import Abs, N, Rational, diff, limit, nsolve, oo, simplify, sqrt, symbols

x, y = symbols('x y', real=True)
ok = lambda c, m: print(('OK      ' if c else 'ERREUR  ') + m)
R = Rational

g = x**3 - 12*x - 8
fg = sqrt(x**2 - 2*x) - x              # x <= 0
fd = (x**3 + x**2) / (x**2 - 4)        # x > 0
alpha = nsolve(g, x, 3.7)

# Partie A
ok(diff(g, x) == 3*x**2 - 12 and g.subs(x, 0) == -8 and g.subs(x, 2) == -24, "A.1 : g' = 3x²−12, g(0) = −8, minimum g(2) = −24")
ok(g.subs(x, R(375, 100)) < 0 < g.subs(x, R(376, 100)), "A.2 : g(3,75) < 0 < g(3,76)")
ok(all(g.subs(x, v) < 0 for v in (0, 1, 2, 3)) and g.subs(x, 4) > 0, "A.3 : g < 0 sur [0;α[, g > 0 après α")
# Partie B
ok(all(v*(v - 2) >= 0 for v in (0, -1, -7, -100)), "B.1 : x² − 2x = x(x−2) ≥ 0 pour x ≤ 0 ; D_f = ℝ∖{2}")
ok(N(fg.subs(x, -10**6)) > 10**6 and limit(fd, x, 2, '-') == -oo and limit(fd, x, 2, '+') == oo and limit(fd, x, oo) == oo,
   "B.2 : +∞ en −∞, −∞ en 2⁻, +∞ en 2⁺, +∞ en +∞")
ok(abs(N((fg - (-2*x + 1)).subs(x, -10**7))) < 1e-6, "B.3 a : f(x) − (−2x+1) → 0 en −∞")
ok(all(N((fg - (-2*x + 1)).subs(x, v)) < 0 for v in (-R(1, 10), -1, -10, -1000)), "B.3 a : courbe sous la droite y = −2x+1")
ok(simplify(fd - (x + 1) - (4*x + 4)/(x**2 - 4)) == 0 and limit(fd - x - 1, x, oo) == 0, "B.3 b : f(x) = x+1+(4x+4)/(x²−4), asymptote y = x+1")
ok(((4*x + 4)/(x**2 - 4)).subs(x, 1) < 0 < ((4*x + 4)/(x**2 - 4)).subs(x, 3), "B.3 b : sous (D) sur ]0;2[, au-dessus sur ]2;+∞[")
ok(fg.subs(x, 0) == 0 and limit(fd, x, 0, '+') == 0, "B.4 a : f continue en 0, f(0) = 0")
ok(N((fg/x).subs(x, -R(1, 10**8))) < -10**3 and limit(fd/x, x, 0, '+') == 0,
   "B.4 b : taux → −∞ à gauche (demi-tangente verticale), 0 à droite (demi-tangente horizontale)")
ok(simplify(diff(fg, x) - ((x - 1)/sqrt(x**2 - 2*x) - 1)) == 0 and all(N(diff(fg, x).subs(x, v)) < 0 for v in (-R(1, 100), -1, -10, -1000)),
   "B.5 a : f'(x) = (x−1)/√(x²−2x) − 1 < 0 pour x < 0")
ok(simplify(diff(fd, x) - x*g/(x**2 - 4)**2) == 0, "B.5 b : f'(x) = x g(x)/(x²−4)²")
ok(abs(N(fd.subs(x, alpha)) - N((3*alpha + 2)/2)) < 1e-12, "B.6 : f(α) = (3α+2)/2 ≈ %.3f" % N(fd.subs(x, alpha)))
# Partie C
ok(fg.subs(x, -R(2, 3)) == 2, "C.2 : h(−2/3) = 2")
ok(diff(fg, x).subs(x, -R(2, 3)) == -R(9, 4), "C.2 : h'(−2/3) = −9/4, donc (h⁻¹)'(2) = −4/9")
hinv = -y**2/(2*y + 2)
ok(all(abs(N(fg.subs(x, hinv.subs(y, v))) - v) < 1e-12 for v in (0, R(1, 2), 2, 10)), "C.1 : J = [0;+∞[ (h⁻¹(y) = −y²/(2y+2))")
# Partie D
phi = sqrt(12 + 8/x)
ok(abs(N(phi.subs(x, alpha)) - alpha) < 1e-12, "D.1 : φ(α) = α")
ok(all(N(Abs(diff(phi, x)).subs(x, 3 + R(k, 100))) <= R(1, 8) for k in range(101)), "D.2 : |φ'| ≤ 1/8 sur K = [3;4]")
ok(all(abs(N(phi.subs(x, 3 + R(k, 50))) - alpha) <= abs(3 + k/50 - alpha)/8 + 1e-12 for k in range(51)), "D.3 : |φ(x) − α| ≤ (1/8)|x − α| sur K")
ok(abs(N(phi.subs(x, R(375, 100))) - alpha) <= 2e-3, "D.4 : |φ(3,75) − α| = %.5f ≤ 2×10⁻³" % abs(N(phi.subs(x, R(375, 100))) - alpha))
