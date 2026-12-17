import json,re,unicodedata
M=json.load(open('mots.json',encoding='utf-8'))
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return re.sub(r"[^a-z0-9]","",s)
TOK=[(norm(w["m"]),w["d"],w["f"]) for w in M if norm(w["m"])]
import difflib
def _cherche(cible,occ,seuil):
    n=0;i=0
    while i<len(TOK):
        acc="";j=i;ok=False
        while j<len(TOK) and len(acc)<len(cible)+3:
            acc+=TOK[j][0]; j+=1
            if (seuil>=1 and acc==cible) or (seuil<1 and abs(len(acc)-len(cible))<=3 and difflib.SequenceMatcher(None,acc,cible).ratio()>=seuil):
                ok=True;break
        if ok:
            n+=1
            if n==occ: return i,j-1
            i=j if seuil<1 else i+1
        else: i+=1
    return None
def t(phrase,occ=1,fin=False):
    """instant où commence (ou finit) la occ-ième apparition de la suite de mots (exacte, sinon approchée)"""
    cible=norm(phrase); r=_cherche(cible,occ,1) or _cherche(cible,occ,0.84)
    if not r: raise KeyError((phrase,occ))
    return TOK[r[1]][2] if fin else TOK[r[0]][1]
def t2(a,b):
    try: return t(a)
    except KeyError: return t(b)
FIN=M[-1]["f"]
OX={"S22":0,"S21":800,"S19":1600,"SN":2400}
H={"S22":670,"S21":530,"S19":540,"SN":640}
EL=[]; CAM=[]
def cam(tt,sheet,cx,cy,s,dur=1.1):
    CAM.append((round(tt,2),(OX[sheet] if sheet else 0)+cx,cy,s,dur))
def hl(sh,x,y,w,tt,dur=.7,h=11): EL.append(dict(k="hl",x=OX[sh]+x,y=y,w=w,h=h,t=round(tt,2),d=dur))
def note(sh,x,y,txt,tt,cls="b",dur=.6): EL.append(dict(k="note",x=(OX[sh] if sh else 0)+x,y=y,txt=txt,t=round(tt,2),d=dur,cls=cls))
def ell(sh,cx,cy,rx,ry,tt,cls="r",dur=.7): EL.append(dict(k="ell",x=OX[sh]+cx,y=cy,rx=rx,ry=ry,t=round(tt,2),d=dur,cls=cls))
def craie(x,y,txt,size,tt,dur=.9): EL.append(dict(k="note",x=x,y=y,txt=txt,t=round(tt,2),d=dur,cls="craie",size=size))

