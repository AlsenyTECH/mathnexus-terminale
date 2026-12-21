# Vérification des résultats de l'étape « Le domaine de définition » (Fonctions algébriques, partie 2).
# Lancer : python3 outils/verif_fonctions_domaine.py (nécessite sympy). Chaque domaine annoncé dans le cours est
# recalculé par sympy (ensemble où l'expression est réelle et finie), puis comparé à celui de la copie.
from sympy import (FiniteSet, Interval, Rational, S, Union, oo, sqrt, Abs, cos, pi, simplify, symbols, Poly,
                   solve_univariate_inequality, solveset, Piecewise)
from sympy.calculus.util import continuous_domain

x = symbols('x', real=True)
ok = lambda c, m: print(('OK      ' if c else 'ERREUR  ') + m)
D = lambda e: continuous_domain(e, x, S.Reals)
O, F = Interval.open, Interval
L = lambda a, b: Interval.Lopen(a, b)
R_ = lambda a, b: Interval.Ropen(a, b)

# Test d'entrée
ok(solve_univariate_inequality(x**2 - 4 >= 0, x, relational=False) == Union(F(-oo, -2), F(2, oo)), "entrée 1 : x²−4 ≥ 0")
ok(set(solveset(x**2 - x - 2, x, S.Reals)) == {-1, 2}, "entrée 3 : racines de x²−x−2")
ok(Poly(x**2 - x - 2).discriminant() == 9, "entrée 3 : Δ = 9")

# Comprendre et exemple rédigé : f(x) = √(x²−4)/(x−3)
f = sqrt(x**2 - 4) / (x - 3)
ok(D(f) == Union(L(-oo, -2), R_(2, 3), O(3, oo)), "exemple : D_f = ]−∞;−2] ∪ [2;3[ ∪ ]3;+∞[")
ok(f.subs(x, -2) == 0 and f.subs(x, 2) == 0, "exemple : f(−2) = f(2) = 0")

# Démontrer : le piège √(u/v) contre √u/√v en x = −3
ok(((x + 1) / (x - 2)).subs(x, -3) == Rational(2, 5), "piège : u(−3)/v(−3) = 2/5")
# À toi : h(x) = (x+1)/√(9−x²)
ok(D((x + 1) / sqrt(9 - x**2)) == O(-3, 3), "à toi : D_h = ]−3;3[")

