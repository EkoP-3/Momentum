"""Bölüme özel efektler (kendi üretimimiz): fiş, kart, bozuk para, jet, kalp, kapı zili, gerilim."""
import os
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
SR = 48000; O = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audio"); R = np.random.default_rng(7); T = lambda d: np.arange(int(d * SR)) / SR  # noqa: E731
bp = lambda x, a, b: sosfilt(butter(2, (a, b), "band", fs=SR, output="sos"), x)  # noqa: E731


def save(n, x, p=0.8): x = x / np.abs(x).max() * p; x[:48] *= np.linspace(0, 1, 48); x[-480:] *= np.linspace(1, 0, 480); wavfile.write(os.path.join(O, n + ".wav"), SR, (x * 32767).astype("int16"))


def clicks(d, n, f, dec, spread=1.0):
    x = np.zeros(int(d * SR) + SR // 4)
    for t0 in np.sort(R.uniform(0, d, n) ** spread): u = T(0.09); g = f * R.uniform(.85, 1.2); c = (np.sin(2 * np.pi * g * u) + .6 * np.sin(2 * np.pi * g * 1.53 * u) + .3 * np.sin(2 * np.pi * g * 2.31 * u)) * np.exp(-u * dec) * R.uniform(.35, 1); i = int(t0 * SR); x[i:i + len(c)] += c
    return x


save("chips", clicks(0.55, 15, 2900, 95)); save("chips_s", clicks(0.16, 4, 3000, 95)); u = T(0.16); save("card", bp(R.normal(size=len(u)), 1800, 7500) * np.exp(-((u - .05) / .035) ** 2) + 0)
u = T(1.1); c = sum(a * np.sin(2 * np.pi * f * u) * np.exp(-u * k) for a, f, k in ((1, 3150, 6), (.6, 4720, 8), (.4, 6900, 12))); x = np.zeros(int(1.5 * SR))
for t0, g in ((0, 1), (.27, .5), (.45, .3), (.57, .2), (.65, .12)): i = int(t0 * SR); m = min(len(c), len(x) - i); x[i:i + m] += g * c[:m]
save("coin", x); u = T(2.4); e = np.exp(-((u - 1.0) / .62) ** 2); n = bp(R.normal(size=len(u)), 160, 1900); save("jet", n * e + .18 * np.sin(2 * np.pi * np.cumsum(1500 - 420 * u / 2.4) / SR) * e)
u = T(0.5); b = lambda t0: np.where(u > t0, np.sin(2 * np.pi * np.cumsum(62 - 18 * np.clip(u - t0, 0, .2) * 5) / SR) * np.exp(-np.clip(u - t0, 0, 1) * 22), 0); save("heart", b(0.0) + .7 * b(.19))  # noqa: E731
u = T(1.3); save("bell", np.sin(2 * np.pi * 784 * u) * np.exp(-u * 4) + np.where(u > .28, np.sin(2 * np.pi * 622 * u) * np.exp(-np.clip(u - .28, 0, 2) * 3.4), 0)); u = T(1.5); save("rise", bp(R.normal(size=len(u)), 300, 2600) * (u / 1.5) ** 2.2 + .25 * np.sin(2 * np.pi * np.cumsum(180 + 520 * (u / 1.5) ** 2) / SR) * (u / 1.5) ** 2)
u = T(0.45); save("paper", bp(R.normal(size=len(u)), 900, 6500) * (.4 + .6 * np.abs(np.sin(u * 46))) * np.exp(-((u - .16) / .13) ** 2)); print("efektler hazır")
