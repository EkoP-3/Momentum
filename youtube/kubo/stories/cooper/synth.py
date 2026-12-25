"""Bölümün kendi efektleri (telifsiz, kodla üretilir): rüzgâr, yağmur, gök gürültüsü, jet, kalp, tik, sayfa, TV kapanışı."""
import os
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
SR = 44100
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audio")
os.makedirs(D, exist_ok=True)
R = np.random.default_rng(7)
T = lambda s: np.arange(int(SR * s)) / SR  # noqa: E731
F = lambda x, lo, hi: sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), x)  # noqa: E731


def save(n, x, peak=0.8, fi=0.006, fo=0.006):
    x = x / (np.abs(x).max() + 1e-9) * peak
    a, b = int(SR * fi), int(SR * fo)
    x[:a] *= np.linspace(0, 1, a)
    x[-b:] *= np.linspace(1, 0, b)
    wavfile.write(os.path.join(D, n + ".wav"), SR, (x * 32767).astype("int16"))


t = T(6.4)
save("wind", F(R.normal(size=t.size), 180, 900) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.55 * t)) + 0.5 * F(R.normal(size=t.size), 60, 160), 0.7, 0.15, 0.4)
t = T(3.0)
save("fall", F(R.normal(size=t.size), 300, 2200) * (0.15 + (t / 3) ** 1.6) + 0.35 * np.sin(2 * np.pi * np.cumsum(520 - 120 * t) / SR) * (t / 3) ** 2 * 0.3, 0.8, 0.05, 0.12)
save("rain", F(R.normal(size=int(SR * 6)), 1800, 9000), 0.5, 0.2, 0.4)
t = T(2.4)
save("thunder", F(R.normal(size=t.size), 35, 240) * np.exp(-t * 1.7) * (0.6 + 0.4 * np.sin(2 * np.pi * 5 * t + 2 * np.sin(9 * t))) + 0.4 * F(R.normal(size=t.size), 400, 3000) * np.exp(-t * 16), 0.9, 0.004, 0.3)
t = T(2.6)
save("jet", F(R.normal(size=t.size), 90, 1400) * np.exp(-((t - 1.2) / 0.75) ** 2) + 0.12 * np.sin(2 * np.pi * np.cumsum(1500 - 260 * t) / SR) * np.exp(-((t - 1.1) / 0.6) ** 2), 0.8, 0.05, 0.3)
t = T(0.55)
b = lambda t0, a: a * np.sin(2 * np.pi * 52 * np.clip(t - t0, 0, 9)) * np.exp(-np.clip(t - t0, 0, 9) * 17) * (t >= t0)  # noqa: E731
save("heart", b(0, 1) + b(0.17, 0.7))
t = T(0.09)
save("tick", np.sin(2 * np.pi * 2100 * t) * np.exp(-t * 90) + 0.5 * R.normal(size=t.size) * np.exp(-t * 260))
t = T(0.12)
save("page", F(R.normal(size=t.size), 1500, 8000) * np.exp(-((t - 0.04) / 0.03) ** 2), 0.7)
t = T(0.9)
save("glint", sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 6) * (t >= i * 0.05) for i, f in enumerate((1760, 2217, 2637, 3520))), 0.5)
t = T(0.45)
save("tvoff", np.sin(2 * np.pi * np.cumsum(3200 * np.exp(-t * 11) + 60) / SR) * np.exp(-t * 7) + 0.8 * R.normal(size=t.size) * np.exp(-t * 120), 0.8)
t = T(1.2)
save("bomb", (np.abs(((t * 5) % 1)) < 0.35) * np.sign(np.sin(2 * np.pi * 1320 * t)) * 0.6, 0.5)
t = T(0.07)
save("key", F(R.normal(size=t.size), 1200, 6500) * np.exp(-t * 130) + 0.5 * np.sin(2 * np.pi * 210 * t) * np.exp(-t * 70), 0.6, 0.0005, 0.01)
