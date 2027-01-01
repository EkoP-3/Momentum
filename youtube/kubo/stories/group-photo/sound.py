"""10 SECOND TIMER: zaman çizgisi ve ses. Bip sesi sayacı sayar; her hatada tek ana ses; müzik baştan sona sürer, yalnız kısılır."""
import importlib.util, os, subprocess, sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
HERE = os.path.dirname(os.path.abspath(__file__)); sp = importlib.util.spec_from_file_location("snd3", os.path.join(HERE, "..", "snack-3am", "sound.py")); A = importlib.util.module_from_spec(sp); sp.loader.exec_module(A)
SR, lib, nz = A.SR, A.lib, A.nz; FPS = 24
# (ad, kare): "#n" = önceki çekimin son karesinden n. fotoğraf
TL = [("press1", 36), ("slip", 54), ("#1", 20), ("press2", 22), ("jump", 42), ("splat", 28), ("#2", 21), ("press3", 24), ("ride", 30), ("crash", 18), ("#3", 22), ("press4", 36), ("sit", 92), ("#4", 22), ("full", 48), ("stare", 42), ("again", 18)]
S0, _f = {}, 0
for _n, _d in TL: S0[_n] = _f / FPS; _f += _d
FRAMES, TOTAL = _f, _f / FPS
PRESS = [S0["press1"] + .30, S0["press2"] + .42, S0["press3"] + .45, S0["press4"] + .92]; SHOT = [S0["#%d" % i] for i in (1, 2, 3, 4)]
MUSIC = 0.20


def count(t):
    """Sayaçta görünen sayı; fotoğraf anında 0, sayaç kapalıyken None."""
    for a, b in zip(PRESS, SHOT):
        if a <= t < b: return max(1, int(np.ceil(10 * (1 - (t - a) / (b - a)))))
    return None


def load(path, a=0.0, d=None, p=0.9):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").astype("float64"); x = x[int(a * SR):None if d is None else int((a + d) * SR)]; return nz(x.copy(), p, 0.003, 0.02)


def web(n, *a, **k): return load(os.path.join(HERE, "audio", n + ".mp3"), *a, **k)


def trim(x, k=0.08): return x[max(0, np.flatnonzero(np.abs(x) > k * np.abs(x).max())[0] - 60):]


def roll(d):
    """Parkede hızlanan sandalye tekerlekleri."""
    r = np.random.default_rng(4); n = int(d * SR); t = np.arange(n) / SR; x = sosfilt(butter(2, (180, 1500), "band", fs=SR, output="sos"), r.normal(size=n)); ph = np.cumsum(9 + 26 * t / d) / SR; return nz(x * (0.45 + 0.55 * (np.sin(2 * np.pi * ph) > 0.2)) * (0.3 + 0.7 * t / d), 0.9, 0.02, 0.02)


def beep(f=1900, d=0.055): t = np.arange(int(d * SR)) / SR; return nz(np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t), 0.9, 0.003, 0.02)


def rub(d=0.75):
    """Camda kayan el: inen ince gıcırtı."""
    n = int(d * SR); t = np.arange(n) / SR; f = 980 - 420 * t / d + 25 * np.sin(2 * np.pi * 21 * t); x = np.sin(2 * np.pi * np.cumsum(f) / SR); return nz((x + 0.4 * np.sign(x)) * (0.6 + 0.4 * np.sin(2 * np.pi * 17 * t)), 0.9, 0.04, 0.08)


def build():
    X = np.zeros((int(SR * (TOTAL + 2)), 2)); at = lambda s, t: S0[s] + t  # noqa: E731
    def put(x, t, v, pan=0.0):
        i = int(t * SR); m = min(len(x), len(X) - i); X[i:i + m, 0] += v * x[:m] * (1 - max(0, pan)); X[i:i + m, 1] += v * x[:m] * (1 + min(0, pan))
    mp = os.path.join(HERE, "..", "pet-rock", "audio", "music_numbers.m4a")
    if os.path.exists(mp):                                                     # kullanıcının müziği: hiç kesilmez; sessiz bakışta ve otururken daha kısık
        m = load(mp, 0, 40); k = np.flatnonzero(np.abs(m) > 0.12)[0]; m = m[k:k + int(TOTAL * SR)].copy(); g = np.interp(np.arange(len(m)) / SR, [0, at("press4", 0) - .2, at("press4", .2), at("sit", 2.1), at("sit", 2.5), at("full", .7), at("full", .9), at("again", .2), TOTAL], [1, 1, .55, .55, 1.15, 1.15, .42, .42, 1]); put(m * g, 0, MUSIC)
    last = None                                                                # sayaç bipleri: her sayıda bir, son üçte tiz
    for f in range(FRAMES):
        c = count(f / FPS)
        if c is not None and c != last: put(beep(2350 if c <= 3 else 1900), f / FPS, .20 if c <= 3 else .14)
        last = c
    sh = trim(web("camera-shutter-sound-effect"))
    for p in PRESS: put(lib("ui_toggle_1"), p, .55)
    for t in SHOT: put(sh, t, .75)
    for i in range(3): put(lib("step_wood_%d" % i), at("press1", 1.22 + .13 * i), .35); put(lib("step_wood_%d" % (i + 1)), at("slip", .06 + .17 * i), .45); put(lib("step_wood_%d" % i), at("jump", .05 + .15 * i), .45)
    put(trim(web("cartoon-slip-up")), at("slip", .60), .60); put(trim(web("body-fall-cartoon")), at("slip", 1.01), .95)
    put(lib("whoosh_1"), at("jump", .50), .75); put(lib("door_close_1"), at("jump", 1.36), .95); put(lib("bodyfall_1"), at("splat", .27), .9); put(rub(), at("splat", .50), .13)
    put(roll(1.25), at("ride", 0), .55); put(lib("whoosh_0"), at("ride", .45), .35)
    c = at("crash", .12); put(nz(trim(web("cartoon-splat"))[:int(.85 * SR)].copy(), .9, .002, .25), c, .55); put(lib("plate_2"), c + .03, .55, .3); put(lib("wood_knock_1"), c, .6); put(web("crowd-screaming", .4, 1.2), at("crash", .25), .09)
    for i in range(5): put(lib("step_wood_%d" % (i % 5)), at("sit", .02 + .23 * i), .24)
    put(lib("cloth_2"), at("sit", 1.72), .45); put(lib("cloth_4"), at("sit", 2.45), .35); put(trim(web("audience-aww-deltarune")), at("sit", 2.35), .42)
    put(web("buzzer-error", 0.0, .62), at("full", .75), .40)
    put(lib("hit_soft_1"), at("stare", 1.50), .55); put(lib("ui_pop_2"), at("again", .36), .4)
    Y = sosfilt(butter(2, 45, "high", fs=SR, output="sos"), X[:int(TOTAL * SR)], axis=0); amb = lib("amb_house"); amb = np.tile(amb, int(len(Y) / len(amb)) + 1)[:len(Y)]; Y += 0.04 * amb[:, None] / np.abs(amb).max(); Y = np.tanh(Y * 0.95); Y[-300:] *= np.linspace(1, 0, 300)[:, None]; return Y


if __name__ == "__main__": x = build(); wavfile.write(sys.argv[1], SR, (x / np.abs(x).max() * 32000).astype("int16")); print(round(TOTAL, 2), {k: round(v, 2) for k, v in S0.items()})
