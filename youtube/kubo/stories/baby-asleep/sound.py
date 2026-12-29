"""The baby finally fell asleep: her an tek ana ses. Son çığlık ilk karedeki çığlığa bağlanır (döngü)."""
import importlib.util, os, sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, lfilter
HERE = os.path.dirname(os.path.abspath(__file__)); sp = importlib.util.spec_from_file_location("snd4", os.path.join(HERE, "..", "quiet-3am", "sound.py")); Q = importlib.util.module_from_spec(sp); sp.loader.exec_module(Q)
SR, lib, nz, load = Q.SR, Q.lib, Q.nz, Q.load
ORDER = [("cry", 2.25), ("lay", 5.0), ("duck", 4.5), ("phone", 3.75), ("dance", 6.5)]
S0, _f = {}, 0
for n, d in ORDER:
    S0[n] = _f / 24; _f += round(d * 24)
TOTAL = _f / 24
web = lambda n, *a, **k: load(os.path.join(HERE, "audio", n + ".mp3"), *a, **k)  # noqa: E731
low = lambda x, f: sosfilt(butter(2, f, "low", fs=SR, output="sos"), x)  # noqa: E731


def stretch(d, f0=26, f1=95, seed=3):
    """Rubber cord under tension: stick-slip ticks that speed up and rise in pitch."""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; ph = np.cumsum(f0 * (f1 / f0) ** (t / d)) / SR; k = np.flatnonzero(np.diff(np.floor(ph)) > 0); x = np.zeros(n); x[k] = r.uniform(0.5, 1, len(k)); y = np.zeros(n)
    for f, g in ((620, 1.0), (1150, 0.7), (2100, 0.35)):
        for a, b in [(i / 8, (i + 1) / 8) for i in range(8)]:                    # resonances climb step by step
            q = f * (1 + 0.8 * a); w = 2 * np.pi * q / SR; p = 0.994; z = x.copy(); z[:int(a * n)] = 0; z[int(b * n):] = 0; y += g * lfilter([1 - p], [1, -2 * p * np.cos(w), p * p], z)
    return nz(y * (0.25 + 0.75 * (t / d) ** 1.5), 0.9, 0.01, 0.01)


def build():
    X = np.zeros((int(SR * (TOTAL + 1)), 2)); at = lambda s, t: S0[s] + t  # noqa: E731
    def put(x, t, v, pan=0.0):
        i = int(t * SR); m = min(len(x), len(X) - i); X[i:i + m, 0] += v * x[:m] * (1 - max(0, pan)); X[i:i + m, 1] += v * x[:m] * (1 + min(0, pan))
    end = at("dance", 5.6); tail = TOTAL - end; put(web("crying-baby-sound", 0.25, tail), end, .95); put(web("crying-baby-sound", 0.25 + tail, 1.3), 0, .95)
    mp = os.path.join(HERE, "..", "pet-rock", "audio", "music_numbers.m4a")
    if os.path.exists(mp):                                                     # user's track: only while he is safe
        m = load(mp, 0, 30); pos = 0.0
        for t0, t1, v in ((at("cry", 1.75), at("lay", 1.2), .30), (at("duck", 3.72), at("phone", .3), .42), (at("dance", 1.15), at("dance", 4.35), .85)):
            n = int((t1 - t0) * SR); x = m[int(pos * SR):int(pos * SR) + n].copy(); put(nz(x, np.abs(x).max(), 0.01, 0.02), t0, v); pos += t1 - t0
    put(lib("cloth_2"), at("lay", .75), .4); put(stretch(1.75), at("lay", 1.2), .55, -.15); put(web("cartoon-boing_7vRWDlc"), at("lay", 2.95), 1.0); put(lib("ui_pop_2"), at("lay", 3.6), .55); put(lib("ui_pop_0"), at("lay", 4.35), .4)
    put(web("squeaky-dog-toy"), at("duck", .54), 1.0); put(web("squeaky-dog-toy-slow", 0.0, 1.66), at("duck", 1.95), .62); put(lib("ui_pop_1"), at("duck", 3.62), .5)
    ring = web("phone-ringing-to-call"); ring = ring[np.flatnonzero(np.abs(ring) > .1)[0]:]; cut = int(1.6 * SR); put(nz(ring[:cut].copy(), .9, .002, .01), at("phone", .3), .6); put(web("water-drop-plop"), at("phone", 1.9), 1.0); put(nz(low(low(np.tile(ring, 2)[cut:cut + int(1.05 * SR)], 480), 480), .9, .01, .02), at("phone", 1.93), .40)
    for i, t in enumerate((.28, .56, .84)): put(lib("step_wood_%d" % i), at("dance", t), .22)
    put(lib("door_close_1"), at("dance", .82), .45)
    for i in range(12): put(lib("step_carpet_%d" % (i % 5)), at("dance", 1.4 + .24 * i), .22, .25 * (-1) ** i)
    put(web("baby-laughing_6etPntD", 0.0, 0.85), at("dance", 4.5), .6, -.3)
    Y = sosfilt(butter(2, 45, "high", fs=SR, output="sos"), X[:int(TOTAL * SR)], axis=0); amb = lib("amb_night"); amb = np.tile(amb, int(len(Y) / len(amb)) + 1)[:len(Y)]; Y += 0.05 * amb[:, None] / np.abs(amb).max(); Y = np.tanh(Y * 0.95); Y[-300:] *= np.linspace(1, 0, 300)[:, None]; return Y


if __name__ == "__main__":
    x = build(); wavfile.write(sys.argv[1], SR, (x / np.abs(x).max() * 32000).astype("int16")); print(round(TOTAL, 2), S0)
