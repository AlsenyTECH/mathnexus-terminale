# -*- coding: utf-8 -*-
"""Tutos vidéo « au tableau » de Terminale : la fabrique du parcours prépa ECG1, avec des objets de physique en plus.

Un tuto s'écrit en Python (outils/video/tutos/<nom>.py) comme une suite de répliques : une phrase dite
par la voix, et les gestes faits au tableau pendant qu'elle est prononcée.

    python3 outils/video/tuto.py outils/video/tutos/<nom>.py --brouillon /tmp/images   # contrôle de mise en page
    python3 outils/video/tuto.py outils/video/tutos/<nom>.py --edge                   # la vidéo, voix Henri (gratuite)
    KOKORO_DIR=/chemin/modeles python3 outils/video/tuto.py outils/video/tutos/<nom>.py  # la vidéo, voix Kokoro

Voix de synthèse Kokoro (ff_siwis) → minutage des gestes → capture image par image de tableau.html
(Playwright, 1920 × 1080) → assemblage ffmpeg → sous-titres WebVTT. Sorties : videos/<nom>.mp4 et .vtt.
"""
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
IPS = 20


def _g(type_, a=0.0, d=0.6, **k):
    k.update(type=type_, a=a, d=d)
    return k


def ecrire(id, x, y, texte, couleur="bleu", taille=34, a=0.0, d=None, gras=False, souligne=False, cadre=None):
    """Texte manuscrit ; les formules s'écrivent entre $…$ (KaTeX)."""
    n = len(re.sub(r"\$[^$]*\$", "xxxxxx", texte))
    couleur = cadre or couleur
    return _g("ecrire", a, d if d is not None else max(0.6, 0.04 * n), id=id, x=x, y=y, texte=texte,
              couleur=couleur, taille=taille, gras=gras, souligne=souligne, cadre=cadre)


def formule(id, x, y, tex, couleur="", taille=30, a=0.0, d=1.0, cadre=None):
    return _g("formule", a, d, id=id, x=x, y=y, tex=tex, couleur=couleur, taille=taille, cadre=cadre)


def colore(id, couleur, fond=None, a=0.0):
    return _g("colore", a, 0, id=id, couleur=couleur, fond=fond)


def bouge(id, x, y, a=0.0, d=0.8):
    return _g("bouge", a, d, id=id, x=x, y=y)


def table(id, x, y, lignes, entetes=None, taille=None, entete_ligne=False, a=0.0, d=0.5):
    return _g("table", a, d, id=id, x=x, y=y, entetes=entetes, lignes=lignes, taille=taille, entete_ligne=entete_ligne)


def cellule(id, r, c, texte=None, couleur=None, fond=None, a=0.0, d=0.5):
    return _g("cellule", a, d, id=id, r=r, c=c, texte=texte, couleur=couleur, fond=fond)


def fleche(id, x1, y1, x2, y2, couleur="rouge", courbe=0, a=0.0, d=0.7, epaisseur=3.5):
    return _g("fleche", a, d, id=id, x1=x1, y1=y1, x2=x2, y2=y2, couleur=couleur, courbe=courbe, epaisseur=epaisseur)


def trait(id, x1, y1, x2, y2, couleur="rouge", a=0.0, d=0.5, epaisseur=3.5):
    return _g("trait", a, d, id=id, x1=x1, y1=y1, x2=x2, y2=y2, couleur=couleur, courbe=0, epaisseur=epaisseur)


def entoure(id, x, y, w, h, couleur="rouge", a=0.0, d=0.7):
    return _g("entoure", a, d, id=id, x=x, y=y, w=w, h=h, couleur=couleur)


def rect(id, x, y, w, h, couleur="rouge", a=0.0, d=0.7):
    return _g("rect", a, d, id=id, x=x, y=y, w=w, h=h, couleur=couleur)


def venn(id, x, y, w, h, cercles, a=0.0, d=0.6):
    """cercles : liste de dict(cx, cy, r, nom, lx, ly, couleur)."""
    return _g("venn", a, d, id=id, x=x, y=y, w=w, h=h, cercles=cercles)


def zone(id, venn_id, dedans=(), dehors=(), couleur="jaune", a=0.0, d=0.6):
    """Région du diagramme : dans tous les cercles « dedans » (indices) et hors des cercles « dehors »."""
    return _g("zone", a, d, id=id, venn=venn_id, dedans=list(dedans), dehors=list(dehors), couleur=couleur)


