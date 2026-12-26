"""Bölümün kendi efektleri (telifsiz, kodla üretilir): kalp, daktilo, sayfa, parıltı, gemi düdüğü, mors, karton, damga, melek, uçak."""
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


t = T(0.55)
b = lambda t0, a: a * np.sin(2 * np.pi * 52 * np.clip(t - t0, 0, 9)) * np.exp(-np.clip(t - t0, 0, 9) * 17) * (t >= t0)  # noqa: E731
save("heart", b(0, 1) + b(0.17, 0.7))
t = T(0.12)
save("page", F(R.normal(size=t.size), 1500, 8000) * np.exp(-((t - 0.04) / 0.03) ** 2), 0.7)
t = T(0.9)
save("glint", sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 6) * (t >= i * 0.05) for i, f in enumerate((1760, 2217, 2637, 3520))), 0.5)
t = T(0.07)
save("key", F(R.normal(size=t.size), 1200, 6500) * np.exp(-t * 130) + 0.5 * np.sin(2 * np.pi * 210 * t) * np.exp(-t * 70), 0.6, 0.0005, 0.01)
t = T(1.7)
save("horn", sum(np.sin(2 * np.pi * f * t + 0.4 * np.sin(2 * np.pi * f * t)) / (k + 1) for k, f in enumerate((92, 138, 184, 276))) * np.minimum(1, t / 0.15), 0.8, 0.12, 0.5)
t = T(1.25)
code, m, u = "1011101000111011100010111", np.zeros(t.size), 0.05
for k, c in enumerate(code):
    m[(t >= k * u) & (t < (k + 1) * u)] = int(c)
save("morse", np.sin(2 * np.pi * 740 * t) * np.convolve(m, np.ones(90) / 90, "same"), 0.5)
t = T(0.10)
save("card", F(R.normal(size=t.size), 500, 3200) * np.exp(-t * 70) + 0.5 * np.sin(2 * np.pi * 170 * t) * np.exp(-t * 60), 0.7, 0.001, 0.01)
t = T(0.8)
save("stamp", 1.1 * np.sin(2 * np.pi * np.cumsum(46 + 90 * np.exp(-t * 28)) / SR) * np.exp(-t * 7) + 0.7 * F(R.normal(size=t.size), 200, 2500) * np.exp(-t * 34), 0.95, 0.001, 0.05)
t = T(1.6)
save("angel", sum(np.sin(2 * np.pi * f * t * (1 + 0.002 * np.sin(2 * np.pi * 5 * t))) for f in (523, 659, 784, 1046)) * np.exp(-t * 1.4), 0.5, 0.12, 0.3)
t = T(1.8)
save("plane", (np.sign(np.sin(2 * np.pi * np.cumsum(96 - 14 * t) / SR)) * 0.4 + F(R.normal(size=t.size), 80, 700)) * np.exp(-((t - 0.8) / 0.6) ** 2), 0.7, 0.05, 0.3)
t = T(0.7)
save("fall", F(R.normal(size=t.size), 300, 2600) * (t / 0.7) ** 2, 0.8, 0.05, 0.01)
