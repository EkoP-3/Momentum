"""Satır satır Kokoro sesi + kelime zamanları.  python voice.py <satır klasörü> [satır no ...]   sonra timing.py birleştirir."""
import json, os, sys
import numpy as np, soundfile as sf
from kokoro import KPipeline
HERE = os.path.dirname(os.path.realpath(__file__)); OUT = sys.argv[1]; ONLY = set(map(int, sys.argv[2:]))
V = {"K": ("bm_george", 1.12), "P": ("am_michael", 1.12), "D": ("af_heart", 1.0), "E": ("af_sarah", 1.08), "F": ("am_onyx", 1.05), "C": ("am_fenrir", 1.05), "I": ("bm_lewis", 1.0)}
SLOW = {"Six.": 0.92, "Total.": 0.92, "No.": 0.95, "Vegas.": 0.9, "Thousand.": 0.92, "Card.": 0.95, "A few.": 0.95, "Yes.": 1.0, "Huh.": 0.95}
P = {c: KPipeline(lang_code=c, repo_id="hexgrad/Kokoro-82M") for c in "ab"}
L = [(int(l.split(":", 1)[0]), *l.split(":", 1)[1].strip().split("|", 1)) for l in open(HERE + "/script.txt") if l.strip() and l[0] != "#"]                       # kimlik:kişi|cümle
for i, w, txt in L:
    if ONLY and i not in ONLY: continue
    v, sp = V[w]; a, W, off = [], [], 0.0; say = txt.replace("Vegas", "[Vegas](/vˈAɡəs/)") if v[0] == "b" else txt      # İngiliz sözlüğü "Viigas" okuyor
    for r in P[v[0]](say, voice=v, speed=SLOW.get(txt, sp)):
        x = r.audio.numpy()
        for k in r.tokens:
            if k.start_ts is None or (W and not k.text[0].isalnum()): continue
            W.append([k.text, off + k.start_ts, off + k.end_ts])
        a.append(x); off += len(x) / 24000
    a = np.concatenate(a); j = np.where(abs(a) > 0.012)[0]; b, e = max(0, j[0] - 360), min(len(a), j[-1] + 1200); a = a[b:e].copy(); a[-360:] *= np.linspace(1, 0, 360); d = len(a) / 24000
    sf.write(f"{OUT}/{i:03d}.wav", a, 24000); json.dump([[t, round(max(0, p - b / 24000), 3), round(min(d, q - b / 24000), 3)] for t, p, q in W], open(f"{OUT}/{i:03d}.json", "w"))
print(len(L), "satır")
