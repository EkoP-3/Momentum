"""Satır ses dosyalarını sahne boşluklarıyla birleştirir: python timing.py satır_klasörü çıktı_klasörü -> vo.flac + vo.json"""
import json, sys
import numpy as np, soundfile as sf
SR = 24000
# saniye: satırdan ÖNCE eklenen boşluk (geçiş, şaka, ses efekti payı)
EXTRA = {0: 0.5, 7: 1.3, 8: 0.7, 10: 0.2, 12: 0.9, 14: 0.5, 19: 0.3, 20: 0.6, 27: 0.6, 31: 0.3, 33: 0.5, 37: 0.9, 38: 0.5, 39: 1.0, 43: 0.3, 44: 0.6, 47: 0.8, 48: 1.6, 51: 0.8, 53: 0.3, 54: 0.5, 57: 0.4, 58: 1.0, 59: 1.0, 63: 0.3, 65: 0.6, 66: 0.9, 68: 0.5, 70: 0.4, 73: 0.5, 76: 1.2, 77: 0.4, 79: 1.2, 81: 1.1, 85: 0.8, 86: 0.9, 91: 1.2, 92: 1.3, 93: 0.9, 94: 0.5}
GAP, SPEAKER, SECTION, TAIL = 0.20, 0.30, 0.75, 14.0


def lines(src):
    sec, out = "", []
    for l in open(src):
        l = l.strip()
        if l.startswith("#"): sec = l[1:].strip()
        elif l: out.append((sec, *l.split("|", 1)))
    return out


if __name__ == "__main__":
    import os
    src, dst = sys.argv[1:3]; L = lines(os.path.join(os.path.dirname(os.path.abspath(__file__)), "script.txt")); au, meta, t, prev = [], [], 0.0, None
    for i, (sec, who, txt) in enumerate(L):
        a, _ = sf.read(f"{src}/{i:03d}.wav", dtype="float32"); w = json.load(open(f"{src}/{i:03d}.json")); a = a * min(4.0, 0.085 / max(1e-4, float(np.sqrt(np.mean(a[np.abs(a) > 0.01] ** 2)))))
        g = (0.0 if prev is None else SECTION if sec != prev[0] else SPEAKER if who != prev[1] else GAP) + EXTRA.get(i, 0); n = int(g * SR); au.append(np.zeros(n, "float32")); t += n / SR
        meta.append(dict(i=i, sec=sec, who=who, text=txt, start=round(t, 3), end=round(t + len(a) / SR, 3), words=[[x, round(t + s, 3), round(t + e, 3)] for x, s, e in w])); au.append(a); t += len(a) / SR; prev = (sec, who)
    au.append(np.zeros(int(TAIL * SR), "float32")); sf.write(f"{dst}/vo.flac", np.clip(np.concatenate(au), -1, 1), SR); json.dump(meta, open(f"{dst}/vo.json", "w"), indent=0); print("toplam %.1f sn = %d:%02d" % (t + TAIL, (t + TAIL) // 60, (t + TAIL) % 60))
