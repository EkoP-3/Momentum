"""Bölüme özel sesler (telifsiz, kodla üretilir): düdük, tren düdüğü, gök gürültüsü, yazar kasa, projektör uğultusu."""
import os, wave
import numpy as np
A, R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audio"), 48000
rng = np.random.default_rng(2)


def save(n, x):
    x = np.clip(x / max(1e-6, np.abs(x).max()) * 0.85, -1, 1)
    w = wave.open(os.path.join(A, n + ".wav"), "w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R)
    w.writeframes((x * 32767).astype("<i2").tobytes()); w.close()


T = lambda d: np.arange(int(d * R)) / R  # noqa: E731
env = lambda t, a, r: np.clip(t / a, 0, 1) * np.clip((t[-1] - t) / r, 0, 1)  # noqa: E731
low = lambda x, k: np.convolve(x, np.ones(k) / k, "same")  # noqa: E731
t = T(0.9)
f = 2650 + 170 * np.sign(np.sin(2 * np.pi * 34 * t))
save("whistle", (np.sin(2 * np.pi * np.cumsum(f) / R) + 0.4 * np.sin(4 * np.pi * np.cumsum(f) / R) + 0.12 * rng.normal(size=t.size)) * env(t, 0.02, 0.08) * (1 - 0.9 * ((t > 0.28) & (t < 0.36))))
t = T(1.5)
save("train", sum(np.sin(2 * np.pi * q * (1 - 0.03 * np.exp(-t * 6)) * t + 0.4 * np.sin(2 * np.pi * 5 * t)) for q in (311, 370, 466)) * env(t, 0.08, 0.5) + 0.5 * low(rng.normal(size=t.size), 6) * env(t, 0.03, 0.9))
t = T(2.4)
save("thunder", low(rng.normal(size=t.size), 220) * np.exp(-t * 1.7) * (1 + 0.8 * np.sin(2 * np.pi * 3.1 * t)) * np.clip(t / 0.01, 0, 1))
t = T(0.55)
save("cash", (np.sin(2 * np.pi * 2093 * t) + 0.7 * np.sin(2 * np.pi * 3136 * t)) * np.exp(-t * 9) + 0.5 * rng.normal(size=t.size) * np.exp(-t * 60))
t = T(0.4)
save("stamp", low(rng.normal(size=t.size), 30) * np.exp(-t * 26) * 3 + np.sin(2 * np.pi * 90 * t) * np.exp(-t * 18))
t = T(0.7)
save("bars", sum(np.sin(2 * np.pi * q * t) * np.exp(-t * d) for q, d in ((420, 7), (977, 9), (1570, 12), (2210, 16))) + rng.normal(size=t.size) * np.exp(-t * 45))
t = T(1.6)
save("projector", (low(rng.normal(size=t.size), 9) * (0.35 + 0.65 * (np.sin(2 * np.pi * 18 * t) > 0.4))) * env(t, 0.05, 0.3))
print("sesler hazır")