# 1. Ouverture : les trois sujets sur la table
CAM.append((0,1097,290,0.53,0)); CAM.append((0.05,1097,298,0.565,t("voici le sujet")-0.3))
craie(330,-150,"Le problème du bac S2 : environ 10 points sur 20",64,t("le probleme vaut"))
craie(330,-80,"Chaque année : une étude de fonction",52,t("et chaque annee")+.2)
note("S22",230,-28,"Bac 2022",t("regardons ensemble"),"craie pt"); note("S21",230,-28,"Bac 2021",t("regardons ensemble")+.3,"craie pt"); note("S19",230,-28,"Bac 2019",t("regardons ensemble")+.6,"craie pt")
# 2. 2022 : la fonction
cam(t("voici le sujet"),"S22",297,330,1.02,1.3)
cam(t("regarde d abord"),"S22",300,96,3.0,1.2)
ell("S22",340,88,19,8,t("logarithm")-.3); ell("S22",339,106,13,13,t("racine carree")-.2)
note("S22",318,58,"ln … et une racine",t("racine carree")+.3,"r")
# 3. 2022 : les questions
cam(t("maintenant lisons"),"S22",300,152,2.45,1.2)
hl("S22",57,141,333,t("la premiere question")); note("S22",398,138,"① le domaine",t("le domaine de definition"))
cam(t("ensuite la continuite"),"S22",300,166,2.45,.8)
hl("S22",57,159,180,t("ensuite la continuite")); hl("S22",57,176,448,t("derivabilite")-.2,.9); note("S22",245,156,"② continuité, dérivabilité",t("la continuite"))
cam(t("puis les limites"),"S22",300,200,2.45,.8)
hl("S22",57,192,496,t("puis les limites"),1.0); hl("S22",72,210,92,t("avec leur interpretation"),.5); note("S22",175,208,"③ limites, asymptotes",t("les asymptotes"))
cam(t("plus bas"),"S22",300,285,2.45,.9)
hl("S22",57,274,328,t("plus bas")+.3); hl("S22",72,288,184,t("tableau de variation")-.2,.6); note("S22",392,272,"④ dérivée, variations",t("la derivee"))
hl("S22",57,312,93,t("et enfin tracer"),.5); note("S22",160,308,"⑤ la courbe",t("tracer la courbe"))
cam(t("dans la partie b"),"S22",300,420,2.45,1.2)
hl("S22",93,388,422,t("une equation"),.9); note("S22",345,399,"→ valeurs intermédiaires",t("valeurs intermediaires"))
hl("S22",93,423,213,t("puis une majoration"),.6); hl("S22",93,445,290,t("puis une majoration")+.6,.7); note("S22",316,420,"→ accroissements finis",t("accroissements finis"))
# 4. 2021
cam(t("prenons maintenant"),"S21",297,265,1.25,1.2)
cam(t("la fonction a change"),"S21",305,208,2.9,1.1)
ell("S21",259,194,13,8,t("une exponentielle")); ell("S21",317,194,24,8,t("logarithm",2)-.3)
cam(t("mais regarde"),"S21",292,262,2.4,1.0)
hl("S21",45,236,256,t("le domaine",2),.6); note("S21",330,233,"① le domaine",t("le domaine",2)+.3)
hl("S21",45,252,219,t("les limites",2),.6); note("S21",276,249,"③ limites",t("les limites",2)+.3)
hl("S21",45,271,172,t("la continuite",2),.5); hl("S21",45,307,450,t("derivabilite",2)-.2,.8); note("S21",228,267,"② continuité, dérivabilité",t("la continuite",2)+.4)
cam(t("la derivee",2)-.3,"S21",292,345,2.4,.9)
hl("S21",42,326,316,t("la derivee",2),.6); note("S21",368,323,"④ dérivée",t("la derivee",2)+.3)
hl("S21",42,341,386,t("les variations"),.6); note("S21",437,338,"variations",t("les variations")+.3)
cam(t("les asymptotes",2)-.3,"S21",292,405,2.4,.8)
hl("S21",42,384,525,t("les asymptotes",2),.8); hl("S21",42,399,98,t("les asymptotes",2)+.6,.3); note("S21",150,396,"③ asymptotes",t("les asymptotes",2)+.5)
hl("S21",42,432,163,t("la courbe",2),.5); note("S21",215,429,"⑤ la courbe",t("la courbe",2)+.3)
cam(t("ce sont les memes"),"S21",297,300,1.45,1.3)
# 5. 2019
cam(t("et en 2019"),"S19",330,36,2.8,1.3)
ell("S19",416,29,11,11,t("exponentielle",2)-.2)
cam(t("remarque la partie"),"S19",300,112,2.4,1.0)
hl("S19",54,89,64,t("la partie a"),.4); hl("S19",54,108,371,t("une fonction auxiliaire"),.9); note("S19",130,86,"fonction auxiliaire g",t("auxiliaire")+.2)
cam(t("son signe"),"S19",300,215,2.4,.9)
hl("S19",72,189,120,t("son signe"),.5); hl("S19",54,234,184,t("celui de la derivee"),.6); note("S19",200,186,"signe de g → signe de f ′",t("celui de la derivee")+.3)
cam(t("ensuite encore"),"S19",300,362,2.3,1.0)
hl("S19",54,317,326,t("les limites",3),.6); note("S19",392,313,"③ limites",t("les limites",3)+.3)
hl("S19",54,387,196,t("les variations",2),.5); note("S19",262,384,"④ variations",t("les variations",2)+.3)
hl("S19",54,354,478,t2("l asymptote","la symptote")-.2,.7); note("S19",60,366,"③ asymptote",t2("l asymptote","la symptote")+.3)
hl("S19",54,405,216,t("la courbe",3),.5); note("S19",282,402,"⑤ la courbe",t("la courbe",3)+.3)
# 6. Le secret
cam(t("tu vois le secret"),None,1097,310,0.56,1.6)
craie(250,700,"Les fonctions changent.",70,t("les fonctions changent"))
craie(1000,700,"Le squelette reste le même.",70,t("mais le squelette"))
# 7. ln et exp
cam(t("tu l as remarque"),"S22",330,96,2.5,1.5)
cam(t("ou une exponentielle")-.2,"S21",300,205,2.5,1.2)
cam(t("a d autres fonctions")-0.5,"S19",350,36,2.6,1.2)
hl("S19",318,31,86,t("polinome")-.1,.6,13)
note("S19",250,5,"… associée à un polynôme",t("polinome")+.3)
cam(t("dans ce parcours"),None,2330,310,0.95,1.8)
craie(2218,130,"ici :",40,t("sans logarithm")-.4,.4); craie(2218,172,"ni ln,",40,t("sans logarithm"),.5); craie(2218,214,"ni exp",40,t("sans logarithm")+.6,.5)
craie(2218,330,"ln, exp :",36,t("le logarithm et"),.6); craie(2218,370,"module",36,t("leur propre module"),.4); craie(2218,410,"suivant",36,t("leur propre module")+.4,.4)
# 8. Notre sujet
cam(t("voici donc ton sujet"),"SN",297,320,1.05,1.4)
cam(t("une fonction f"),"SN",262,92,3.0,1.2)
ell("SN",236,82,33,10,t("une racine",3),"b"); ell("SN",234,104,21,14,t("une fraction",2),"b")
note("SN",330,76,"une racine, une fraction",t("une fraction",2)+.5); note("SN",330,96,"ni ln, ni exp",t("pas de logarithm")+.3,"r")
# 9. Le même squelette
cam(t("et pourtant"),"SN",300,150,2.3,1.3)
hl("SN",43,135,321,t("partie a",2),.8); note("SN",374,131,"fonction auxiliaire g",t("auxiliaire",2))
hl("SN",54,166,410,t("avec le theoreme"),.8); note("SN",252,178,"→ valeurs intermédiaires",t("valeurs intermediaires",2))
cam(t("partie b",2),"SN",300,240,2.3,.9)
hl("SN",54,214,274,t("le domaine",3),.5); note("SN",340,210,"① le domaine",t("le domaine",3)+.2,dur=.4)
hl("SN",54,229,214,t("les limites",4),.5); note("SN",280,226,"③ limites",t("les limites",4)+.2,dur=.4)
hl("SN",68,245,307,t("les asymptotes",3),.5); hl("SN",54,259,334,t("les asymptotes",3)+.3,.4); hl("SN",68,280,405,t("les asymptotes",3)+.5,.4); note("SN",387,241,"③ asymptotes",t("les asymptotes",3)+.2,dur=.4)
cam(t("la continuite",3)-.2,"SN",300,315,2.3,.9)
hl("SN",54,294,158,t("la continuite",3),.4); hl("SN",68,309,335,t("derivabilite",3)-.1,.5); note("SN",224,291,"② continuité, dérivabilité",t("la continuite",3)+.3,dur=.5)
hl("SN",54,323,248,t("la derivee",4),.4); hl("SN",68,345,260,t("la derivee",4)+.3,.4); note("SN",314,320,"④ dérivée",t("la derivee",4)+.2,dur=.4)
hl("SN",68,366,171,t("les variations",3),.4); note("SN",251,363,"④ variations",t("les variations",3)+.2,dur=.4)
cam(t("la courbe",4)-.3,"SN",300,395,2.3,.8)
hl("SN",54,404,269,t("la courbe",4),.5); note("SN",335,400,"⑤ la courbe",t("la courbe",4)+.2,dur=.4)
cam(t("partie c"),"SN",300,445,2.3,.9)
hl("SN",43,422,275,t("partie c"),.7); note("SN",330,418,"la réciproque",t("la reciproque"))
cam(t("partie d"),"SN",300,535,2.3,1.0)
hl("SN",43,492,319,t("partie d"),.7); hl("SN",54,556,263,t("l inegalite",2),.6); hl("SN",54,573,326,t("pour approcher"),.7); note("SN",374,487,"accroissements finis",t("accroissements finis",2))
# 10. Le plan
cam(t("ce parcours te fait"),"SN",575,318,1.0,1.6)
craie(3050,20,"Le plan du parcours",50,t("ce parcours te fait")+.8)
for k,(txt,anc) in enumerate([("① Domaine et limites","d abord le domaine"),("② Continuité · valeurs intermédiaires",("ensuite la continuite",2)),("③ Dérivabilité · accroissements finis","puis la derivabilite"),("④ La courbe","puis la courbe"),("⑤ La réciproque",("et enfin",2))]):
    craie(3060,95+k*58,txt,36,t(*anc) if isinstance(anc,tuple) else t(anc),.7)
EL.append(dict(k="img",x=3050,y=405,w=395,t=round(t("a la fin"),2),d=1.8))
craie(3050,665,"… puis le sujet en entier, seul.",34,t("seul comme")-.3,.8)
# 11. La fin
cam(t("aujourd hui"),"SN",297,320,1.2,2.0)
cam(t("on commence"),"SN",245,219,3.0,1.4)
EL.append(dict(k="cadre",x=OX["SN"]+50,y=210,w=284,h=17,t=round(t("par le domaine"),2),d=.8))
note("SN",345,209,"← première étape",t("par le domaine")+.5,"r")
json.dump(dict(cam=sorted(CAM),el=EL,fin=FIN,ox=OX,h=H),open('scene.json','w'),ensure_ascii=False)
print(len(CAM),len(EL),FIN)
