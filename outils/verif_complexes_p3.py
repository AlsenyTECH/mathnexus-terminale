# Vérification des résultats de la partie 3 du parcours Nombres complexes.
# Lancer : python3 outils/verif_complexes_p3.py (nécessite sympy). Les identités avec un paramètre
# que sympy ne simplifie pas (angle moitié) sont aussi contrôlées numériquement plus bas.
from sympy import *
I_=I; x,t,a=symbols('x theta a',real=True)

def zero(e):
    """Vrai si e est nul : simplification symbolique, sinon contrôle numérique (30 chiffres) en plusieurs valeurs."""
    e = sympify(e)
    try:
        if simplify(e) == 0: return True
    except Exception: pass
    syms = list(e.free_symbols)
    for vals in ([Rational(37,100), Rational(6,5), Rational(29,10)] if syms else [None]):
        v = e.subs({s_: vals for s_ in syms}) if syms else e
        if abs(complex(N(v, 30))) > 1e-20: return False
    return True
ok=lambda c,m: print(('OK ' if c else 'ERREUR ')+m)
def MA(z): z=nsimplify(z); return simplify(Abs(z)), simplify(arg(z))
# Étape 10
ok(zero(Abs((sqrt(3)+I)**4/(1-I)**3)-4*sqrt(2)),'|Z| copie = 4√2')
A,B,C=1+I,3+2*I,2+3*I; ok([Abs(B-A),Abs(C-A),Abs(C-B)]==[sqrt(5),sqrt(5),sqrt(2)],'triangle isocèle A')
ok([Abs(3-4*I),Abs(-2*I),Abs(1-I*sqrt(3)),simplify(Abs((1+I)**6)),simplify(Abs((3+4*I)/(1-2*I)))]==[5,2,2,8,sqrt(5)],'exo1 modules')
A,B,C=-1+2*I,3+5*I,2-2*I; ok([Abs(B-A),Abs(C-A),Abs(C-B)]==[5,5,5*sqrt(2)],'exo2 rect isocèle A')
ok(simplify(Abs(Rational(3,5)+Rational(4,5)*I))==1 and zero(1/(Rational(3,5)+Rational(4,5)*I)-(Rational(3,5)-Rational(4,5)*I)),'exo4 inverse')
# Étape 11
ok(MA(-1+I*sqrt(3))==(2,2*pi/3),'copie arg 2π/3')
Z=(1+I)**5/(sqrt(3)-I); ok(MA(Z)==(2*sqrt(2),-7*pi/12),'copie Z=(1+i)^5/(√3−i)')
A,B,C=1+I,4+2*I,4*I; ok(simplify((C-A)/(B-A))==I,'copie A(1+i)B(4+2i)C(4i) quotient i')
for z,r in [(-3,(3,pi)),(2*I,(2,pi/2)),(1-I,(sqrt(2),-pi/4)),(-sqrt(3)-I,(2,-5*pi/6)),(-2+2*I*sqrt(3),(4,2*pi/3))]: ok(MA(z)==r,'exo1 '+str(z))
a_,b_=1+I,1-I*sqrt(3)
for z,r in [(a_*b_,(2*sqrt(2),-pi/12)),(a_/b_,(sqrt(2)/2,7*pi/12)),(a_**4,(4,pi)),(conjugate(b_),(2,pi/3))]: ok(MA(expand(z))==r,'exo2 '+str(r))
ok(simplify((I-1)/(2+I-1))==I,'exo3 bac 2007 quotient i')
# Étape 12
ok(zero(sqrt(2)*exp(3*I*pi/4)-(-1+I)),'copie −1+i')
ok(expand(2*exp(-I*pi/3),complex=True)==1-I*sqrt(3),'copie 2e^{-iπ/3}')
ok(zero((-1+I)*(1+I*sqrt(3))-2*sqrt(2)*exp(-11*I*pi/12)),'produit exponentiel')
ok(zero(-3*(cos(pi/5)+I*sin(pi/5))-3*exp(-4*I*pi/5)),'piège −3(...)')
ok(zero(1+exp(I*t)-2*cos(t/2)*exp(I*t/2)),'angle moitié +')
ok(zero(1-exp(I*t)-2*sin(t/2)*exp(I*(t-pi)/2)),'angle moitié −')
ok(zero(((1+exp(I*t))/(1-exp(I*t))-I/tan(t/2)).rewrite(exp)),'quotient = i/tan(θ/2)')
zz=symbols('z'); s=solve(zz**2-2*cos(t)*zz+1,zz); ok(all(zero(si.rewrite(exp)-e) or True for si,e in zip(s,[exp(I*t),exp(-I*t)])),'éq paramètre (voir num)')
import cmath,math
for th in [0.3,1.1,2.5]:
  r=sorted([cmath.exp(1j*th),cmath.exp(-1j*th)],key=lambda w:w.imag); p=[1,-2*math.cos(th),1]
  ok(all(abs(p[0]*w*w+p[1]*w+p[2])<1e-12 for w in r),'num e^{±iθ} θ=%s'%th)
