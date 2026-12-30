"""Tanıtım Short'unun zamanları. python tempo.py <satır klasörü> <ses klasörü>  -> vo.flac + vo.json (satır içi uzun sessizlikler kırpılır)
Çekimler anlatımdaki bir kelimede başlar, sonrakine kadar sürer. h_hat 2D (compose.py çizer), gerisi 3D."""
import json, os, re, sys
HERE = os.path.dirname(os.path.realpath(__file__)); AUD = os.path.join(HERE, "../../../stories/market-promo/audio")
SR = 24000; LEAD, GAP, TAIL = 0.12, 0.09, 1.15; EXTRA = {4: 0.10, 5: 0.06, 6: 0.06, 9: 0.05, 10: 0.10}; KEEP = 0.15      # KEEP: satır içinde bırakılan en uzun sessizlik
FPS24 = {"p_open", "p_shelf", "p_box", "p_beat"}; FPS = 24
CUTS = [("p_open", 0, None, 1, 0), ("p_47", 1, "trip", 1, .12), ("p_17", 2, None, 1, .08), ("p_fell", 3, None, 1, .10), ("h_hat", 4, None, 1, .10), ("p_shelf", 5, None, 1, .10), ("p_box", 6, None, 1, .10), ("p_beat", 7, None, 1, .10), ("p_treat", 8, None, 1, .10), ("p_you", 9, None, 1, .06), ("p_full", 10, None, 1, .10)]


def join(src, dst):
    import numpy as np, soundfile as sf
    L = [l.strip().split("|", 1)[1] for l in open(HERE + "/script.txt") if l.strip() and l[0] != "#"]; au, meta, t = [np.zeros(int(LEAD * SR), "f4")], [], LEAD
    for i, txt in enumerate(L):
        a, _ = sf.read("%s/%03d.wav" % (src, i), dtype="float32"); W = json.load(open("%s/%03d.json" % (src, i))); h = 240; e = np.array([np.abs(a[j:j + h]).max() for j in range(0, len(a), h)]) > 0.012; keep = np.ones(len(a), bool); j = 0
        while j < len(e):
            k = j
            while k < len(e) and not e[k]: k += 1
            if k - j > KEEP * SR / h and j > 0 and k < len(e): c = int(KEEP * SR / 2); keep[j * h + c:k * h - c] = False
            j = max(k, j + 1)
        cum = np.concatenate([[0], np.cumsum(keep)]) / SR; f = lambda s: float(cum[min(len(a), max(0, int(s * SR)))]); a = a[keep]; a *= 0.085 / float(np.sqrt(np.mean(a[np.abs(a) > .01] ** 2))); n = 48; a[:n] *= np.linspace(0, 1, n); a[-n:] *= np.linspace(1, 0, n)
        if i: g = int((GAP + EXTRA.get(i, 0)) * SR); au.append(np.zeros(g, "f4")); t += g / SR
        meta.append(dict(i=i, text=txt, start=round(t, 3), end=round(t + len(a) / SR, 3), words=[[w, round(t + f(s), 3), round(t + f(q), 3)] for w, s, q in W])); au.append(a); t += len(a) / SR
    au.append(np.zeros(int(TAIL * SR), "f4")); sf.write(dst + "/vo.flac", np.clip(np.concatenate(au), -1, 1), SR); json.dump(meta, open(dst + "/vo.json", "w"), indent=0); print("%.2f sn" % (t + TAIL))


if __name__ == "__main__" and len(sys.argv) == 3: join(*sys.argv[1:])
VO = json.load(open(AUD + "/vo.json")) if os.path.exists(AUD + "/vo.json") else []


def norm(w): return re.sub(r"[^a-z0-9]", "", w.lower())
def at(line, word=None, nth=1, end=False):
    L = VO[line]
    if word is None: return L["end"] if end else L["start"]
    q = [w for w in L["words"] if norm(w[0]) == norm(word)]
    if len(q) < nth: raise KeyError((line, word, [w[0] for w in L["words"]]))
    return q[nth - 1][2 if end else 1]


ORDER = [c[0] for c in CUTS]
if VO:
    TOTAL = round((VO[-1]["end"] + TAIL) * 12) / 12; _s = [max(0., round((at(l, w, n) - d) * 12) / 12) for _, l, w, n, d in CUTS] + [TOTAL]; T = {c[0]: (_s[i], round(_s[i + 1] - _s[i], 4)) for i, c in enumerate(CUTS)}
def start(n): return T[n][0]
def dur(n): return T[n][1]
if __name__ == "__main__" and VO:
    for n, (s, d) in T.items(): print("%-8s %6.2f %5.2f  %s" % (n, s, d, "24" if n in FPS24 else "12"))
    print("toplam %.2f sn, %d kare 3D" % (TOTAL, sum(d * (24 if n in FPS24 else 12) for n, (s, d) in T.items() if n[0] == "p")))