def cartes(id, x, y, liste, taille=70, ecart=12, a=0.0, d=0.9):
    return _g("cartes", a, d, id=id, x=x, y=y, liste=list(liste), taille=taille, ecart=ecart)


def carte(id, i, etat=None, a=0.0):
    return _g("carte", a, 0, id=id, i=i, etat=etat)


# ── Physique ────────────────────────────────────────────────────────────────
def piste(id="piste", a=0.0, d=0.8):
    """La piste du chariot, à l'échelle (100 px = 1 m), avec chronomètre et vitesse. Lois du mouvement dans tableau.html."""
    return _g("piste", a, d, id=id)


def roule(de, vers, d, a=0.0, id="piste"):
    """Fait rouler le chariot de l'instant « de » à l'instant « vers » (secondes réelles), montré en d secondes."""
    return _g("roule", a, d, id=id, de=de, vers=vers)


def poly(id, points, bord=None, fond=None, a=0.0, d=0.4):
    return _g("poly", a, d, id=id, points=points, bord=bord, fond=fond)


def chariot(id, x, y, w=110, h=80, texte="", couleur="bleu", angle=0, pale=False, a=0.0, d=0.4):
    """Un chariot en gros plan ; (x, y) est le point de contact avec le sol, au milieu."""
    return _g("chariot", a, d, id=id, x=x, y=y, w=w, h=h, texte=texte, couleur=couleur, angle=angle, pale=pale)


def jauges(id, x, y, w=70, h=200, ecart=45, a=0.0, d=0.5):
    """Ep, Ec, Em du chariot pendant la descente : reliées à la piste."""
    return _g("jauge", a, d, id=id, x=x, y=y, w=w, h=h, ecart=ecart)


def efface(ids="tout", garder=(), a=0.0, d=0.5):
    return _g("efface", a, d, id=None, ids=ids if ids == "tout" else list(ids), garder=list(garder))


class Tuto:
    def __init__(self, nom, titre, lent=False):
        """lent=True : rythme « très simple » (voix plus lente, vrais temps de pause entre les répliques)."""
        self.nom, self.titre = nom, titre
        self.lent = lent
        self.repliques = []
        self._section = ""
        self._note = ""

    def section(self, titre, note=None):
        self._section = titre
        if note is not None:
            self._note = note

    def note(self, texte):
        """Le bandeau vert du bas : l'idée à retenir du moment."""
        self._note = texte

    def dit(self, texte, *gestes, apres=None):
        if apres is None:
            apres = 0.9 if self.lent else 0.35
        morceaux = [texte]
        if self.lent and len(texte) > 170:
            # rythme simple : une phrase (ou deux courtes) à la fois, avec un vrai temps de pause entre elles ;
            # chaque geste suit le morceau où il tombe (« a » reste une fraction du texte entier).
            phrases = re.split(r"(?<=[.!?])\s+", texte)
            morceaux, cur = [], ""
            for ph in phrases:
                if cur and len(cur) + len(ph) > 150:
                    morceaux.append(cur)
                    cur = ph
                else:
                    cur = (cur + " " + ph).strip()
            if cur:
                morceaux.append(cur)
        total, debut = sum(map(len, morceaux)), 0
        for k, m in enumerate(morceaux):
            i0, i1, siens = debut / total, (debut + len(m)) / total, []
            for g in gestes:
                if i0 <= g["a"] < i1 or (k == len(morceaux) - 1 and g["a"] >= i1):
                    siens.append(dict(g, a=(g["a"] - i0) / (i1 - i0)))
            debut += len(m)
            self.repliques.append({"type": "voix", "texte": m, "gestes": siens,
                                   "section": self._section, "note": self._note, "apres": apres})

    def fait(self, *gestes, duree=1.0):
        self.repliques.append({"type": "silence", "texte": "", "gestes": list(gestes),
                               "section": self._section, "note": self._note, "duree": duree, "apres": 0})

    def pause(self, texte, secondes=6, titre="À toi !"):
        self.repliques.append({"type": "pause", "texte": texte, "titre": titre, "gestes": [],
                               "section": self._section, "note": self._note, "duree": secondes, "apres": 0.2})


def parle(texte):
    """Corrections de prononciation pour la voix de synthèse (le texte écrit reste dans les sous-titres)."""
    r = texte
    for a, b in [("P de", "P de"), ("×", " fois "), ("−", " moins "), ("≤", " inférieur ou égal à "), ("≥", " supérieur ou égal à "),
                 ("Ω", "oméga"), ("cœur", "cœur")]:
        r = r.replace(a, b)
    return re.sub(r"\s+", " ", r).strip()
