# Vérification des résultats de l'étape « Les outils de la dynamique » (Dynamique, partie 1).
# Lancer : python3 outils/verif_dynamique_outils.py (nécessite sympy). Les valeurs sont recalculées en fractions exactes ;
# le trajet du chariot, la caisse et la piste ABC sont aussi refaits par simulation pas à pas du TCI, sans aucune formule.
import sys
from sympy import Rational as Q, sqrt, symbols, solve, simplify, sin, cos, pi, N

g = 10
echecs = 0


def ok(c, m):
    global echecs
    echecs += not c
    print(("OK      " if c else "ERREUR  ") + m)


def simuler(m, force, v0=0.0, distance=None, dt=1e-5):
    """Intègre m dv/dt = force jusqu'à `distance` (ou jusqu'à l'arrêt). Rend (durée, distance, vitesse)."""
    t = x = 0.0
    v = float(v0)
    a = force / m
    while (distance is None or x < distance) and (v > 0 or t == 0):
        v2 = v + a * dt
        x += (v + v2) / 2 * dt
        v = v2
        t += dt
    return t, x, v


proche = lambda a, b, e=2e-3: abs(a - b) < e
s30, c30 = sin(pi / 6), cos(pi / 6)

# Test d'entrée
ok(Q(54) / Q(36, 10) == 15, "entrée 1 : 54 km/h = 15 m/s")
x, v, v0, a, t = symbols("x v v0 a t", positive=True)
ok(simplify((a*t + v0)**2 - v0**2 - 2*a*(a*t**2/2 + v0*t)) == 0, "entrée 2 : v² − v0² = 2a(x − x0)")

# Fiches
ok(20 * 0 + 40 == 40, "fiche 1 : F = f = 40 N à vitesse constante")
ok(g*s30 - Q(4, 2) == 3 and abs(N(2*g*c30) - 17.3) < 0.05, "fiche 2 : a = 3 m/s², R_N ≈ 17,3 N")
ok(s30**2 + c30**2 == 1 and N(c30) > N(s30), "figure projection : composantes sin (plan) et cos (perpendiculaire)")
ok(Q(1, 2) * g == 5, "fiche 2 bis : livre, 5 N")
ok(Q(1, 2)*1000*20**2 == 200000 and Q(200000, 8000) == 25, "fiche 3 : arrêt en 25 m")
ok(proche(simuler(1000, -8000, 20)[1], 25), "fiche 3 : arrêt en 25 m (simulation)")
ok(Q(8**2, 2*g) == Q(32, 10), "fiche 4 : h = 3,2 m")
ok(proche(simuler(1, -g, 8)[1], 3.2), "fiche 4 : h = 3,2 m (simulation)")
ok(Q(1, 2)*(8**2 - 2*g*Q(16, 10)) == g*Q(16, 10), "figure énergie : E_c = E_p à mi-hauteur (1,6 m)")
ok(Q(2000*3, 3000) == 2, "fiche 5 : wagons, v' = 2 m/s")

# Exemple : le trajet du chariot
AB = Q(5, 2)
aa = g*s30
ok(aa == 5 and sqrt(2*aa*AB) == 5 and sqrt(2*aa*AB)/aa == 1, "chariot a) : a = 5, v_B = 5 m/s, t = 1 s")
ok(AB*s30 == Q(5, 4) and sqrt(2*g*AB*s30) == 5, "chariot a) : h = 1,25 m ; TEC et E_m donnent 5 m/s")
T, _, V = simuler(2, float(2*g*s30), 0, 2.5)
ok(proche(T, 1) and proche(V, 5), "chariot a) : simulation")
ok(Q(2*5, 5) == 2, "chariot c) : v' = 2 m/s")
ok((Q(1, 2)*2*25, Q(1, 2)*5*4) == (25, 10), "chariot c) : 25 J avant, 10 J après, 15 J perdus")
ok(Q(1, 2)*5*4/5 == 2 and proche(simuler(5, -5, 2)[1], 2), "chariot d) : DE = 2 m (calcul et simulation)")

# Exercice guidé : la caisse
ok(20*g == 200 and Q(80 - 40, 20) == 2, "guidé 1-2 : R_N = 200 N, a = 2 m/s²")
ok((80 - 40)*4 == 160 and sqrt(Q(2*160, 20)) == 4 and 2*2*4 == 16, "guidé 3 : 160 J, v_B = 4 m/s, TCI d'accord")
T, _, V = simuler(20, 40, 0, 4)
ok(Q(4, 2) == 2 and proche(T, 2) and proche(V, 4), "guidé 4 : t = 2 s (calcul et simulation)")
ok(Q(1, 2)*20*16/40 == 4 and proche(simuler(20, -40, 4)[1], 4), "guidé 5 : BC = 4 m (calcul et simulation)")

# Exercice 2 : l'ascenseur
ok([500*(g + z) for z in (2, 0, -2)] == [6000, 5000, 4000], "exo 2 : 6000, 5000, 4000 N")
ok([Q(21, 10)/Q(175, 100), Q(14, 10)/Q(175, 100)] == [Q(6, 5), Q(4, 5)], "figure ascenseur : longueurs des tensions à l'échelle")

# Exercice 3 : les patineurs
vA = symbols("vA")
ok(solve(60*vA + 40*3, vA) == [-2], "exo 3 a : v_A = −2 m/s")
ok(40*(3/Q(1, 2)) == 240 and 60*(2/Q(1, 2)) == 240, "exo 3 b : 240 N des deux côtés")

# Exercice 4 : la piste ABC
m, L, BC, f = Q(1, 2), Q(36, 10), 2, Q(5, 2)
ok(sqrt(2*L/aa) == Q(6, 5) and aa*Q(6, 5) == 6, "exo 4 q3 : t = 1,2 s, v_B = 6 m/s")
ok(2*f*BC/m == 20 and sqrt(36 - 2*f*BC/m) == 4, "exo 4 q4 : v_C = 4 m/s")
T, _, V = simuler(0.5, float(m*g*s30), 0, 3.6)
ok(proche(T, 1.2) and proche(V, 6) and proche(simuler(0.5, -2.5, 6, 2)[2], 4), "exo 4 q3-4 : simulation")
ok(L*s30 == Q(18, 10) and m*g*L*s30 == 9 and m*16/2 == 4 and f*BC == 5, "exo 4 q5 : 9 J, 4 J, perte 5 J = f·BC")
ok(m*4/(2*m) == 2 and Q(1, 2)*2*m*4 == 2, "exo 4 q6 : v' = 2 m/s, 4 J puis 2 J")

print("%d erreur(s)" % echecs)
sys.exit(1 if echecs else 0)
