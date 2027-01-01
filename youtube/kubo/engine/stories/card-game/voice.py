"""Anlatım: George (Kubo) ve ortağın sesi. Satır satır üretir, kelime zamanlarını yazar.  python voice.py <çıktı klasörü>"""
import json, sys
import numpy as np, soundfile as sf
from kokoro import KPipeline
OUT = sys.argv[1]
# (ad, ses, hız, satırdan sonraki boşluk sn, metin)
L = [("bet", "bm_george", 1.12, 0.22, "I bet my whole company on a card game."),
     ("planes", "bm_george", 1.20, 0.08, "My planes deliver packages overnight."),
     ("broke", "bm_george", 1.20, 0.16, "And we're almost out of money."),
     ("bill", "bm_george", 1.20, 0.10, "The fuel bill is twenty-four thousand dollars."),
     ("five", "bm_george", 1.05, 0.24, "We have five."),
     ("ask", "bm_george", 1.20, 0.12, "I ask one last investor."),
     ("no", "bm_george", 1.05, 0.30, "He says no."),
     ("home", "bm_george", 1.20, 0.10, "So I don't fly home."),
     ("vegas", "bm_george", 1.05, 0.30, "I fly to Las Vegas."),
     ("last", "bm_george", 1.18, 0.10, "The company's last five thousand dollars."),
     ("table", "bm_george", 1.02, 1.55, "One blackjack table."),
     ("monday", "bm_george", 1.18, 0.18, "On Monday, my partner checks the bank account."),
     ("sum", "bm_george", 1.02, 0.34, "Thirty-two thousand dollars."),
     ("where", "am_michael", 1.12, 0.45, "Where did this come from?"),
     ("vegas2", "bm_george", 0.98, 0.55, "Vegas."),
     ("fortune", "bm_george", 1.18, 0.10, "It wasn't a fortune."),
     ("flying", "bm_george", 1.18, 0.26, "But it kept the planes flying."),
     ("package", "bm_george", 1.20, 0.18, "You've probably had a package from me."),
     ("fred", "bm_george", 1.12, 0.14, "My name is Fred Smith."),
     ("fedex", "bm_george", 1.00, 0.70, "My company? FedEx.")]
P = {c: KPipeline(lang_code=c, repo_id="hexgrad/Kokoro-82M") for c in "ab"}
t, wav, T = 0.10, [np.zeros(2400, np.float32)], []
for n, v, sp, gap, txt in L:
    a, W, off = [], [], 0.0
    for r in P[v[0]](txt, voice=v, speed=sp):
        x = r.audio.numpy()
        for k in r.tokens:
            if k.start_ts is None: continue
            if W and not k.text[0].isalnum(): continue
            W.append([k.text, off + k.start_ts, off + k.end_ts])
        a.append(x); off += len(x) / 24000
    a = np.concatenate(a); i = np.where(abs(a) > 0.012)[0]; b, e = max(0, i[0] - 360), i[-1] + 900; a = a[b:e].copy(); a[-240:] *= np.linspace(1, 0, 240); d = len(a) / 24000
    T.append(dict(n=n, v=v, t0=round(t, 3), t1=round(t + d, 3), gap=gap, text=txt, words=[[w, round(t + max(0, p - b / 24000), 3), round(t + min(d, q - b / 24000), 3)] for w, p, q in W]))
    wav += [a, np.zeros(int(24000 * gap), np.float32)]; t += d + gap
w = np.concatenate(wav); sf.write(OUT + "/vo.wav", w, 24000); json.dump(T, open("timings.json", "w"), indent=0)
for x in T: print(f"{x['t0']:6.2f} {x['t1']:6.2f} {x['n']:8s}", " ".join(f"{a}@{b}" for a, b, _ in x["words"]))
print("toplam", round(len(w) / 24000, 2))