def horodatage(t):
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return "%02d:%02d:%06.3f" % (h, m, s)


def decouper(texte, maxi=90):
    """Sous-titres lisibles : on coupe d'abord aux fins de phrase, puis aux virgules, puis entre les mots ;
    un bout trop court est recollé au précédent."""
    phrases = re.findall(r"[^.!?;:]+[.!?;:»]*\s*", texte) or [texte]
    res = []
    for ph in (p.strip() for p in phrases):
        if not ph:
            continue
        while len(ph) > maxi:
            k = ph.rfind(", ", 0, maxi)
            if k < maxi // 3:
                k = ph.rfind(" ", 0, maxi)
            res.append(ph[:k + 1].strip())
            ph = ph[k + 1:].strip()
        res.append(ph)
    fus = []
    for r in res:
        if fus and (len(r) < 22 or len(fus[-1]) < 22) and len(fus[-1]) + len(r) + 1 <= maxi + 20:
            fus[-1] += " " + r
        else:
            fus.append(r)
    return fus


def ecrire_vtt(chemin, cues):
    lignes, n = ["WEBVTT", ""], 1
    for debut, duree, texte in cues:
        parts = decouper(texte)
        tot = sum(len(p) for p in parts)
        x = debut
        for p in parts:
            dd = duree * len(p) / tot
            lignes += [str(n), "%s --> %s" % (horodatage(x), horodatage(x + dd)), p, ""]
            x += dd
            n += 1
    open(chemin, "w", encoding="utf-8").write("\n".join(lignes))


def lire_audio(chemin, hz=24000):
    """Un fichier audio quelconque (mp3…) en tableau mono float32 à hz."""
    import numpy as np
    brut = subprocess.run(["ffmpeg", "-v", "error", "-i", chemin, "-f", "f32le", "-ac", "1", "-ar", str(hz), "-"],
                          check=True, capture_output=True).stdout
    return np.frombuffer(brut, dtype=np.float32).copy()


def decouper_narration(son, textes, synth, hz=24000):
    """Découpe une narration enregistrée d'un seul tenant (ElevenLabs, micro…) en une piste par réplique.
    Les silences entre paragraphes sont trop courts pour être fiables : on fabrique une lecture de référence
    avec la voix de synthèse, dont on connaît les frontières, puis on aligne les deux enregistrements
    (DTW sur les MFCC) et on reporte les frontières. Chaque coupure est ensuite recalée au milieu du
    silence le plus proche."""
    import numpy as np
    import librosa
    morceaux, bornes_ref, t = [], [], 0.0
    for x in textes:
        a = np.asarray(synth(x), dtype=np.float32)
        morceaux += [a, np.zeros(int(0.3 * hz), np.float32)]
        t += len(a) / hz + 0.3
        bornes_ref.append(t - 0.15)
    ref = np.concatenate(morceaux)
    sr, H = 16000, 640

    def mfcc(y):
        y = librosa.resample(y, orig_sr=hz, target_sr=sr)
        m = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=20, hop_length=H, n_fft=1024)[1:]
        return (m - m.mean(1, keepdims=True)) / (m.std(1, keepdims=True) + 1e-6)

    _, chemin = librosa.sequence.dtw(X=mfcc(ref), Y=mfcc(son), metric="cosine")
    chemin = chemin[::-1] * H / sr
    coupures = [float(np.interp(b, chemin[:, 0], chemin[:, 1])) for b in bornes_ref[:-1]]
    # Recalage : milieu du silence (20 ms sous le seuil) le plus proche, à 0,5 s près.
    pas = int(0.02 * hz)
    n = len(son) // pas
    rms = np.sqrt(np.mean(son[: n * pas].reshape(n, pas) ** 2, axis=1))
    seuil = 0.002
    silences, i = [], 0
    while i < n:
        if rms[i] < seuil:
            j = i
            while j < n and rms[j] < seuil:
                j += 1
            silences.append(((i + j) / 2 * 0.02, (j - i) * 0.02))
            i = j
        else:
            i += 1
    recalees = []
    for c in coupures:
        proches = [m for m, l in silences if abs(m - c) < 0.5 and l >= 0.06]
        recalees.append(min(proches, key=lambda m: abs(m - c)) if proches else c)
    bornes = [0] + [int(c * hz) for c in recalees] + [len(son)]
    pistes = []
    for a, b in zip(bornes, bornes[1:]):
        x = son[a:b]
        fort = np.nonzero(np.abs(x) > 0.01)[0]
        if len(fort):
            x = x[max(0, fort[0] - int(0.04 * hz)): fort[-1] + int(0.08 * hz)]
        pistes.append(x)
    print("  coupures :", " ".join("%.1f" % c for c in recalees))
    return pistes