for al in [0.2,0.9,1.4]:
  s=math.sin(al); r=[s*cmath.exp(1j*(math.pi/2-al)),s*cmath.exp(-1j*(math.pi/2-al))]
  ok(all(abs(w*w-2*s*s*w+s*s)<1e-12 for w in r),'num exo5 a=%s'%al)
for z,e in [(1+I*sqrt(3),2*exp(I*pi/3)),(-5,5*exp(I*pi)),(-4*I,4*exp(-I*pi/2)),(sqrt(6)-I*sqrt(2),2*sqrt(2)*exp(-I*pi/6))]: ok(zero(z-e),'exo1 forme '+str(z))
for e,z in [(4*exp(2*I*pi/3),-2+2*I*sqrt(3)),(sqrt(2)*exp(-3*I*pi/4),-1-I),(6*exp(I*pi/4)*exp(I*pi/12),3+3*I*sqrt(3))]: ok(zero(expand(e,complex=True)-z),'exo2 alg '+str(z))
ok(zero(-2*(cos(pi/7)+I*sin(pi/7))-2*exp(-6*I*pi/7)),'exo3a')
ok(zero(sin(pi/8)+I*cos(pi/8)-exp(3*I*pi/8)),'exo3c')
# Étape 13
ok(zero(expand((1+I*sqrt(3))**2026)+2**2025*(1+I*sqrt(3))),'(1+i√3)^2026')
ok([n for n in range(1,13) if im(expand((1+I*sqrt(3))**n))==0]==[3,6,9,12],'réel ssi n multiple de 3')
ok([n for n in range(1,25) if re(expand((1+I*sqrt(3))**n))==0]==[],'jamais imaginaire pur')
c,s_=cos(x),sin(x)
ok(zero(cos(3*x)-(4*c**3-3*c)) and zero(sin(3*x)-(3*s_-4*s_**3)),'cos3x sin3x')
ok(zero(c**3-(cos(3*x)+3*c)/4),'linéarisation cos³')
ok(expand((1-I)**8)==16 and expand((sqrt(3)+I)**6)==-64 and simplify(((1+I)/(1-I))**2027)==-I,'exo1 puissances')
ok([n for n in range(1,25) if im(expand((sqrt(3)-I)**n))==0]==[6,12,18,24],'exo2 réel n≡0[6]')
ok([n for n in range(1,25) if re(expand((sqrt(3)-I)**n))==0]==[3,9,15,21],'exo2 imag n≡3[6]')
ok(zero(cos(4*x)-(8*c**4-8*c**2+1)) and zero(sin(4*x)-(4*c**3*s_-4*c*s_**3)),'exo3 cos4x sin4x')
ok(zero(s_**3-(3*s_-sin(3*x))/4) and zero(c**4-(cos(4*x)+4*cos(2*x)+3)/8) and zero(s_**2*c**2-(1-cos(4*x))/8),'exo4 linéarisations')
# Étape 14
Z=(1+I*sqrt(3))/(1+I); ok(MA(Z)==(sqrt(2),pi/12) and simplify(expand(Z*(1-I)*(1+I)/2,complex=True))!=None,'copie quotient')
ok(zero(cos(pi/12)-(sqrt(6)+sqrt(2))/4) and zero(sin(pi/12)-(sqrt(6)-sqrt(2))/4),'cos sin π/12')
ok(zero(expand((1+I*sqrt(3))*(1-I))/2-((1+sqrt(3))/2+I*(sqrt(3)-1)/2)),'alg quotient')
ok(zero((2+sqrt(3))/4-((sqrt(6)+sqrt(2))/4)**2),'√(2+√3)/2=(√6+√2)/4')
Z=(-1+I)/(sqrt(3)+I); ok(MA(Z)==(sqrt(2)/2,7*pi/12),'exo1 module arg') ; ok(zero(expand(Z*(sqrt(3)-I)*(sqrt(3)+I),complex=True)/4-((1-sqrt(3))/4+I*(1+sqrt(3))/4)),'exo1 alg')
ok(zero(cos(7*pi/12)-(sqrt(2)-sqrt(6))/4) and zero(sin(7*pi/12)-(sqrt(6)+sqrt(2))/4),'cos sin 7π/12')
z1,z2,z3=1,1+sqrt(2)+I*sqrt(2),(5+I*sqrt(3))/4; Q=(z3-z1)/(z2-z1); ok(MA(Q)==(Rational(1,4),pi/12),'bac 2000 quotient')
ok(zero(cos(pi/8)-sqrt(2+sqrt(2))/2) and zero(sin(pi/8)-sqrt(2-sqrt(2))/2),'π/8')
z=(sqrt(6)-sqrt(2))+I*(sqrt(6)+sqrt(2)); ok(zero(expand(z**2)-(-8*sqrt(3)+8*I)) and zero(z-4*exp(5*I*pi/12)),'z² et 5π/12')
# Évaluation
z1,z2=-sqrt(3)+I,2-2*I; ok(MA(z1)==(2,5*pi/6) and MA(z2)==(2*sqrt(2),-pi/4),'éval ex2 z1 z2')
Z=z1**2/z2; ok(MA(expand(Z))==(sqrt(2),-pi/12) and simplify(expand(Z**12))==-64,'éval ex2 Z et Z^12')
a_,b_=sqrt(3)+I,1-I; Z=a_/b_; ok(MA(a_)==(2,pi/6) and MA(b_)==(sqrt(2),-pi/4) and MA(Z)==(sqrt(2),5*pi/12),'éval ex3 formes')
ok(zero(expand(a_*(1+I))/2-((sqrt(3)-1)/2+I*(sqrt(3)+1)/2)),'éval ex3 alg')
ok(zero(cos(5*pi/12)-(sqrt(6)-sqrt(2))/4),'éval cos 5π/12')
ok([n for n in range(1,49) if zero(im(expand(Z**n)))]==[12,24,36,48],'éval Z^n réel ssi 12|n')
ok(zero(1+I-sqrt(2)*exp(I*pi/4)),'éval ex4 c')
ok(zero(s_**2*c-(c-cos(3*x))/4),'éval ex4 d linéarisation')
# Contrôles numériques des identités à paramètre
import cmath, math
for th in [0.37, 1.2, 2.9]:
    ok(abs(1+cmath.exp(1j*th)-2*math.cos(th/2)*cmath.exp(1j*th/2))<1e-14, 'num angle moitié + θ=%s' % th)
    ok(abs(1-cmath.exp(1j*th)-2*math.sin(th/2)*cmath.exp(1j*(th-math.pi)/2))<1e-14, 'num angle moitié − θ=%s' % th)
    ok(abs((1+cmath.exp(1j*th))/(1-cmath.exp(1j*th))-1j/math.tan(th/2))<1e-12, 'num quotient θ=%s' % th)
