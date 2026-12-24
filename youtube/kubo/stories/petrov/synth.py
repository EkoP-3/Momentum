"""Bölümün kendi efektleri (telifsiz, kodla üretilir): siren, saat tiki, kalp atışı, telefon zili, parıltı."""
import os
import numpy as np
from scipy.io import wavfile
SR = 44100
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audio")
os.makedirs(D, exist_ok=True)
T = lambda s: np.arange(int(SR * s)) / SR  # noqa: E731


def save(n, x, peak=0.8):
    x = x / (np.abs(x).max() + 1e-9) * peak
    k = int(SR * 0.006)
    x[:k] *= np.linspace(0, 1, k)
    x[-k:] *= np.linspace(1, 0, k)
    wavfile.write(os.path.join(D, n + ".wav"), SR, (x * 32767).astype("int16"))


def siren(dur, lo=330, hi=620, per=1.7, lp=6):
    t = T(dur)
    f = lo + (hi - lo) * (0.5 - 0.5 * np.cos(2 * np.pi * t / per))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = sum(np.sin(ph * k) / k ** 1.25 for k in range(1, lp))
    x *= 0.8 + 0.2 * np.sin(2 * np.pi * 11 * t)
    d = int(SR * 0.09)                                   # beton sığınak yankısı
    for g in (0.35, 0.2):
        x[d:] += g * x[:-d]
        d = int(d * 1.7)
    return x * np.minimum(1, t / 0.12) * np.minimum(1, (dur - t) / 0.35)


save("siren", siren(3.4))
save("siren_far", siren(6.0, lp=2))
t = T(0.09)
save("tick", np.sin(2 * np.pi * 2100 * t) * np.exp(-t * 90) + 0.5 * np.random.default_rng(1).normal(size=t.size) * np.exp(-t * 260))
t = T(0.55)
b = lambda t0, a: a * np.sin(2 * np.pi * 52 * np.clip(t - t0, 0, 9)) * np.exp(-np.clip(t - t0, 0, 9) * 17) * (t >= t0)  # noqa: E731
save("heart", b(0, 1) + b(0.17, 0.7))
t = T(0.9)
save("glint", sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 6) * (t >= i * 0.05) for i, f in enumerate((1760, 2217, 2637, 3520))), 0.5)
t = T(0.8)
save("ring", (np.sin(2 * np.pi * 1180 * t) + np.sin(2 * np.pi * 1480 * t)) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 22 * t))) * np.exp(-t * 2.2))
