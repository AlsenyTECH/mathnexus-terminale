"""Écrire une formule semi-développée dans le texte : f("CH3-CH(OH)-CH3").

Du HTML simple (pas de MathJax) : les groupes sont en couleur sur la plateforme comme sur le site, et la formule se coupe
entre deux liaisons sur un petit écran. Une couleur par groupe, la même que dans figures/_preambule.tex.
"""
import dataclasses
import re

COULEURS = {"OH": "#c0392b", "COOH": "#6c3483", "COO": "#6c3483", "CO": "#c2620a", "CHO": "#c2620a", "NH2": "#12408f", "NH": "#12408f", "N": "#12408f"}
VERT = "#1e8449"


def _indices(s):
    return re.sub(r"(?<=[A-Za-z)])(\d+)", r"<sub>\1</sub>", s)


def _teinte(s, c):
    return '<strong style="color:%s">%s</strong>' % (c, _indices(s))


def f(formule, groupes=("COOH", "CHO", "CO", "OH", "NH2")):
    """La formule, avec les groupes demandés en couleur. « = » est une double liaison (ses deux carbones sont en vert)."""
    morceaux = []
    for m in re.split(r"(-)", formule):
        if m == "-":
            morceaux.append("–<wbr>")
        elif "=" in m:
            morceaux.append(_teinte(m, VERT))
        else:
            for g in groupes:
                if m == g:
                    m = _teinte(g, COULEURS[g]); break
                if "(%s)" % g in m:
                    a, b = m.split("(%s)" % g, 1)
                    m = _indices(a) + "(" + _teinte(g, COULEURS[g]) + ")" + _indices(b); break
            else:
                m = _indices(m)
            morceaux.append(m)
    return "".join(morceaux)


OH = _teinte("OH", COULEURS["OH"])


def M(x):
    """[[CH3-OH]] dans un texte devient la formule en couleur (voir _molecules.py)."""
    if isinstance(x, str):
        return re.sub(r"\[\[(.+?)\]\]", lambda m: f(m.group(1)), x)
    if dataclasses.is_dataclass(x):
        return dataclasses.replace(x, **{c.name: M(getattr(x, c.name)) for c in dataclasses.fields(x)})
    return type(x)(M(y) for y in x) if isinstance(x, (tuple, list)) else x
