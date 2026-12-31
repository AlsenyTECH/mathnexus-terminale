"""Partie 5 · Solides reliés, chute dans un fluide.

Calculs contrôlés par outils/verif_dynamique_suite.py. Sources d'inspiration : cours et séries de Wahab Diop, fascicules TS2, bac S2 2013
(viscosité d'une huile) ; énoncés réécrits. Poulies de masse négligeable : la poulie qui tourne avec une inertie est au programme S1.
"""
from moteur.blocs import a_retenir, etape, examen, exercice, qcm, retenir, video

from _fiches import cas, en_plus, guide_court, modele, p, tableau, volet
from _figures import figure

CORPS = {}

CORPS["solides-relies"] = etape(
    qcm("entree", [
        (r"Deux solides reliés par un fil tendu ont, à chaque instant :", [r"la même valeur de vitesse", r"la même énergie cinétique", r"la même quantité de mouvement"], 0,
         r"Le fil ne s'allonge pas : si l'un avance de \(1\ \mathrm{cm}\), l'autre aussi."),
        (r"Un camion tire une remorque. La remorque tire le camion en arrière avec une force :", [r"plus petite", r"de même valeur", r"nulle"], 1, r"Actions réciproques."),
        (r"Un objet de \(2\ \mathrm{kg}\) descend en accélérant, retenu par un fil. La tension du fil est (\(g=10\mss\)) :", [r"égale à \(20\ \mathrm N\)", r"plus grande que \(20\ \mathrm N\)", r"plus petite que \(20\ \mathrm N\)"], 2,
         r"\(mg-T=ma\gt0\), donc \(T\lt mg\)."),
    ]),

    # 1. Comprendre
    r"""<h4>Une caisse, un fil, une masse qui descend</h4>
<p>Une caisse sur une table est reliée par un fil à une masse suspendue. On lâche. <strong>Quelle accélération ? Quelle tension ?</strong></p>
<p>Une seule règle : un objet à la fois, un TCI par objet. Puis on ajoute les deux équations, et la tension disparaît.</p>
"""
    + video("dyn-poulie.mp4", 'Fil et poulie, plan incliné, fil qui casse, remorque', "4 min 44")
    + r"""<h4>Le bon choix du système</h4>
<p>Une force n'apparaît dans le TCI que si elle est <strong>extérieure</strong> au système. Donc :</p>"""
    + tableau(["Je cherche", "Je prends comme système"],
              [["La tension", "<strong>un seul objet</strong> : la tension devient une force extérieure"], ["L'accélération, sans la tension", "<strong>tous les objets ensemble</strong> : les tensions sont intérieures"],
               ["Une vitesse après une distance", "l'ensemble, avec le <strong>TEC</strong>"]])
    + retenir(corps=p(r"<strong>Fil inextensible et tendu</strong> : les deux objets ont la même valeur de vitesse et d'accélération.",
                      r"<strong>Fil et poulie de masse négligeable, sans frottement</strong> : la tension a la même valeur aux deux bouts du fil, \(T_1=T_2=T\)."), label="Les deux hypothèses à écrire")
    + p(r"<strong>Un axe par objet.</strong> Avec une poulie, un objet avance à l'horizontale et l'autre descend. On prend pour chacun un axe <strong>dans le sens de son mouvement</strong>. L'accélération \(a\) a "
        r"alors le même signe partout.")
    + modele("Fil et poulie : table et masse suspendue", figure("rel-poulie", alt="Un solide m1 sur une table lisse, relié par un fil passant sur une poulie à une masse m2 qui descend."), r"L'accélération commune et la tension.", r"TCI pour chaque solide, puis on ajoute. Pour une vitesse : TEC sur l'ensemble.", r"<p>Table lisse :</p>\[a=\frac{m_2\,g}{m_1+m_2}\qquad T=m_1a\]", r"Écrire \(T=m_2g\). Ce serait vrai si \(m_2\) était immobile ; ici, elle descend en accélérant.", p(r"\(m_1=3\ \mathrm{kg}\), \(m_2=2\ \mathrm{kg}\), départ sans vitesse, \(g=10\mss\).", r"<strong>Solide 1</strong>, axe vers la poulie : \(T_1=m_1a\). \((1)\) (Sur la verticale : \(R_N=m_1g\).)",
              r"<strong>Solide 2</strong>, axe vers le bas : \(m_2g-T_2=m_2a\). \((2)\)", r"Fil et poulie sans masse : \(T_1=T_2=T\). \((1)+(2)\) : \(m_2g=(m_1+m_2)\,a\), donc <u>\(a=\dfrac{m_2g}{m_1+m_2}\)</u> \(=\dfrac{20}{5}\), <u>\(a=4\mss\)</u>. "
              r"<u>\(T=m_1a=\dfrac{m_1m_2\,g}{m_1+m_2}\)</u> \(=3\times4\), <u>\(T=12\ \mathrm N\)</u> (moins que \(20\ \mathrm N\)).", r"<strong>Vitesse après \(h=0{,}5\ \mathrm m\)</strong>. Façon 1 : <u>\(v=\sqrt{2ah}\)</u> \(=\sqrt4\), <u>\(v=2\ms\)</u>. Façon 2, TEC sur l'ensemble : "
              r"\(\frac12(m_1+m_2)v^2=m_2gh\), donc \(v=\sqrt{\dfrac{2m_2gh}{m_1+m_2}}=2\ms\). Les travaux des deux tensions se compensent."), volet("Deux masses de part et d'autre d'une poulie (machine d'Atwood)",
                  figure("rel-atwood", alt="Deux masses m1 et m2 suspendues de part et d'autre d'une poulie.")
                  + p(r"\(m_1\gt m_2\) : 1 descend, 2 monte. \(m_1g-T=m_1a\) et \(T-m_2g=m_2a\).", r"On ajoute : <u>\(a=\dfrac{m_1-m_2}{m_1+m_2}\,g\)</u>, puis <u>\(T=m_2\,(g+a)\)</u>.",
                      r"Exemple : \(3\ \mathrm{kg}\) et \(2\ \mathrm{kg}\) : \(a=2\mss\) et \(T=2\,(10+2)=24\ \mathrm N\). Si les masses sont égales, \(a=0\) : repos, ou vitesse constante si on l'a lancé."))),

    # 2. Les cas voisins
    p(r"<strong>Les cas voisins.</strong> Même routine : le sens du mouvement, un TCI par objet, puis j'ajoute.")
    + cas("La remorque", figure("rel-remorque", alt="Une voiture de masse m1 tire une remorque de masse m2 ; forces motrice, frottements et tensions de la barre."), r"La tension de la barre et la force motrice.", r"TCI pour la remorque seule (tension), puis pour l'ensemble (force motrice).", r"\[T=f_2+m_2a\qquad F=f_1+f_2+(m_1+m_2)\,a\]", r"Mettre la force motrice \(F\) dans le bilan de la remorque. Elle agit sur la voiture ; la remorque ne sent que la barre.", p(r"Voiture \(m_1=1000\ \mathrm{kg}\), \(f_1=300\ \mathrm N\) ; remorque \(m_2=500\ \mathrm{kg}\), \(f_2=150\ \mathrm N\) ; \(a=1\mss\).",
            r"<strong>Système : la remorque.</strong> Sur \((Ox)\) : \(T-f_2=m_2a\), donc <u>\(T=f_2+m_2a\)</u> \(=150+500\), <u>\(T=650\ \mathrm N\)</u>.",
            r"<strong>Système : l'ensemble.</strong> La barre est intérieure. \(F-f_1-f_2=(m_1+m_2)\,a\), donc <u>\(F=f_1+f_2+(m_1+m_2)\,a\)</u> \(=450+1500\), <u>\(F=1950\ \mathrm N\)</u>.",
            r"<strong>Contrôle</strong>, voiture seule : \(F-T'-f_1=1950-650-300=1000=m_1a\).", r"À vitesse constante, \(a=0\) : la barre tire encore, avec \(T=f_2=150\ \mathrm N\)."))
    + cas("Plan incliné et poulie", figure("rel-incline", alt="Un solide m1 sur un plan incliné, relié par un fil et une poulie en haut du plan à une masse m2 suspendue."), r"Le sens du mouvement, l'accélération, la tension.", r"On compare d'abord ce qui tire de chaque côté, puis TCI pour chaque solide.", r"<p>Si \(m_2\) descend :</p>\[a=\frac{m_2g-m_1g\sin\alpha-f}{m_1+m_2}\qquad T=m_2(g-a)\]", r"Choisir le sens au hasard quand il y a du frottement. Si le résultat est négatif, il ne suffit pas de changer le signe de \(a\) : \(\vec f\) aurait changé de sens, et il faut tout refaire.", p(r"\(m_1=m_2=2\ \mathrm{kg}\), \(\alpha=30^\circ\), \(f=4\ \mathrm N\).", r"<strong>Quel sens ?</strong> D'un côté \(m_2g=20\ \mathrm N\), de l'autre \(m_1g\sin\alpha=10\ \mathrm N\) : l'écart, \(10\ \mathrm N\), dépasse \(f\). "
              r"\(m_2\) descend, \(m_1\) monte.", r"<strong>Solide 1</strong>, vers le haut du plan : \(T-m_1g\sin\alpha-f=m_1a\). <strong>Solide 2</strong>, vers le bas : \(m_2g-T=m_2a\).",
              r"On ajoute : <u>\(a=\dfrac{m_2g-m_1g\sin\alpha-f}{m_1+m_2}\)</u> \(=\dfrac{20-10-4}{4}\), <u>\(a=1{,}5\mss\)</u>. <u>\(T=m_2(g-a)\)</u> \(=2\,(10-1{,}5)\), <u>\(T=17\ \mathrm N\)</u>."))
    + cas("Le fil casse", figure("rel-incline", alt="Le même montage ; le fil casse alors que le solide 1 monte."), r"Ce que fait chaque solide après la rupture.", r"Un nouveau TCI pour chacun, <strong>sans \(\vec T\)</strong>. Vitesse de départ : celle au moment de la rupture.", r"<p>Solide 2 : chute libre, \(a=g\).</p><p>Solide 1 : il monte encore, freiné, \(a=-\left(g\sin\alpha+\dfrac f{m_1}\right)\), s'arrête, puis redescend s'il peut.</p>", r"Dire que le solide 1 s'arrête ou redescend aussitôt. Il a une vitesse : il continue de monter.", p(r"Suite de l'exemple du plan incliné. Le fil casse \(2\ \mathrm s\) après le départ.", r"À cet instant : \(v=at=1{,}5\times2=3\ms\).", r"<strong>Solide 1</strong> : \(-m_1g\sin\alpha-f=m_1a'\), donc <u>\(a'=-\left(g\sin\alpha+\dfrac{f}{m_1}\right)\)</u> \(=-5-2=-7\mss\). "
              r"Il parcourt encore <u>\(d=-\dfrac{v^2}{2a'}\)</u> \(=\dfrac{9}{14}\), <u>\(d\approx0{,}64\ \mathrm m\)</u>.", r"\(m_1g\sin\alpha=10\ \mathrm N\gt f=4\ \mathrm N\) : ensuite, <u>il redescend</u>, avec \(a''=g\sin\alpha-\dfrac{f}{m_1}=5-2=3\mss\)."))
    + volet("Pour aller plus loin (facultatif) : le pendule dans un véhicule", cas("Le pendule dans un véhicule", figure("rel-vehicule", alt="Un pendule accroché au plafond d'un véhicule qui accélère vers la droite s'incline vers l'arrière."), r"L'angle du fil, ou l'accélération du véhicule.", r"TCI pour la boule, dans le référentiel <strong>terrestre</strong>. Vue du sol, elle a la même accélération que le véhicule.", r"\[\tan\alpha=\frac ag\qquad T=m\sqrt{g^2+a^2}\]", r"Se placer dans le véhicule et écrire que les forces se compensent. Un véhicule qui accélère n'est pas un référentiel galiléen : le TCI n'y est pas valable.", p(r"\(a=2{,}5\mss\), \(m=100\ \mathrm g\).", r"TCI : \(\vec P+\vec T=m\vec a\). Sur la verticale : \(T\cos\alpha-mg=0\). Sur l'horizontale : \(T\sin\alpha=ma\).",
              r"On divise : <u>\(\tan\alpha=\dfrac ag\)</u> \(=\dfrac{2{,}5}{10}\), <u>\(\alpha\approx14^\circ\)</u>. <u>\(T=m\sqrt{g^2+a^2}\)</u> \(=0{,}1\sqrt{106{,}25}\), <u>\(T\approx1{,}03\ \mathrm N\)</u>.",
              r"Le pendule s'incline <strong>vers l'arrière</strong> au démarrage, vers l'avant au freinage, et reste vertical à vitesse constante."))),

    # 3. Avec un guide
    p(r"Deux solides, un fil, et une surprise au milieu : le fil se détend.")
    + guide_court(p(r"Une caisse \(m_1=4\ \mathrm{kg}\) est posée sur une table horizontale, où le frottement vaut \(f=8\ \mathrm N\). Un fil passant sur une poulie la relie à une masse \(m_2=2\ \mathrm{kg}\), "
              r"suspendue à \(h=1\ \mathrm m\) du sol. On lâche tout sans vitesse. Fil inextensible, fil et poulie de masse négligeable. \(g=10\mss\).")
            + figure("rel-poulie", alt="La caisse m1 sur la table et la masse m2 suspendue."), [(r"Écris le TCI pour chaque solide, projeté sur l'axe de son mouvement.", p(r"Caisse : \(T\) vers l'avant, \(f\) vers l'arrière. Masse : axe vers le bas."),
              p(r"Caisse : \(T-f=m_1a\). Masse : \(m_2g-T=m_2a\) (même \(a\), même \(T\)).")),
             (r"Calcule l'accélération, puis la tension.", p(r"Ajoute les deux équations."), p(r"\(m_2g-f=(m_1+m_2)\,a\), donc <u>\(a=\dfrac{m_2g-f}{m_1+m_2}\)</u> \(=\dfrac{20-8}{6}\), <u>\(a=2\mss\)</u>. <u>\(T=f+m_1a\)</u> \(=8+8\), <u>\(T=16\ \mathrm N\)</u>.")),
             (r"Avec quelle vitesse et à quelle date \(m_2\) touche-t-elle le sol ?", p(r"Elle parcourt \(h\) en partant du repos."), p(r"<u>\(v=\sqrt{2ah}\)</u> \(=\sqrt4\), <u>\(v=2\ms\)</u>. <u>\(t=\dfrac va\)</u>, <u>\(t=1\ \mathrm s\)</u>.")),
             (r"Retrouve cette vitesse avec le TEC appliqué à l'ensemble.", p(r"Quels travaux ne sont pas nuls ?"), p(r"\(\frac12(m_1+m_2)v^2-0=m_2gh-fh\), donc <u>\(v=\sqrt{\dfrac{2h\,(m_2g-f)}{m_1+m_2}}\)</u>, <u>\(v=2\ms\)</u>.")),
             (r"Que devient la caisse après l'arrivée de \(m_2\) au sol ? Calcule la distance qu'elle parcourt encore.", p(r"Le fil se détend : \(T=0\). La caisse a encore sa vitesse."),
              p(r"Il ne reste que \(\vec f\) sur l'axe : \(-f=m_1a'\), donc \(a'=-\dfrac{f}{m_1}=-2\mss\). \(0-v^2=2a'd\), donc <u>\(d=\dfrac{m_1v^2}{2f}\)</u>, <u>\(d=1\ \mathrm m\)</u>. Elle ralentit, puis s'arrête.")),
             (r"Quelle masse \(m_2\) minimale faut-il pour que la caisse démarre ?", p(r"On suppose que le frottement peut aller jusqu'à \(8\ \mathrm N\)."), p(r"Il faut \(m_2g\gt f\), donc \(m_2\gt\dfrac fg\), <u>\(m_2\gt0{,}8\ \mathrm{kg}\)</u>."))], garde=3, sujet='cet exercice'),

    # 4. Seul
    exercice(1, "★★", p(r"<strong>Mesurer \(g\) avec deux masses.</strong> Deux masses \(m_1=0{,}6\ \mathrm{kg}\) et \(m_2=0{,}4\ \mathrm{kg}\) sont suspendues de part et d'autre d'une poulie idéale. Lâchée sans vitesse, \(m_1\) descend de \(1\ \mathrm m\) en "
                 r"\(1{,}01\ \mathrm s\).")
               + figure("rel-atwood", alt="Deux masses suspendues de part et d'autre d'une poulie.")
               + p(r"a) Établis l'expression de l'accélération.", r"b) Déduis de la mesure la valeur de \(a\), puis celle de \(g\).", r"c) Calcule la tension du fil.", r"d) Pourquoi ne pas simplement lâcher une masse et chronométrer ?"), p(r"\(h=\frac12at^2\). Écris le TCI pour chaque masse, avec un axe dans le sens de son mouvement."), p(r"a) \(m_1g-T=m_1a\) et \(T-m_2g=m_2a\). On ajoute : <u>\(a=\dfrac{m_1-m_2}{m_1+m_2}g=0{,}2\,g\)</u>.", r"b) \(a=\dfrac{2h}{t^2}=\dfrac{2}{1{,}02}\), <u>\(a\approx1{,}96\mss\)</u>. \(g=\dfrac{a}{0{,}2}\), <u>\(g\approx9{,}8\mss\)</u>.",
                 r"c) \(T=m_2(g+a)=0{,}4\times11{,}8\), <u>\(T\approx4{,}7\ \mathrm N\)</u>.", r"d) En chute libre, \(1\ \mathrm m\) dure \(0{,}45\ \mathrm s\) : l'erreur du chronomètre compterait beaucoup plus. Le montage ralentit la chute."))
    + exercice(2, "★★★ type bac", p(r"<strong>Montée, rupture, retour.</strong> Un solide \(S_1\) (\(m_1=1\ \mathrm{kg}\)) est sur un plan incliné de \(\alpha=30^\circ\), où le frottement vaut \(f=2{,}5\ \mathrm N\) pendant le mouvement. Un fil passant sur une poulie le relie à "
                 r"\(S_2\) (\(m_2=1{,}5\ \mathrm{kg}\)), suspendu. On lâche tout sans vitesse. Fil inextensible, fil et poulie de masse négligeable, \(g=10\mss\).")
               + figure("rel-incline", alt="S1 sur le plan incliné, relié à S2 suspendu.")
               + p(r"1. Fais le bilan des forces sur chaque solide.", r"2. Montre que \(S_2\) descend, puis établis l'expression de l'accélération. Calcule-la.", r"3. Calcule la tension du fil.",
                   r"4. Calcule la vitesse après \(1{,}5\ \mathrm m\) de parcours, et la durée.", r"5. Le fil casse à cet instant. Calcule la nouvelle accélération de \(S_1\) et la distance qu'il parcourt encore en montant.",
                   r"6. Montre que \(S_1\) redescend. Avec quelle vitesse repasse-t-il à son point de départ ?"), p(r"Trois phases pour \(S_1\) : montée tirée, montée seul, descente. À chaque phase : un nouveau schéma et une nouvelle accélération."), p(r"1. \(S_1\) : \(\vec P_1\), \(\vec R_N\), \(\vec T_1\) vers le haut du plan, \(\vec f\) vers le bas du plan. \(S_2\) : \(\vec P_2\), \(\vec T_2\) vers le haut.",
                 r"2. \(m_2g=15\ \mathrm N\) ; \(m_1g\sin\alpha+f=7{,}5\ \mathrm N\) : \(S_2\) l'emporte et descend. \(S_1\) : \(T-m_1g\sin\alpha-f=m_1a\). \(S_2\) : \(m_2g-T=m_2a\). On ajoute : "
                 r"<u>\(a=\dfrac{m_2g-m_1g\sin\alpha-f}{m_1+m_2}\)</u> \(=\dfrac{7{,}5}{2{,}5}\), <u>\(a=3\mss\)</u>.",
                 r"3. \(T=m_2(g-a)=1{,}5\times7\), <u>\(T=10{,}5\ \mathrm N\)</u>.", r"4. <u>\(v=\sqrt{2ad}\)</u> \(=\sqrt{2\times3\times1{,}5}\), <u>\(v=3\ms\)</u>. <u>\(t=\dfrac va\)</u> \(=\dfrac33\), <u>\(t=1\ \mathrm s\)</u>.",
                 r"5. Sans fil : \(-m_1g\sin\alpha-f=m_1a'\), donc <u>\(a'=-\left(g\sin\alpha+\dfrac{f}{m_1}\right)\)</u>, <u>\(a'=-7{,}5\mss\)</u>. <u>\(d'=-\dfrac{v^2}{2a'}\)</u> \(=\dfrac{9}{15}\), <u>\(d'=0{,}6\ \mathrm m\)</u>.",
                 r"6. \(m_1g\sin\alpha=5\ \mathrm N\gt f=2{,}5\ \mathrm N\) : il redescend. \(\vec f\) est maintenant vers le haut du plan : \(a''=g\sin\alpha-\dfrac{f}{m_1}=5-2{,}5=2{,}5\mss\). Il est à \(1{,}5+0{,}6=2{,}1\ \mathrm m\) du départ : "
                 r"<u>\(v'=\sqrt{2a''(d+d')}\)</u> \(=\sqrt{2\times2{,}5\times2{,}1}\), <u>\(v'\approx3{,}2\ms\)</u>."), p(r"Dans le barème, « fil inextensible, donc même accélération » et « poulie de masse négligeable, donc même tension » méritent d'être écrits."))
    + en_plus('le petit train (★)', p(r"<strong>Le petit train.</strong> Une locomotive de \(20\ \mathrm t\) tire deux wagons de \(10\ \mathrm t\) chacun, sur une voie horizontale, avec \(a=0{,}5\mss\). On néglige les frottements.",
               r"a) Calcule la force motrice.", r"b) Calcule la force dans l'attache entre la locomotive et le premier wagon, puis entre les deux wagons.", r"c) Quelle attache doit être la plus solide ?"), p(r"a) Système : tout le train. b) Système : ce qui est <strong>derrière</strong> l'attache."), p(r"a) <u>\(F=m_{\text{train}}\,a\)</u> \(=40\,000\times0{,}5\), <u>\(F=20\,000\ \mathrm N\)</u>.", r"b) Derrière la première attache : deux wagons. <u>\(T_1=2m_w\,a\)</u> \(=20\,000\times0{,}5\), <u>\(T_1=10\,000\ \mathrm N\)</u>. Derrière la seconde : un wagon, "
               r"<u>\(T_2=5000\ \mathrm N\)</u>.", r"c) <u>La première</u> : elle tire tout le reste."))
    + en_plus("l'accéléromètre du car rapide (★★)", p(r"<strong>L'accéléromètre du car rapide.</strong> Une amulette de \(50\ \mathrm g\) pend au rétroviseur. Au démarrage, le fil fait \(20^\circ\) avec la verticale. \(g=10\mss\).",
                 r"a) Calcule l'accélération du car et la tension du fil.", r"b) Plus tard, le fil est vertical alors que le car roule. Que peux-tu dire de son mouvement, sur cette route droite ?", r"c) Au freinage, \(a=-3\mss\). Dans quel sens et de quel "
                 r"angle le fil s'incline-t-il ?"), p(r"Référentiel terrestre. L'amulette a la même accélération que le car."), p(r"a) \(T\cos\alpha=mg\) et \(T\sin\alpha=ma\) : <u>\(a=g\tan\alpha\)</u>, <u>\(a\approx3{,}6\mss\)</u>. <u>\(T=\dfrac{mg}{\cos\alpha}\)</u> \(=\dfrac{0{,}5}{\cos20^\circ}\), <u>\(T\approx0{,}53\ \mathrm N\)</u>.",
                 r"b) \(\alpha=0\) donne \(a=0\) : <u>vitesse constante</u>.", r"c) \(\tan\alpha=\dfrac{|a|}{g}=0{,}3\) : <u>\(17^\circ\), vers l'avant</u>.")),

    qcm("sortie", [
        (r"Pour calculer la tension d'une barre d'attelage, le système est :", [r"la voiture et la remorque ensemble", r"la remorque seule", r"la barre et la route"], 1, r"La tension doit être une force extérieure."),
        (r"Deux masses égales, de part et d'autre d'une poulie idéale, sont lancées à \(1\ms\). Ensuite :", [r"elles s'arrêtent aussitôt", r"elles accélèrent", r"elles gardent \(1\ms\)"], 2, r"\(a=0\) : principe de l'inertie."),
        (r"Une masse suspendue à un fil descend en accélérant. La tension est :", [r"plus petite que \(mg\)", r"égale à \(mg\)", r"plus grande que \(mg\)"], 0, r"\(mg-T=ma\)."),
        (r"Dans un bus qui freine, un pendule penche :", [r"vers l'arrière", r"vers l'avant", r"d'aucun côté"], 1, r"\(\vec a\) est vers l'arrière ; la tension doit avoir une composante vers l'arrière."),
        (r"Un solide qui monte un plan, tiré par un fil, voit le fil casser. Juste après :", [r"il continue de monter en ralentissant", r"il redescend aussitôt", r"il s'arrête net"], 0, r"Sa vitesse ne s'annule pas d'un coup."),
    ]),
    a_retenir([
        r"Tension cherchée : un seul objet. Accélération : l'ensemble, ou j'ajoute les deux équations.", r"Fil tendu : même \(a\). Fil et poulie sans masse : même \(T\).",
        r"Un axe par objet, dans le sens de son mouvement.", r"Le fil casse ou se détend : \(T=0\), et je refais le bilan. La vitesse, elle, ne change pas d'un coup.",
        r"Pendule dans un véhicule : \(\tan\alpha=\dfrac ag\), référentiel terrestre.",
    ]),
)

