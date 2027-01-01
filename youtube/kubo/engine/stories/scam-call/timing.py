"""Satır seslerini şaka boşluklarıyla birleştirir, robot sesini işler: python timing.py satır_klasörü çıktı_klasörü -> vo.flac + vo.json"""
import importlib.util, json, os, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.realpath(__file__)); SR = 24000
# saniye: satırdan ÖNCE eklenen boşluk
EXTRA = {0: 0.5, 1: 0.15, 3: 0.2, 4: 0.25, 5: 0.15, 6: 0.7, 7: 0.5, 10: 0.15, 11: 0.6, 13: -0.05, 14: 0.15, 15: 0.5, 16: 0.35, 21: 0.25, 22: 0.3, 24: 0.45, 27: 1.0, 28: 0.35, 30: 0.25, 32: 0.35, 33: 0.45, 34: 0.35, 35: 0.1, 36: 0.5, 40: 0.15, 41: 0.35, 42: 0.35, 43: 0.25, 45: 0.3, 48: 0.35, 49: 1.1, 50: 0.1, 52: 0.0, 53: 0.25, 54: 0.4, 55: 0.9,
         56: 0.8, 57: 0.7, 59: 0.35, 60: 0.2, 62: 0.4, 63: 0.7, 66: 0.5, 67: 0.9, 68: 0.5, 69: 0.3, 70: 1.1, 71: 0.35, 72: 0.9, 73: 0.9, 74: 0.3, 75: 0.5, 77: 0.3, 78: 0.3, 79: 0.25, 80: 1.5, 81: 0.9, 82: 0.7, 83: 0.3, 84: 1.3, 85: 0.3, 86: 1.0, 87: 0.5, 90: 1.1, 91: 0.5, 92: 1.1}
GAP, SPEAKER, SECTION, TAIL = 0.16, 0.20, 0.55, 9.5


def lines():
    sec, out = "", []
    for l in open(os.path.join(HERE, "script.txt")):
        l = l.strip()
        if l.startswith("#"): sec = l[1:].strip()
        elif l: out.append((sec, *l.split("|", 1)))
    return out


def robot(a, loud=False):
    """Telefon menüsü sesi: dar bant, hafif halka modülasyonu ve kısa tarak yankısı; sözler anlaşılır kalır."""
    from scipy.signal import butter, sosfilt
    t = np.arange(len(a)) / SR; b = sosfilt(butter(3, [260, 3600], "band", fs=SR, output="sos"), a); r = b * np.sign(np.sin(2 * np.pi * 52 * t)) ; c = b.copy()
    for d, g in ((0.0071, 0.55), (0.0119, 0.35)): n = int(d * SR); c[n:] += g * b[:-n]
    y = 0.72 * c + 0.38 * r
    return np.tanh(y * (5 if loud else 1.6)) / (1.2 if loud else 1.6)


def phone(a):
    from scipy.signal import butter, sosfilt
    return np.tanh(sosfilt(butter(2, [300, 4200], "band", fs=SR, output="sos"), a) * 1.5) / 1.5


if __name__ == "__main__":
    src, dst = sys.argv[1:3]; L = lines(); au, meta, t, prev = [], [], 0.0, None
    for i, (sec, who, txt) in enumerate(L):
        a, _ = sf.read(f"{src}/{i:03d}.wav", dtype="float32"); w = json.load(open(f"{src}/{i:03d}.json"))
        if who == "R": a = robot(a, i == 51).astype("float32")
        lv = lambda q: float(np.sqrt(np.mean(q[np.abs(q) > 0.01] ** 2)))  # noqa: E731
        a = a * min(4.0, {5: 0.105, 13: 0.10, 51: 0.10, 72: 0.11}.get(i, 0.085) / max(1e-4, lv(a)))
        g = max(0.04, (0.0 if prev is None else SECTION if sec != prev[0] else SPEAKER if who != prev[1] else GAP) + EXTRA.get(i, 0)); n = int(g * SR); au.append(np.zeros(n, "float32")); t += n / SR
        meta.append(dict(i=i, sec=sec, who=who, text=txt, start=round(t, 3), end=round(t + len(a) / SR, 3), words=[[x, round(t + s, 3), round(t + e, 3)] for x, s, e in w])); au.append(a); t += len(a) / SR; prev = (sec, who)
    au.append(np.zeros(int(TAIL * SR), "float32")); sf.write(f"{dst}/vo.flac", np.clip(np.concatenate(au), -1, 1), SR); json.dump(meta, open(f"{dst}/vo.json", "w"), indent=0); print("toplam %.1f sn = %d:%02d" % (t + TAIL, (t + TAIL) // 60, (t + TAIL) % 60))