def voix_edge(nom="fr-FR-HenriNeural", hz=24000, rate="-4%"):
    """Voix neuronale Microsoft (edge-tts, gratuite, sans clé). Chaque réplique est mise en cache
    (outils/video/.cache-voix), si bien qu'une vidéo refaite garde exactement la même voix."""
    import asyncio
    import hashlib
    import numpy as np
    import edge_tts
    if os.path.exists("/root/.ccr/ca-bundle.crt"):
        os.environ.setdefault("SSL_CERT_FILE", "/root/.ccr/ca-bundle.crt")
    cache = os.path.join(ICI, ".cache-voix")
    os.makedirs(cache, exist_ok=True)
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")

    def dire(texte):
        cle = hashlib.sha1((nom + "|" + texte + ("" if rate == "-4%" else "|" + rate)).encode()).hexdigest()[:16]
        mp3 = os.path.join(cache, cle + ".mp3")
        if not os.path.exists(mp3) or os.path.getsize(mp3) == 0:
            for essai in range(4):
                try:
                    asyncio.run(edge_tts.Communicate(texte, nom, rate=rate, proxy=proxy).save(mp3 + ".tmp"))
                    os.replace(mp3 + ".tmp", mp3)
                    break
                except Exception as e:
                    print("  edge-tts, nouvel essai :", e, flush=True)
            else:
                raise RuntimeError("edge-tts indisponible")
        son = lire_audio(mp3, hz)
        # on retire les silences de début et de fin : les pauses sont gérées par le minutage.
        fort = np.where(np.abs(son) > 0.01)[0]
        if len(fort):
            son = son[max(0, fort[0] - int(0.03 * hz)): fort[-1] + int(0.08 * hz)]
        return son
    return dire


