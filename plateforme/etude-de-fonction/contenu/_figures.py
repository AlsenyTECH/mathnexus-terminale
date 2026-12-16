"""Montrer une figure TikZ dans une étape : figure("domaine-courbe", alt=…, legende=…).

La source est figures/<nom>.tex et l'image figures/<nom>.svg (outils/figures.py la compile). L'image est mise
dans l'étape elle-même (URL data:image/svg+xml) : rien à téléverser ni à servir, elle s'affiche sur la plateforme,
sur le site et hors ligne. Le contrôle de la plateforme accepte les URL data: d'images, et rien d'autre.

Le nom commence par « _ » : le moteur ne le lit pas comme du cours (c'est une aide partagée).
"""
import base64
import html
import os
import re

DOSSIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, "figures")
PT_EN_PX = 1.5   # 1 pt TeX = 1,33 px ; un peu plus, pour que le texte des figures se lise comme celui du cours


def figure(nom, alt, legende=None):
    """La figure, sur fond blanc (lisible aussi en thème sombre), jamais plus large que l'écran."""
    chemin = os.path.join(DOSSIER, nom + ".svg")
    if not os.path.exists(chemin):
        raise FileNotFoundError("figures/%s.svg manquante : lance python outils/figures.py <dossier du parcours>" % nom)
    with open(chemin, "rb") as f:
        svg = f.read()
    largeur = re.search(rb'width="([\d.]+)', svg)
    largeur = round(float(largeur.group(1)) * PT_EN_PX) if largeur else 640
    image = ('<img src="data:image/svg+xml;base64,%s" alt="%s" width="%d" '
             'style="max-width:100%%;height:auto;background:#fff;border-radius:6px;padding:4px">'
             % (base64.b64encode(svg).decode("ascii"), html.escape(alt, quote=True), largeur))
    bas = "<figcaption>%s</figcaption>" % legende if legende else ""
    return '<figure class="fig-tikz" style="text-align:center;margin:1.2em 0">%s%s</figure>' % (image, bas)
