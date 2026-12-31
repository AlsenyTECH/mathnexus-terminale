"""Les briques propres à ce parcours, communes à toutes les étapes : la fiche d'un cas, le volet, l'exercice guidé.

Elles ne produisent que du HTML simple, accepté par le contrôle de la plateforme.
Le nom commence par « _ » : le moteur ne le lit pas comme du cours (c'est une aide partagée).
"""


def copie(corps, label="Sur la copie"):
    """La rédaction attendue, comme sur une copie."""
    return '<div class="copie" style="margin:10px 0"><p class="lab">%s</p>%s</div>' % (label, corps)


def volet(titre, corps):
    """Une démonstration (ou un complément) à déplier."""
    return "<details><summary>%s</summary>%s</details>" % (titre, corps)


def fiche(numero, titre, schema, cherche, outil, resultat, piege, exemple, demonstration=""):
    """Une fiche par cas : schéma, ce que je cherche, outil, résultat, piège, exemple corrigé, démonstration."""
    return ("<h4>Fiche %s. %s</h4>%s"
            "<p><strong>Ce que je cherche.</strong> %s</p>"
            "<p><strong>L'outil.</strong> %s</p>"
            '<div class="retenir"><p class="lab">Le résultat</p>%s</div>'
            "<p><strong>Le piège.</strong> %s</p>%s%s"
            % (numero, titre, schema, cherche, outil, resultat, piege, copie(exemple, "Exemple corrigé"),
               demonstration))


def memo(titre, quand, formule, piege, demonstration=""):
    """L'aide-mémoire d'un outil (étape « outils ») : quand le prendre, la formule, le piège. À consulter."""
    return ("<h4>%s</h4><p><strong>Quand ?</strong> %s</p>"
            '<div class="retenir"><p class="lab">La formule</p>%s</div>'
            "<p><strong>Le piège.</strong> %s</p>%s" % (titre, quand, formule, piege, demonstration))


def guide(enonce, questions):
    """L'exercice guidé : chaque question a son indice, puis sa réponse, dans deux volets séparés."""
    corps = "".join(
        '<p><strong>%d.</strong> %s</p>'
        '<details class="indice"><summary>Un indice</summary><div class="prof">%s</div></details>'
        "<details><summary>Voir la réponse</summary>%s</details>" % (i, q, indice, copie(reponse, "Réponse"))
        for i, (q, indice, reponse) in enumerate(questions, 1))
    return ('<article class="exo"><p class="exo-n">Exercice guidé</p><div class="exo-q">%s</div>%s</article>'
            % (enonce, corps))


def serre(*lignes):
    """Des lignes qui vont ensemble, presque sans espace entre elles (la plateforme espace beaucoup les paragraphes isolés)."""
    return '<div style="display:grid;gap:5px;margin:10px 0">%s</div>' % "".join('<p style="margin:0">%s</p>' % l for l in lignes if l)


def points(*paires):
    """Une liste courte : un mot-clé en gras, puis une idée. points(("Ce qui casse", "…"), …)"""
    return serre(*("<strong>%s.</strong> %s" % c for c in paires if c[1]))


def p(*lignes):
    """Une ligne = un paragraphe."""
    return "".join("<p>%s</p>" % l for l in lignes)


def objectif(ou, pourquoi, comment):
    """L'ouverture de chaque étape : où l'on va, pourquoi, comment (règle d'Alseny, 25/12/2026)."""
    return ("<h4>L'objectif : où va-t-on, pourquoi, comment ?</h4>"
            + p("<strong>Où va-t-on ?</strong> " + ou, "<strong>Pourquoi ?</strong> " + pourquoi,
                "<strong>Comment ?</strong> " + comment))


def tableau(entetes, lignes):
    """Un petit tableau, qui défile sur téléphone."""
    return ('<div class="table-wrap"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'
            % ("".join("<th>%s</th>" % e for e in entetes),
               "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in l) for l in lignes)))


# ── Le format court (validé par Alseny le 30/12/2026) : une situation modèle expliquée à fond, puis « qu'est-ce qui change ? » ──

def variante(titre, schema, change, donne, piege, exemple, resume="Voir un exemple corrigé"):
    """Un cas voisin de la situation modèle, en trois lignes ; l'exemple corrigé est dans un volet."""
    return "<h4>%s</h4>%s%s%s" % (titre, schema, points(("Ce qui change", change), ("Ce que cela donne", donne), ("Le piège", piege)),
                                  volet(resume, copie(exemple, "Exemple corrigé")))


def en_plus(titre, enonce, indice, correction):
    """Un exercice facultatif, dans un volet « Pour aller plus loin »."""
    return ('<details><summary>Pour aller plus loin (facultatif) : %s</summary><div class="exo-q">%s</div>'
            '<details class="indice"><summary>Un indice</summary><div class="prof">%s</div></details>'
            "<details><summary>Voir la correction</summary>%s</details></details>" % (titre, enonce, indice, copie(correction, "Correction")))


# ── Le format court appliqué aux fiches déjà écrites (30/12/2026) : mêmes arguments, exemple replié, questions en trop facultatives ──

def cas(titre, schema, cherche, outil, resultat, piege, exemple, demonstration=""):
    """Un cas voisin : ce que je cherche, l'outil, le résultat, le piège ; l'exemple corrigé est dans un volet."""
    return ("<h4>%s</h4>%s%s%s%s%s%s"
            % (titre, schema, points(("Ce que je cherche", cherche), ("L'outil", outil)), resultat, points(("Le piège", piege)),
               volet("Voir un exemple corrigé", copie(exemple, "Exemple corrigé")), demonstration))


def guide_court(enonce, questions, garde=3, sujet="cet exercice"):
    """L'exercice guidé réduit à l'essentiel ; les questions suivantes sont proposées en facultatif."""
    reste = questions[garde:]
    corps = guide(enonce, questions[:garde])
    if reste:
        corps += volet("Pour aller plus loin (facultatif) : la suite de %s" % sujet, "".join(
            p("<strong>%d. %s</strong>" % (i, q)) + '<details class="indice"><summary>Un indice</summary><div class="prof">%s</div></details>' % ind
            + volet("Voir la réponse", copie(r, "Réponse")) for i, (q, ind, r) in enumerate(reste, garde + 1)))
    return corps


def modele(titre, schema, cherche, outil, resultat, piege, exemple, demonstration=""):
    """La situation modèle de l'étape : même contenu que `cas`, mais la rédaction est visible."""
    return ("<h4>L'essentiel à l'écrit : %s</h4>%s%s%s%s%s%s"
            % (titre, schema, points(("Ce que je cherche", cherche), ("L'outil", outil)), copie(exemple, "Sur la copie"), resultat,
               points(("Le piège", piege)), demonstration))