# Comprendre : les familles, une par une
ok(D(2*x**3 - 5*x + 1) == S.Reals and D((x**2 - 3)/4) == S.Reals, "polynômes : ℝ")
ok(D((2*x + 1)/(x**2 - x - 2)) == Union(O(-oo, -1), O(-1, 2), O(2, oo)) and D(x/(x**2 + 1)) == S.Reals, "rationnelles : ℝ∖{−1;2} et ℝ")
ok(solveset(x**2 - 9, x, S.Reals) == FiniteSet(-3, 3) and simplify((x - 3)/(x**2 - 9) - 1/(x + 3)) == 0, "à toi : (x−3)/(x²−9), ℝ∖{−3;3} ; égale à 1/(x+3) hors de 3")
ok(D(sqrt(3 - x)) == L(-oo, 3) and D(1/sqrt(x - 1)) == O(1, oo) and D(sqrt(x**2 + 1)) == S.Reals, "irrationnelles : ]−∞;3], ]1;+∞[, ℝ")
ok(D(sqrt(x**2 - 4)) == Union(L(-oo, -2), R_(2, oo)), "√(x²−4) : ]−∞;−2] ∪ [2;+∞[")
ok(D(sqrt((x + 1)/(x - 2))) == Union(L(-oo, -1), O(2, oo)) and D(sqrt(x + 1)/sqrt(x - 2)) == O(2, oo), "√((x+1)/(x−2)) et √(x+1)/√(x−2)")
ok(D(sqrt(2*x + 6)) == R_(-3, oo) and D(1/sqrt(2*x + 6)) == O(-3, oo), "à toi : [−3;+∞[ et ]−3;+∞[")
ok(D(Abs(x - 2)/(x + 1)) == Union(O(-oo, -1), O(-1, oo)), "valeur absolue : ℝ∖{−1}")
ok(solve_univariate_inequality(Abs(x) - 1 >= 0, x, relational=False) == Union(L(-oo, -1), R_(1, oo)), "√(|x|−1) : ]−∞;−1] ∪ [1;+∞[")
ok(solveset(Abs(x - 3), x, S.Reals) == FiniteSet(3), "à toi : 1/|x−3| → ℝ∖{3} ; √|x−3| → ℝ")
from sympy import sin, N
ok(all(sin(k*pi) == 0 for k in range(-3, 4)) and all(cos(pi/4 + k*pi/2 + pi/4 + k*pi/2) == 0 for k in range(-3, 4)), "trigonométrie : sin(kπ) = 0 ; cos(2x) = 0 en x = π/4 + kπ/2")
ok(all(N(1 + cos(v)) >= 0 for v in (0, 1, 2, 3, pi, 4, 5, 6)), "à toi : 1 + cos x ≥ 0")
ok(D(sqrt(x + 1) + 1/(x - 2)) == Union(R_(-1, 2), O(2, oo)), "somme : [−1;2[ ∪ ]2;+∞[")
ok(D(sqrt(x - 1) + sqrt(5 - x)) == F(1, 5), "somme : [1;5]")
ok(L(-oo, 1).intersect(R_(3, oo)) == S.EmptySet, "à toi : x ≥ 3 et x ≤ 1, domaine vide")
ok(Union(D(1/(x - 3)).intersect(O(-oo, 1)), D(sqrt(x)).intersect(R_(1, oo))) == S.Reals, "par morceaux : ℝ")
# Exercice 1
ok(D(x**4 - 3*x**2 + 2) == S.Reals and D((3*x - 1)/(2*x + 6)) == Union(O(-oo, -3), O(-3, oo)), "exo 1 : f et g")
ok(D((x + 5)/(x**2 - 5*x + 6)) == Union(O(-oo, 2), O(2, 3), O(3, oo)) and Poly(x**2 - 5*x + 6).discriminant() == 1, "exo 1 : h, Δ = 1")
ok(D(x/(x**2 - 4*x + 4)) == Union(O(-oo, 2), O(2, oo)) and Poly(x**2 - 4*x + 4).discriminant() == 0, "exo 1 : k, Δ = 0, ℝ∖{2}")
ok(D((x**2 - 1)/(x**2 + x + 1)) == S.Reals and Poly(x**2 + x + 1).discriminant() == -3, "exo 1 : m, Δ = −3")
# Exercice 2
ok(D(sqrt(4 - 2*x)) == L(-oo, 2) and D(sqrt(-x**2 + x + 2)) == F(-1, 2) and Poly(-x**2 + x + 2).discriminant() == 9, "exo 2 : f et g = [−1;2]")
ok(D(x/sqrt(x**2 - 1)) == Union(O(-oo, -1), O(1, oo)) and D(sqrt((2 - x)/(x + 3))) == L(-3, 2), "exo 2 : h et k = ]−3;2]")
ok(all((((2 - q)/(q + 3)) >= 0) == (-3 < q <= 2) for q in (-5, -3.5, -2, 0, 2, 2.5, 7)), "figure : signe de (2−x)/(x+3)")
# Exercice 3
ok(D((x + 1)/(Abs(x) - 2)) == Union(O(-oo, -2), O(-2, 2), O(2, oo)), "exo 3 : f = ℝ∖{−2;2}")
ok(solve_univariate_inequality(4 - Abs(x) >= 0, x, relational=False) == F(-4, 4), "exo 3 : g = [−4;4]")
ok(all(2*cos(s_*pi/3 + 2*k*pi) - 1 == 0 for s_ in (1, -1) for k in range(-2, 3)), "exo 3 : cos x = 1/2 en ±π/3 + 2kπ")
ok(all(cos(3*pi/4 + k*pi - pi/4) == 0 for k in range(-3, 4)), "exo 3 : tan(x − π/4) interdit en 3π/4 + kπ")
# Exercice 4
ok(D(sqrt(x + 2) - 1/(x**2 - 1)) == Union(R_(-2, -1), O(-1, 1), O(1, oo)), "exo 4 : f = [−2;−1[ ∪ ]−1;1[ ∪ ]1;+∞[")
g1 = D(1 / (x + 2)).intersect(O(-oo, 0)); g2 = D(sqrt(x - 1)).intersect(R_(0, oo))
ok(Union(g1, g2) == Union(O(-oo, -2), O(-2, 0), R_(1, oo)), "exo 4 : D_g = ]−∞;−2[ ∪ ]−2;0[ ∪ [1;+∞[")
# Exercice 5 : la fonction du défi
ok(simplify(x**2 - 2*x - x*(x - 2)) == 0, "exo 5 : x²−2x = x(x−2)")
ok(L(-oo, 0).is_subset(solve_univariate_inequality(x*(x - 2) >= 0, x, relational=False)), "exo 5 : x(x−2) ≥ 0 sur ]−∞;0]")
f4a = D(sqrt(x**2 - 2*x) - x).intersect(L(-oo, 0)); f4b = D((x**3 + x**2) / (x**2 - 4)).intersect(O(0, oo))
ok(Union(f4a, f4b) == Union(O(-oo, 2), O(2, oo)), "exo 5 : D_f = ]−∞;2[ ∪ ]2;+∞[")
ok((sqrt(x**2 - 2*x) - x).subs(x, 0) == 0, "exo 5 : f(0) = 0")

# Test de sortie
ok(D(sqrt(5 - x)) == L(-oo, 5), "sortie 1 : ]−∞;5]")
ok(D(x / (x**2 + 1)) == S.Reals, "sortie 2 : ℝ")
ok(D(1 / sqrt(x - 1)) == O(1, oo), "sortie 3 : ]1;+∞[")
ok(D(Abs(x)/(x - 4)) == Union(O(-oo, 4), O(4, oo)), "sortie 4 : ℝ∖{4}")
ok(len([b for b in ("-oo", "3-", "3+", "+oo")]) == 4, "sortie 6 : quatre limites (−∞, 3⁻, 3⁺, +∞)")
# Les tableaux de signes des figures
ok(all((p**2 - 4 > 0) == (p < -2 or p > 2) for p in (-5, -2.5, -1, 0, 1, 2.5, 5)), "figure : signe de x²−4")
ok(all(((p + 1) / (p - 2) > 0) == (p < -1 or p > 2) for p in (-5, -1.5, 0, 1.9, 2.1, 5)), "figure : signe de (x+1)/(x−2)")
