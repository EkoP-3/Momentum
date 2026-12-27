"""Trying to be quiet at 3 AM: sahne başına tek ana ses. Horlama + müzik = güvende; gürültüde ikisi birden kesilir."""
import importlib.util, os, subprocess, sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
HERE = os.path.dirname(os.path.abspath(__file__)); sp = importlib.util.spec_from_file_location("snd3", os.path.join(HERE, "..", "snack-3am", "sound.py")); A = importlib.util.module_from_spec(sp); sp.loader.exec_module(A)
SR, lib, nz = A.SR, A.lib, A.nz
ORDER = [("step", 3.5), ("lego", 3.75), ("pots", 4.0), ("bite", 4.0), ("reveal", 4.25), ("family", 1.75)]
S0, _f = {}, 0
for n, d in ORDER:
    S0[n] = _f / 24; _f += round(d * 24)
TOTAL = _f / 24


def load(path, a=0.0, d=None, p=0.9):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").astype("float64"); x = x[int(a * SR):None if d is None else int((a + d) * SR)]; return nz(x.copy(), p, 0.002, 0.04)


def web(n, *a, **k):
    return load(os.path.join(HERE, "audio", n + ".mp3"), *a, **k)


def build():
    X = np.zeros((int(SR * (TOTAL + 1)), 2)); at = lambda s, t: S0[s] + t  # noqa: E731
    def put(x, t, v, pan=0.0):
        i = int(t * SR); m = min(len(x), len(X) - i); X[i:i + m, 0] += v * x[:m] * (1 - max(0, pan)); X[i:i + m, 1] += v * x[:m] * (1 + min(0, pan))
    sn = web("snore-mimimimimi")
    def snore(t0, t1, v, far):
        """Always starts on the inhale; far = through the bedroom door."""
        x = np.tile(sn, 3)[:int((t1 - t0) * SR)]; x = nz((sosfilt(butter(2, 1500, "low", fs=SR, output="sos"), x) if far else x).copy(), 0.9, 0.01, 0.015); put(x, t0, v)
    b, f, g = at("step", 1.0), at("lego", 2.45), at("pots", 1.72 + 0.36); tap = at("reveal", 3.45)
    snore(0, b, 0.55, True); snore(at("step", 2.55), f, 0.55, True); snore(at("pots", 0.0), g, 0.5, False); snore(at("bite", 0.0), at("reveal", 0), 0.42, False); snore(at("reveal", 0), tap, 0.75, False)
    mp = os.path.join(HERE, "..", "pet-rock", "audio", "music_numbers.m4a")
    if os.path.exists(mp):                                                     # user's track: plays while he is safe, stops dead with every noise
        m = load(mp, 0, 30); pos = 0.0
        for t0, t1, v in ((0, b, .34), (at("step", 2.72), at("lego", 0.75), .30), (at("lego", 1.75), f, .30), (at("pots", 0.0), g, .30), (at("bite", 0), at("bite", 2.7), .22), (at("family", 0.62), TOTAL, .85)):
            n = int((t1 - t0) * SR); x = m[int(pos * SR):int(pos * SR) + n].copy(); put(nz(x, np.abs(x).max(), 0.004, 0.02), t0, v); pos += t1 - t0
    put(lib("step_carpet_1"), at("step", .42), .35); put(web("wooden-floor-creaks", 0.38, 0.32), b - 0.06, .5); put(web("vine-boom"), b, 1.0)
    put(lib("ui_pop_2"), at("lego", .75), .75); put(A.SIGH, at("lego", 1.95), .55)
    put(lib("wood_knock_1"), f, 1.0, -.2); put(lib("plate_2"), f + .02, .8, -.2)
    put(web("jixaw-metal-pipe-falling-sound"), g, 1.0)
    for i, (q, k) in enumerate(((.10, "metal_heavy_1"), (.22, "plate_1"), (.34, "metal_heavy_3"))):
        put(lib(k), g + q, .5, (-.5, .5, 0)[i])
    put(A.speed(A.LID, 0.86), at("pots", 2.47), .32, .3)
    for i, t in enumerate((.35, .85, 1.3)):
        put(web("chip-bag", 1.12, 0.36), at("bite", t - 0.12), .55 + .12 * i)
    put(web("crunchy-bite", 0.45, 0.6), at("bite", 2.75), 1.0); put(web("light-switch-on", 0.95, 0.35), at("bite", 3.28), .8)
    put(lib("ui_toggle_1"), tap, .8)
    for v, p in ((1.0, 0), (.6, .6), (.6, -.6)):
        put(web("crunchy-bite", 0.45, 0.6), at("family", .62) + .012 * abs(p), v, p)
    Y = sosfilt(butter(2, 45, "high", fs=SR, output="sos"), X[:int(TOTAL * SR)], axis=0); amb = lib("amb_night"); amb = np.tile(amb, int(len(Y) / len(amb)) + 1)[:len(Y)]; Y += 0.05 * amb[:, None] / np.abs(amb).max(); Y = np.tanh(Y * 0.95); Y[-600:] *= np.linspace(1, 0, 600)[:, None]; return Y


if __name__ == "__main__":
    x = build(); wavfile.write(sys.argv[1], SR, (x / np.abs(x).max() * 32000).astype("int16")); print(round(TOTAL, 2), S0)