def produire(tuto, kokoro_dir, narration=None, edge=None):
    import numpy as np
    import soundfile as sf
    hz = 24000
    if edge and not narration:
        dire = voix_edge(edge, hz, rate="-12%" if getattr(tuto, "lent", False) else "-4%")
        kokoro = None
    else:
        from kokoro_onnx import Kokoro
        k = Kokoro(os.path.join(kokoro_dir, "kokoro-v1.0.onnx"), os.path.join(kokoro_dir, "voices-v1.0.bin"))
        kokoro = lambda texte: k.create(texte, voice="ff_siwis", speed=1.0, lang="fr-fr")[0]
    if edge and not narration:
        synth = lambda texte: dire(parle(texte))
    elif narration:
        voix = [r for r in tuto.repliques if r["type"] == "voix"]
        pistes = iter(decouper_narration(lire_audio(narration, hz), [parle(r["texte"]) for r in voix], kokoro, hz))
        synth = lambda texte: next(pistes)
    else:
        synth = lambda texte: kokoro(parle(texte))
    morceaux, actions, beats, cues = [], [], [], []
    t = 0.6
    morceaux.append(np.zeros(int(0.6 * hz), dtype=np.float32))
    for r in tuto.repliques:
        if r["type"] == "voix":
            son = np.asarray(synth(r["texte"]), dtype=np.float32)
            duree = len(son) / hz
            morceaux.append(son)
            cues.append((t, duree, r["texte"]))
        else:
            duree = r["duree"]
            morceaux.append(np.zeros(int(duree * hz), dtype=np.float32))
        beats.append({"debut": t, "fin": t + duree, "section": r["section"], "note": r.get("note", "")})
        for g in r["gestes"]:
            g = dict(g)
            g["debut"] = round(t + g.pop("a") * duree, 3)
            g["duree"] = g.pop("d")
            actions.append(g)
        if r["type"] == "pause":
            actions.append({"type": "pause", "debut": t, "duree": duree, "texte": r["texte"], "titre": r["titre"], "id": None})
        pause_apres = r.get("apres", 0)
        morceaux.append(np.zeros(int(pause_apres * hz), dtype=np.float32))
        t += duree + pause_apres
    total = t + 1.5
    morceaux.append(np.zeros(int(1.5 * hz), dtype=np.float32))
    actions.sort(key=lambda g: g["debut"])

    # dossier stable : une capture interrompue (machine redémarrée) reprend au dernier morceau fini
    tmp = os.path.join(os.path.expanduser("~"), ".rendu-tuto", tuto.nom)
    os.makedirs(tmp, exist_ok=True)
    wav = os.path.join(tmp, "voix.wav")
    sf.write(wav, np.concatenate(morceaux), hz)
    plan = os.path.join(tmp, "plan.json")
    contenu = json.dumps({"titre": tuto.titre, "beats": beats, "actions": actions, "total": total, "ips": IPS})
    if not os.path.exists(plan) or open(plan).read() != contenu:
        for f in os.listdir(tmp):
            if f.startswith("morceau-"):
                os.remove(os.path.join(tmp, f))
        open(plan, "w").write(contenu)
    muet = os.path.join(tmp, "muet.mp4")
    print("voix : %d min %02d ; capture des images…" % (int(total) // 60, int(total) % 60), flush=True)
    subprocess.run(["node", os.path.join(ICI, "capturer.js"), plan, muet], check=True)
    dossier = os.path.join(RACINE, "videos")
    os.makedirs(dossier, exist_ok=True)
    sortie = os.path.join(dossier, tuto.nom + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", muet, "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a", "64k",
                    "-ac", "1", "-shortest", "-movflags", "+faststart", sortie], check=True)
    ecrire_vtt(sortie[:-4] + ".vtt", cues)
    print("%s : %d min %02d, %.1f Mo, %d répliques" % (os.path.basename(sortie), int(total) // 60, int(total) % 60,
                                                    os.path.getsize(sortie) / 1e6, len(tuto.repliques)), flush=True)
    return plan


def charger(chemin):
    spec = importlib.util.spec_from_file_location("tuto_script", chemin)
    m = importlib.util.module_from_spec(spec)
    sys.path.insert(0, ICI)
    spec.loader.exec_module(m)
    return m.TUTO


def brouillon(tuto, dossier):
    """Minutage estimé (sans voix) et une image à la fin de chaque réplique : pour contrôler la mise en page."""
    actions, beats, t, fins = [], [], 0.6, []
    for r in tuto.repliques:
        duree = r.get("duree") or max(1.2, len(parle(r["texte"])) / 15.0)
        beats.append({"debut": t, "fin": t + duree, "section": r["section"], "note": r.get("note", "")})
        for g in r["gestes"]:
            g = dict(g); g["debut"] = round(t + g.pop("a") * duree, 3); g["duree"] = g.pop("d"); actions.append(g)
        if r["type"] == "pause":
            actions.append({"type": "pause", "debut": t, "duree": duree, "texte": r["texte"], "titre": r["titre"], "id": None})
        t += duree + r.get("apres", 0)
        fins.append(t - 0.05)
    actions.sort(key=lambda g: g["debut"])
    plan = os.path.join(tempfile.mkdtemp(), "plan.json")
    json.dump({"titre": tuto.titre, "beats": beats, "actions": actions, "total": t + 1, "ips": IPS}, open(plan, "w"))
    subprocess.run(["node", os.path.join(ICI, "capturer.js"), plan, dossier, "--images",
                    ",".join("%.2f" % f for f in fins)], check=True)
    print("brouillon : %d images dans %s, durée estimée %d min %02d" % (len(fins), dossier, int(t) // 60, int(t) % 60))


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[2] == "--brouillon":
        brouillon(charger(sys.argv[1]), sys.argv[3])
    elif len(sys.argv) > 2 and sys.argv[2] == "--texte":
        # Le texte à faire lire (ElevenLabs, enregistrement…) : une réplique par paragraphe.
        t = charger(sys.argv[1])
        print("\n\n".join(parle(r["texte"]) for r in t.repliques if r["type"] == "voix"))
    else:
        # --voix narration.mp3 : la narration enregistrée d'un seul tenant, découpée en répliques.
        # --edge [fr-FR-HenriNeural] : voix neuronale Microsoft gratuite (sinon Kokoro).
        voix = sys.argv[sys.argv.index("--voix") + 1] if "--voix" in sys.argv else None
        edge = None
        if "--edge" in sys.argv:
            i = sys.argv.index("--edge")
            edge = sys.argv[i + 1] if i + 1 < len(sys.argv) and not sys.argv[i + 1].startswith("-") else "fr-FR-HenriNeural"
        produire(charger(sys.argv[1]), os.environ.get("KOKORO_DIR", os.path.join(ICI, "modeles")), voix, edge)
