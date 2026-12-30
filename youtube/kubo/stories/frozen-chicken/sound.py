"""Mom said take out the chicken: müzik baştan sona kısık çalar, her anda tek ana ses."""
import importlib.util, os, sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
HERE = os.path.dirname(os.path.abspath(__file__)); sp = importlib.util.spec_from_file_location("snd4", os.path.join(HERE, "..", "quiet-3am", "sound.py")); Q = importlib.util.module_from_spec(sp); sp.loader.exec_module(Q)
SR, lib, nz, load = Q.SR, Q.lib, Q.nz, Q.load
ORDER = [("text", 2.75), ("freezer", 3.0), ("dry", 1.75), ("hen", 2.25), ("bonk", 2.25), ("lights", 2.0), ("behind", 2.25), ("knew", 3.75)]
MUSIC, SCREAM = .24, .09
S0, _f = {}, 0
for n, d in ORDER:
    S0[n] = _f / 24; _f += round(d * 24)
TOTAL = _f / 24
web = lambda n, *a, **k: load(os.path.join(HERE, "audio", n + ".mp3"), *a, **k)  # noqa: E731
filt = lambda x, f, k="low": sosfilt(butter(2, f, k, fs=SR, output="sos"), x)  # noqa: E731


def dryer(d):
    n = int(d * SR); t = np.arange(n) / SR; r = np.random.default_rng(4); x = filt(filt(r.normal(size=n), 420, "high"), 2600); x = x / np.abs(x).max() + 0.22 * np.sin(2 * np.pi * 236 * t + 2 * np.sin(2 * np.pi * 7 * t)); return nz(x * np.minimum(1, t / 0.08) * np.clip((d - t) / 0.18, 0, 1), 0.9, 0.01, 0.02)


def build():
    X = np.zeros((int(SR * (TOTAL + 1)), 2)); at = lambda s, t: S0[s] + t  # noqa: E731
    def put(x, t, v, pan=0.0):
        i = int(t * SR); m = min(len(x), len(X) - i); X[i:i + m, 0] += v * x[:m] * (1 - max(0, pan)); X[i:i + m, 1] += v * x[:m] * (1 + min(0, pan))
    mp = os.path.join(HERE, "..", "pet-rock", "audio", "music_numbers.m4a")
    if os.path.exists(mp): m = load(mp, 0, 40); k = np.flatnonzero(np.abs(m) > 0.12)[0]; put(m[k:k + int(TOTAL * SR)], 0, MUSIC)
    put(web("iphone-glass", 0, 1.3), .95, .32); put(lib("whoosh_1"), 2.0, .3)
    put(lib("door_open_0"), at("freezer", 0), .4); put(lib("wood_knock_1"), at("freezer", .87), .35); put(lib("wood_knock_2"), at("freezer", 1.22), .4); put(web("ice-crack-eff", .62, .9), at("freezer", 1.56), .5); put(lib("bodyfall_1"), at("freezer", 2.05), .6)
    put(dryer(1.12), at("dry", 0), .22); put(web("water-drop-plop"), at("dry", 1.38), .45)
    c = web("chicken-clucks-lovingly", .78, .5); put(c, at("hen", .08), .42); put(c, at("hen", .62), .34); put(lib("cloth_2"), at("hen", 1.22), .35); put(web("water-drop-plop"), at("hen", 1.84), .22)
    put(lib("whoosh_0"), at("bonk", .22), .3); put(web("big-anvil-hit"), at("bonk", .42), .38); put(lib("metal_heavy_1"), at("bonk", 1.5), .3)
    put(web("car-horn-beep", 0, .5), at("lights", .3), .16, .4); put(lib("whoosh_2"), at("lights", 1.05), .25); put(lib("door_open_1"), at("lights", 1.5), .5, .3)
    for i, t in enumerate((.15, .6, 1.0, 1.45, 1.8)): put(web("water-drop-plop"), at("behind", t + .5), .13 + .02 * i, -.3)
    put(lib("whoosh_1"), at("knew", .45), .3); put(lib("ui_confirm_1"), at("knew", .78), .35); put(web("bonk_7zPAD7C"), at("knew", 2.5), .5); put(lib("bodyfall_2"), at("knew", 2.5), .5); put(filt(web("chicken-on-tree-screaming", .72, 1.0), 4800), at("knew", 2.62), SCREAM); put(lib("wood_knock_3"), at("knew", 2.84), .3)
    Y = filt(X[:int(TOTAL * SR)].T, 45, "high").T; Y = np.tanh(Y * 0.95); Y[-300:] *= np.linspace(1, 0, 300)[:, None]; return Y


if __name__ == "__main__":
    x = build(); wavfile.write(sys.argv[1], SR, (x / np.abs(x).max() * 32000).astype("int16")); print(round(TOTAL, 2), S0)
