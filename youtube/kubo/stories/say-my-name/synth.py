"""Bölümün efektleri (telifsiz, kodla): duvardan gelen boğuk vuruş, parçalanıp yok olma, geri gelme, kalp, parıltı, melek.
python synth.py [walter.wav]  -> komşu Walter'ın sesi (Kokoro bm_lewis, biraz kalınlaştırılmış) de kesilip yazılır."""
import os, sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, resample_poly, sosfilt
SR = 44100
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audio")
os.makedirs(D, exist_ok=True)
R = np.random.default_rng(11)
T = lambda s: np.arange(int(SR * s)) / SR  # noqa: E731
F = lambda x, lo, hi: sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), x)  # noqa: E731


def save(n, x, peak=0.8, fi=0.006, fo=0.006):
    x = x / (np.abs(x).max() + 1e-9) * peak
    a, b = int(SR * fi), int(SR * fo)
    x[:a] *= np.linspace(0, 1, a)
    x[-b:] *= np.linspace(1, 0, b)
    wavfile.write(os.path.join(D, n + ".wav"), SR, (x * 32767).astype("int16"))


t = T(0.32)                                                                 # yumruk duvara: gövde + kısa tahta sesi
hit = np.sin(2 * np.pi * np.cumsum(88 + 90 * np.exp(-t * 45)) / SR) * np.exp(-t * 17) + 0.5 * F(R.normal(size=t.size), 180, 1400) * np.exp(-t * 60)
save("knock", hit, 0.95, 0.001, 0.03)
save("knock_far", sosfilt(butter(2, 420, "low", fs=SR, output="sos"), hit), 0.9, 0.001, 0.03)
t = T(0.55)
b = lambda t0, a: a * np.sin(2 * np.pi * 52 * np.clip(t - t0, 0, 9)) * np.exp(-np.clip(t - t0, 0, 9) * 17) * (t >= t0)  # noqa: E731
save("heart", b(0, 1) + b(0.17, 0.7))


def cubes(dur, up):
    """Uçuşan küplerin çın çın sesi: önce sık, sonra seyrek; geri gelirken tersine yükselir."""
    t = T(dur)
    x = 0.25 * F(R.normal(size=t.size), 3500, 9000) * np.exp(-((t - dur * (0.6 if up else 0.35)) / (dur * 0.3)) ** 2)
    notes = [523, 659, 784, 1046, 1318, 1568, 2093, 2637]
    for k in range(int(dur * 26)):
        q = R.random() ** 1.2 * dur * 0.85
        f = notes[min(7, max(0, int((q / dur if up else 1 - q / dur) * 7 + R.normal() * 0.8)))] * (2 if R.random() < 0.4 else 1)
        u = np.clip(t - q, 0, 9)
        x += 0.35 * np.sin(2 * np.pi * f * u) * np.exp(-u * 22) * (t >= q)
    return x


save("vanish", cubes(1.1, False), 0.6, 0.02, 0.2)
save("reform", cubes(1.1, True), 0.6, 0.05, 0.15)
t = T(0.9)
save("glint", sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 6) * (t >= i * 0.05) for i, f in enumerate((1760, 2217, 2637, 3520))), 0.5)
t = T(1.8)
save("angel", sum(np.sin(2 * np.pi * f * t * (1 + 0.002 * np.sin(2 * np.pi * 5 * t))) for f in (523, 659, 784, 1046)) * np.exp(-t * 1.3), 0.5, 0.12, 0.4)
if len(sys.argv) > 1:
    r, w = wavfile.read(sys.argv[1])
    w = (w / 32768.0 if w.dtype.kind == "i" else w).astype("float64")
    w = resample_poly(w, int(SR * 1.07), int(r)) if r != SR else w           # %7 yavaş ve kalın
    k = SR * 1.07 / 1.0
    for n, a, z in (("kubo_a", 0.0, 0.72), ("kubo_q", 1.28, 2.04), ("goodnight", 2.57, 3.88)):
        c = w[int(a * k):int(z * k)].copy()
        save("w_" + n, c, 0.85, 0.01, 0.04)
        m = sosfilt(butter(4, 750, "low", fs=SR, output="sos"), c)            # duvarın arkasından
        save("wall_" + n, m, 0.85, 0.01, 0.04)