# ---------------------------------------------------------------- Chute dans un fluide
CORPS["chute-fluide"] = etape(
    qcm("entree", [
        (r"La poussée d'Archimède sur une bille plongée dans l'huile vaut :", [r"le poids de la bille", r"le poids de l'huile déplacée", r"le volume de la bille"], 1, r"\(\Pi=\rho_{\text{huile}}V g\), vers le haut."),
        (r"Un objet tombe à vitesse constante dans l'air. Les forces :", [r"se compensent", r"sont toutes nulles", r"se réduisent au poids"], 0, r"Principe de l'inertie."),
        (r"La masse d'une bille de volume \(V\) et de masse volumique \(\rho\) est :", [r"\(\dfrac{V}{\rho}\)", r"\(\dfrac{\rho}{V}\)", r"\(\rho V\)"], 2, r"\(\mathrm{kg\cdot m^{-3}}\times\mathrm{m^3}=\mathrm{kg}\)."),
    ]),

    # 1. Comprendre
    r"""<h4>Une bille dans l'huile</h4>
<p>On lâche une bille dans un tube d'huile. Elle accélère, puis sa vitesse se stabilise. <strong>Pourquoi ?</strong></p>
<p>Parce que le frottement grandit avec la vitesse, jusqu'à compenser le reste. Au début : TCI. À la fin : principe de l'inertie.</p>
"""
    + video("dyn-fluide.mp4", 'La chute freinée : équation, courbe, viscosité', "4 min 12")
    + r"""<h4>L'histoire en trois temps</h4>
<p>On lâche une bille dans l'huile.</p>
<ol>
<li><strong>Au départ</strong>, \(v=0\) : pas encore de frottement. Elle accélère.</li>
<li><strong>Ensuite</strong>, plus elle va vite, plus le fluide la freine. Elle accélère de moins en moins.</li>
<li><strong>À la fin</strong>, le frottement a tellement grandi que les forces se compensent. La vitesse ne change plus : c'est la <strong>vitesse limite</strong>.</li>
</ol>
"""
    + figure("fluide-forces", alt="Une bille tombe dans l'huile : le poids vers le bas, la poussée d'Archimède et le frottement vers le haut.")
    + retenir(corps=p(r"Poids : \(P=mg=\rho Vg\), vers le bas.", r"Poussée d'Archimède : \(\Pi=\rho_fVg\), vers le haut (\(\rho_f\) : masse volumique du <strong>fluide</strong>).",
                      r"Frottement fluide : \(\vec f=-k\vec v\). Pour une bille de rayon \(r\) : \(f=6\pi\eta rv\), où \(\eta\) est la viscosité."), label="Les trois forces")
    + r"""<h4>Que me demande-t-on, et quel outil je prends ?</h4>"""
    + tableau(["La question", "L'outil"], [["L'équation différentielle", "<strong>TCI</strong>, avec \\(a=\\dfrac{dv}{dt}\\)"], ["La vitesse limite", "<strong>Principe de l'inertie</strong>, ou \\(\\dfrac{dv}{dt}=0\\) dans l'équation"],
                                           ["La viscosité", "Je mesure \\(v_\\ell\\), puis je tire \\(\\eta\\) de sa formule"]])
    + p(r"<strong>Attention</strong> : l'accélération n'est pas constante. Les formules \(v=at+v_0\) et \(x=\frac12at^2\) sont interdites pendant la phase de départ.")
    + modele("L'équation différentielle", figure("fluide-forces", alt="Les trois forces sur la bille, axe vertical vers le bas."), r"L'équation que vérifie \(v(t)\).", r"TCI projeté sur la verticale, vers le bas.", r"\[\frac{dv}{dt}+\frac v\tau=C\]\[\tau=\frac mk\qquad C=g\left(1-\frac{\rho_f}{\rho}\right)\]<p>\(\tau\) est le <strong>temps caractéristique</strong>, en secondes. \(C\) est l'accélération au départ.</p>", r"Mettre la masse volumique de la bille dans la poussée d'Archimède. C'est le <strong>fluide</strong> qui pousse.", p(r"Système : la bille. Référentiel terrestre supposé galiléen. TCI : \(\vec P+\vec\Pi+\vec f=m\vec a\).", r"Sur \((Oz)\) vers le bas : \(mg-\rho_fVg-kv=m\dfrac{dv}{dt}\).",
            r"On divise par \(m=\rho V\) : \(\dfrac{dv}{dt}=g-\dfrac{\rho_f}{\rho}g-\dfrac kmv\).", r"Donc \(\dfrac{dv}{dt}+\dfrac kmv=g\left(1-\dfrac{\rho_f}\rho\right)\). On identifie : <u>\(\tau=\dfrac mk\) et \(C=g\left(1-\dfrac{\rho_f}\rho\right)\)</u>."), volet("\\(\\tau\\) pour une bille", p(r"\(m=\rho\,\dfrac43\pi r^3\) et \(k=6\pi\eta r\), donc \(\tau=\dfrac{2\rho r^2}{9\eta}\). Plus la bille est petite ou le fluide visqueux, plus \(\tau\) est court."))),

    # 2. Les cas voisins
    p(r"<strong>Les cas voisins.</strong> L'équation est la même. On s'en sert de deux façons : lire une courbe, ou mesurer une viscosité.")
    + cas("La vitesse limite et la courbe", figure("fluide-courbe", alt="La vitesse en fonction du temps : elle monte vite, puis se stabilise à 3 m/s. La tangente à l'origine coupe l'asymptote à 0,4 s."), r"\(v_\ell\) et \(\tau\), par le calcul ou sur la courbe.", r"À la limite, \(\dfrac{dv}{dt}=0\).", r"\[v_\ell=C\,\tau\]<p>Sur la courbe : \(v_\ell\) est la valeur de l'asymptote ; \(\tau\) est la date où la <strong>tangente à l'origine</strong> coupe cette asymptote.</p>"
            r"<p>Après \(5\tau\), on considère que la vitesse limite est atteinte.</p>", r"Lire \(\tau\) à l'endroit où la courbe devient plate. Elle ne l'est qu'après environ \(5\tau\).", p(r"Sur la courbe : l'asymptote est à \(3\), donc <u>\(v_\ell=3\ms\)</u>. La tangente la coupe à <u>\(\tau=0{,}4\ \mathrm s\)</u>.", r"Accélération au départ : à \(t=0\), \(v=0\), donc \(\dfrac{dv}{dt}=C=\dfrac{v_\ell}\tau=\dfrac{3}{0{,}4}\), "
              r"<u>\(7{,}5\mss\)</u>. C'est la pente de la tangente.", r"Régime permanent après \(5\tau=2\ \mathrm s\)."), volet("La solution de l'équation", p(r"\(v(t)=v_\ell\left(1-e^{-t/\tau}\right)\), si la bille part sans vitesse.", r"<strong>Vérification.</strong> \(\dfrac{dv}{dt}=\dfrac{v_\ell}\tau e^{-t/\tau}\). Donc \(\dfrac{dv}{dt}+\dfrac v\tau="
                  r"\dfrac{v_\ell}\tau e^{-t/\tau}+\dfrac{v_\ell}\tau-\dfrac{v_\ell}\tau e^{-t/\tau}=\dfrac{v_\ell}\tau=C\). Et \(v(0)=0\).", r"À \(t=\tau\) : \(v=0{,}63\,v_\ell\). À \(t=5\tau\) : \(v=0{,}993\,v_\ell\).")))
    + cas("Mesurer une viscosité", figure("fluide-forces", alt="La bille tombe dans l'huile à vitesse constante."), r"La viscosité \(\eta\) du fluide.", r"Principe de l'inertie, une fois la vitesse limite atteinte : \(\vec P+\vec\Pi+\vec f=\vec 0\).", r"\[v_\ell=\frac{2r^2g\,(\rho-\rho_f)}{9\eta}\qquad\eta=\frac{2r^2g\,(\rho-\rho_f)}{9\,v_\ell}\]", r"Laisser le rayon en millimètres, ou prendre le diamètre pour le rayon : \(r\) est au carré, l'erreur est énorme.", p(r"Bille d'acier : \(r=1\ \mathrm{mm}\), \(\rho=7800\ \mathrm{kg\cdot m^{-3}}\). Glycérine : \(\rho_f=1260\ \mathrm{kg\cdot m^{-3}}\), \(\eta=1{,}0\ \mathrm{Pa\cdot s}\).",
              r"\(\frac43\pi r^3\rho g-\frac43\pi r^3\rho_fg-6\pi\eta rv_\ell=0\). On simplifie par \(\pi r\) : \(6\eta v_\ell=\frac43r^2g(\rho-\rho_f)\), d'où la formule.",
              r"<u>\(v_\ell=\dfrac{2r^2g\,(\rho-\rho_f)}{9\eta}\)</u> \(=\dfrac{2\times10^{-6}\times10\times6540}{9}\), <u>\(v_\ell\approx1{,}5\ \mathrm{cm\cdot s^{-1}}\)</u>.",
              r"\(\tau=\dfrac{2\rho r^2}{9\eta}\approx1{,}7\ \mathrm{ms}\) : la vitesse limite est atteinte presque tout de suite. C'est pour cela qu'on peut chronométrer la bille comme si elle allait toujours à la même vitesse.")),

    # 3. Avec un guide
    p(r"On mesure la viscosité d'une huile avec une bille, un tube et un chronomètre.")
    + guide_court(p(r"Une bille d'acier de rayon \(r=1{,}5\ \mathrm{mm}\) (\(\rho=7800\ \mathrm{kg\cdot m^{-3}}\)) est lâchée sans vitesse dans une huile (\(\rho_f=900\ \mathrm{kg\cdot m^{-3}}\)). Le frottement est \(f=6\pi\eta rv\). Loin de la surface, elle met "
              r"\(8{,}0\ \mathrm s\) pour passer entre deux traits distants de \(20\ \mathrm{cm}\). \(g=10\mss\).")
            + figure("fluide-forces", alt="La bille dans le tube d'huile."), [(r"Fais le bilan des forces. Laquelle change pendant la chute ?", p(r"Trois forces, toutes verticales."), p(r"\(\vec P\) vers le bas, \(\vec\Pi\) et \(\vec f\) vers le haut. <u>Seule \(\vec f\) change</u> : elle grandit avec la vitesse.")),
             (r"Montre que \(\dfrac{dv}{dt}+\dfrac v\tau=C\), et donne \(\tau\) et \(C\).", p(r"TCI, puis divise par \(m=\frac43\pi r^3\rho\)."),
              p(r"\(mg-\rho_fVg-6\pi\eta rv=m\dfrac{dv}{dt}\). En divisant par \(m\) : <u>\(C=g\left(1-\dfrac{\rho_f}\rho\right)\)</u> et <u>\(\tau=\dfrac{m}{6\pi\eta r}=\dfrac{2\rho r^2}{9\eta}\)</u>.")),
             (r"Calcule l'accélération juste au départ.", p(r"\(v=0\) dans l'équation."), p(r"<u>\(\dfrac{dv}{dt}=C=g\left(1-\dfrac{\rho_f}\rho\right)\)</u> \(=10\left(1-\dfrac{900}{7800}\right)\), <u>\(8{,}8\mss\)</u>.")),
             (r"Calcule la vitesse limite mesurée. Pourquoi les traits sont-ils loin de la surface ?", p(r"Entre les traits, la vitesse doit être constante."),
              p(r"<u>\(v_\ell=\dfrac{d}{\Delta t}\)</u> \(=\dfrac{0{,}20}{8{,}0}\), <u>\(v_\ell=2{,}5\times10^{-2}\ms\)</u>. Il faut que la vitesse limite soit déjà atteinte.")),
             (r"Déduis-en la viscosité de l'huile.", p(r"\(v_\ell=C\tau\), ou le principe de l'inertie."), p(r"\(\eta=\dfrac{2r^2g(\rho-\rho_f)}{9v_\ell}\)</p><p>\(=\dfrac{2\times2{,}25\times10^{-6}\times10\times6900}{9\times0{,}025}\), <u>\(\eta\approx1{,}4\ \mathrm{Pa\cdot s}\)</u>.")),
             (r"Calcule \(\tau\). Ton hypothèse de la question 4 était-elle bonne ?", p(r"Compare \(5\tau\) à la durée de la chute."),
              p(r"\(\tau=\dfrac{v_\ell}C=\dfrac{0{,}025}{8{,}85}\), <u>\(\tau\approx2{,}8\ \mathrm{ms}\)</u>. \(5\tau\approx14\ \mathrm{ms}\), très court devant \(8\ \mathrm s\) : <u>oui</u>."))], garde=3, sujet="la mesure de l'huile"),

    # 4. Seul
    exercice(1, "★", p(r"<strong>Lire la courbe.</strong> Une balle de \(20\ \mathrm g\) tombe dans un fluide. Sa vitesse est donnée par la courbe. \(g=10\mss\).")
             + figure("fluide-courbe", alt="Courbe de la vitesse : asymptote à 3 m/s, tangente à l'origine qui la coupe à 0,4 s.")
             + p(r"a) Lis la vitesse limite et le temps caractéristique.", r"b) Calcule le coefficient \(k\) du frottement \(f=kv\).", r"c) Calcule l'accélération au départ. Peut-on négliger la poussée d'Archimède ?"), p(r"\(\tau=\dfrac mk\). Au départ, sans poussée d'Archimède, l'accélération serait \(g\)."), p(r"a) <u>\(v_\ell=3\ms\) ; \(\tau=0{,}4\ \mathrm s\)</u>.", r"b) \(k=\dfrac m\tau=\dfrac{0{,}020}{0{,}4}\), <u>\(k=0{,}05\ \mathrm{kg\cdot s^{-1}}\)</u>.",
               r"c) Pente de la tangente : \(\dfrac3{0{,}4}=7{,}5\mss\), et non \(10\). <u>Non</u> : la poussée vaut \(\Pi=m(g-C)=0{,}05\ \mathrm N\), le quart du poids."))
    + exercice(2, "★★★ type bac", p(r"<strong>De l'air à la glycérine.</strong> Une bille de verre (\(r=2\ \mathrm{mm}\), \(\rho=2500\ \mathrm{kg\cdot m^{-3}}\)) est lâchée sans vitesse à \(5\ \mathrm{cm}\) au-dessus d'un tube rempli de glycérine (\(\rho_f=1260\ \mathrm{kg\cdot m^{-3}}\), "
                 r"\(\eta=1{,}5\ \mathrm{Pa\cdot s}\)). Dans l'air, on ne tient compte que du poids. Dans la glycérine, le frottement vaut \(f=6\pi\eta rv\). \(g=10\mss\).",
                 r"1. Quelle est la nature du mouvement dans l'air ? Calcule la vitesse \(v_0\) à l'entrée dans la glycérine.", r"2. Fais le bilan des forces dans la glycérine.",
                 r"3. Montre que la vitesse vérifie \(\dfrac{dv}{dt}+\dfrac v\tau=C\). Exprime \(\tau\) et \(C\), puis calcule-les.", r"4. Exprime la vitesse limite et calcule-la. Compare-la à \(v_0\) : la bille accélère-t-elle ou "
                 r"ralentit-elle en entrant ?", r"5. Vérifie que \(v(t)=v_\ell+(v_0-v_\ell)\,e^{-t/\tau}\) est solution de l'équation. Trace l'allure de \(v(t)\).", r"6. Au bout de combien de temps la vitesse est-elle presque constante ? Combien "
                 r"de temps met la bille pour parcourir ensuite \(20\ \mathrm{cm}\) ?"), p(r"Question 4 : calcule l'accélération à l'entrée avec l'équation différentielle, son signe te répond. Question 5 : dérive, puis remplace."), p(r"1. Une seule force, le poids : <u>rectiligne uniformément accéléré</u> (\(a=g\), départ sans vitesse). <u>\(v_0=\sqrt{2gh}\)</u> \(=\sqrt{1}\), <u>\(v_0=1\ms\)</u>.",
                 r"2. \(\vec P\) vers le bas ; \(\vec\Pi\) et \(\vec f\) vers le haut.",
                 r"3. TCI sur la verticale vers le bas : \(mg-\rho_fVg-6\pi\eta rv=m\dfrac{dv}{dt}\). On divise par \(m=\frac43\pi r^3\rho\) : <u>\(\tau=\dfrac{2\rho r^2}{9\eta}\)</u> et <u>\(C=g\left(1-\dfrac{\rho_f}\rho\right)\)</u>. "
                 r"\(\tau=\dfrac{2\times2500\times4\times10^{-6}}{13{,}5}\), <u>\(\tau\approx1{,}5\ \mathrm{ms}\)</u>. \(C=10\,(1-0{,}504)\), <u>\(C\approx5{,}0\mss\)</u>.",
                 r"4. \(\dfrac{dv}{dt}=0\) : <u>\(v_\ell=C\tau=\dfrac{2r^2g\,(\rho-\rho_f)}{9\eta}\)</u>, <u>\(v_\ell\approx7{,}3\times10^{-3}\ms\)</u>. \(v_0\) est plus de cent fois plus grande : le frottement l'emporte, \(\dfrac{dv}{dt}=C-\dfrac{v_0}\tau\lt0\). <u>La bille ralentit "
                 r"brutalement.</u>", r"5. \(\dfrac{dv}{dt}=-\dfrac{v_0-v_\ell}\tau e^{-t/\tau}\). La somme \(\dfrac{dv}{dt}+\dfrac v\tau\) vaut \(\dfrac{v_\ell}\tau=C\), et \(v(0)=v_0\). La courbe part de \(1\ms\) et <strong>descend</strong> vers l'asymptote "
                 r"\(v_\ell\).", r"6. Après \(5\tau\), <u>environ \(7\ \mathrm{ms}\)</u>. Ensuite, mouvement rectiligne uniforme : \(t=\dfrac{d}{v_\ell}=\dfrac{0{,}20}{7{,}35\times10^{-3}}\), <u>environ \(27\ \mathrm s\)</u>."), p(r"La vitesse limite est une limite, pas un maximum : ici, la bille y arrive en ralentissant."))
    + en_plus('le parachutiste (★★)', p(r"<strong>Le parachutiste.</strong> Un parachutiste de \(80\ \mathrm{kg}\) (équipement compris) tombe dans l'air. À grande vitesse, le frottement est proportionnel au <strong>carré</strong> de la vitesse : \(f=kv^2\). Parachute fermé, "
                 r"\(k_1=0{,}25\ \mathrm{kg\cdot m^{-1}}\) ; ouvert, \(k_2=32\ \mathrm{kg\cdot m^{-1}}\). On néglige la poussée d'Archimède. \(g=10\mss\).", r"a) Calcule les deux vitesses limites, en \(\ms\) et en \(\mathrm{km/h}\).",
                 r"b) Explique, avec les forces, pourquoi il ralentit à l'ouverture alors que son poids n'a pas changé.", r"c) Établis l'équation différentielle de la chute."), p(r"À la vitesse limite, \(mg=kv^2\). Attention : ici \(v_\ell\neq C\tau\), car le frottement est en \(v^2\)."), p(r"a) \(v_\ell=\sqrt{\dfrac{mg}k}\). Fermé : \(\sqrt{3200}\), <u>\(57\ms\), soit \(204\ \mathrm{km/h}\)</u>. Ouvert : \(\sqrt{25}\), <u>\(5\ms\), soit \(18\ \mathrm{km/h}\)</u>.",
                 r"b) À l'ouverture, \(f\) devient d'un coup beaucoup plus grand que \(P\). La somme des forces est vers le haut, opposée à la vitesse : il est freiné, jusqu'à ce que \(f\) redevienne égal à \(P\).",
                 r"c) \(mg-kv^2=m\dfrac{dv}{dt}\), donc <u>\(\dfrac{dv}{dt}+\dfrac kmv^2=g\)</u>."))
    + en_plus('la bulle qui monte (★★)', p(r"<strong>La bulle qui monte.</strong> Une bulle d'air de rayon \(r=1\ \mathrm{mm}\) monte dans une huile de viscosité \(\eta=1{,}0\ \mathrm{Pa\cdot s}\) et de masse volumique \(\rho_f=900\ \mathrm{kg\cdot m^{-3}}\). Le frottement est \(6\pi\eta rv\). "
                 r"Masse volumique de l'air : \(1{,}3\ \mathrm{kg\cdot m^{-3}}\). \(g=10\mss\).", r"a) Compare le poids de la bulle et la poussée d'Archimède. Que peut-on négliger ?", r"b) Fais le schéma des forces pendant la montée.",
                 r"c) Établis la vitesse limite, et calcule-la."), p(r"Elle monte : dans quel sens est le frottement ?"), p(r"a) \(\dfrac P\Pi=\dfrac{1{,}3}{900}\approx0{,}0014\) : <u>le poids est négligeable</u>.", r"b) \(\vec\Pi\) vers le haut ; \(\vec f\) vers le <strong>bas</strong>, opposé à la vitesse.",
                 r"c) \(\frac43\pi r^3\rho_fg=6\pi\eta rv_\ell\), donc <u>\(v_\ell=\dfrac{2r^2\rho_fg}{9\eta}\)</u> \(=\dfrac{2\times10^{-6}\times900\times10}{9}\), <u>\(v_\ell=2\ \mathrm{mm\cdot s^{-1}}\)</u>.")),

    qcm("sortie", [
        (r"Quand la vitesse limite est atteinte :", [r"il n'y a plus de force", r"les forces se compensent", r"le frottement est plus grand que le poids"], 1, r"\(\vec P+\vec\Pi+\vec f=\vec 0\)."),
        (r"Juste au moment où on lâche une bille sans vitesse dans l'huile, le frottement est :", [r"maximal", r"égal au poids", r"nul"], 2, r"\(f=kv\) et \(v=0\)."),
        (r"Sur la courbe \(v(t)\), \(\tau\) se lit :", [r"à l'intersection de la tangente à l'origine et de l'asymptote", r"là où la courbe devient plate", r"à la moitié de \(v_\ell\)"], 0, r"La courbe n'est plate qu'après \(5\tau\)."),
        (r"Deux billes du même acier dans la même huile, l'une de rayon double. Sa vitesse limite est :", [r"deux fois plus grande", r"la même", r"quatre fois plus grande"], 2, r"\(v_\ell\) est proportionnelle à \(r^2\)."),
        (r"La poussée d'Archimède se calcule avec la masse volumique :", [r"de l'objet", r"du fluide"], 1, r"C'est le poids du fluide déplacé."),
    ]),
    a_retenir([
        r"Trois forces : \(\vec P\), \(\vec\Pi\) (avec \(\rho\) du fluide), \(\vec f=-k\vec v\).", r"TCI : \(\dfrac{dv}{dt}+\dfrac v\tau=C\), avec \(\tau=\dfrac mk\).", r"Vitesse limite : \(\dfrac{dv}{dt}=0\), donc \(v_\ell=C\tau\).",
        r"Sur la courbe : l'asymptote donne \(v_\ell\), la tangente à l'origine donne \(\tau\).", r"L'accélération n'est pas constante : pas d'équations du MRUV avant la vitesse limite.",
    ]),
)
