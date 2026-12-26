# -*- coding: utf-8 -*-
"""Contrôle d'un tuto avant le rendu : minutage estimé, textes qui sortent du tableau ou se chevauchent, planche d'images.
    python3 controle.py tutos/dyn-chocs.py /tmp/planche.png"""
import os
import sys
from PIL import Image
from playwright.sync_api import sync_playwright
from tuto import charger, parle, ICI, IPS
import io

JS = """() => { const R = [...document.querySelectorAll('#scene .o')].filter(e => e.style.opacity !== '0').map(e => { const r = e.getBoundingClientRect(); return {t: e.classList.contains('fig') ? 'FIGURE' : e.classList.contains('tab') ? 'TABLE' : (e.textContent || '').slice(0, 34), x: r.left, y: r.top, X: r.right, Y: r.bottom, k: e.classList.contains('ec') && !e.classList.contains('cadre') ? 7 : 0}; });
 const m = [...document.querySelectorAll('.katex-error')].map(e => 'FORMULE ' + e.textContent.slice(0, 50)); for (const r of R) if (r.X > 1262 || r.Y - r.k > 654 || r.x < 0) m.push('SORT ' + r.t + ' X=' + Math.round(r.X) + ' Y=' + Math.round(r.Y));
 for (let i = 0; i < R.length; i++) for (let j = i + 1; j < R.length; j++){ const a = R[i], b = R[j]; const w = Math.min(a.X, b.X) - Math.max(a.x, b.x), h = Math.min(a.Y - a.k, b.Y - b.k) - Math.max(a.y + a.k, b.y + b.k); if (w > 4 && h > 3) m.push('CHEVAUCHE ' + a.t + ' / ' + b.t + ' h=' + Math.round(h)); }
 return m; }"""

T = charger(sys.argv[1])
acts, beats, t, fins = [], [], 0.6, []
for r in T.repliques:
    d = r.get("duree") or max(1.2, len(parle(r["texte"])) / 13.2)
    beats.append({"debut": t, "fin": t + d, "section": r["section"], "note": r.get("note", "")})
    for g in r["gestes"]:
        g = dict(g); g["debut"] = t + g.pop("a") * d; g["duree"] = g.pop("d"); acts.append(g)
    if r["type"] == "pause":
        acts.append({"type": "pause", "debut": t, "duree": d, "texte": r["texte"], "titre": r["titre"], "id": None})
    t += d + r.get("apres", 0)
    if r["type"] == "voix":
        fins.append(t - 0.03 + 0.0)
acts.sort(key=lambda g: g["debut"])
eff = [g["debut"] for g in acts if g["type"] == "efface"]
ims, vus = [], set()
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get("CHROME"))
    pg = b.new_page(viewport={"width": 1280, "height": 720})
    pg.on("pageerror", lambda e: print("ERREUR PAGE", e))
    pg.goto("file://" + os.path.join(ICI, "tableau.html")); pg.evaluate("document.fonts.ready")
    pg.evaluate("s=>charger(s)", {"titre": T.titre, "beats": beats, "actions": acts, "total": t + 1, "ips": IPS})
    for f in fins:
        pg.evaluate("t=>rendre(t)", f)
        for m in pg.evaluate(JS):
            if m not in vus:
                vus.add(m); print("  %5.1f s  %s" % (f, m))
    cles = [e - 0.05 for e in eff if e > 1] + [t]
    for f in cles:
        pg.evaluate("t=>rendre(t)", f); ims.append(Image.open(io.BytesIO(pg.screenshot())).convert("RGB").resize((800, 450)))
    b.close()
col = 3
pl = Image.new("RGB", (800 * col, 450 * -(-len(ims) // col)), "white")
for i, im in enumerate(ims):
    pl.paste(im, (800 * (i % col), 450 * (i // col)))
pl.save(sys.argv[2])
print("%s : %d min %02d estimées, %d pages, %d défaut(s)" % (T.nom, t // 60, t % 60, len(ims), len(vus)))
