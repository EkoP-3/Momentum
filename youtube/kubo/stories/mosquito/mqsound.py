"""Sivrisinek: özgün orkestra + her an tek ana efekt. Müzik ilk kareden son kareye kadar sürer."""
import importlib.util, os, sys, tempfile
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
import mqscore as M
HERE = os.path.dirname(os.path.abspath(__file__)); sp = importlib.util.spec_from_file_location("snd4", os.path.join(HERE, "..", "quiet-3am", "sound.py")); Q = importlib.util.module_from_spec(sp); sp.loader.exec_module(Q)
SR, lib, nz, load = Q.SR, Q.lib, Q.nz, Q.load; ORDER, S0, TOTAL = M.ORDER, M.S0, M.TOTAL
web = lambda n, *a, **k: load(os.path.join(HERE, "audio", n + ".mp3"), *a, **k)  # noqa: E731
filt = lambda x, f, k="low": sosfilt(butter(2, f, k, fs=SR, output="sos"), x)  # noqa: E731
T = lambda d: np.arange(int(d * SR)) / SR  # noqa: E731


def onset(x): return x[max(0, np.flatnonzero(np.abs(x) > .12 * np.abs(x).max())[0] - 60):]
def buzz(d, f0=560, f1=None, wob=.05, seed=0):
    """Wing whine: a soft reed tone, never sharp."""
    t = T(d); r = np.random.default_rng(seed); w = filt(r.normal(size=t.size), 5); w /= np.abs(w).max(); f = np.linspace(f0, f1 or f0, t.size) * (1 + wob * w); p = 2 * np.pi * np.cumsum(f) / SR
    return nz(filt(np.sin(p) + .5 * np.sin(2 * p) + .28 * np.sin(3 * p) + .12 * np.sin(4 * p), 2600) * (.8 + .2 * np.sin(2 * np.pi * 23 * t)), .9, .05, .06)
def whoosh(d, a=300, b=1500, seed=1):
    t = T(d); x = np.random.default_rng(seed).normal(size=t.size); u = t / d; e = np.sin(np.pi * u) ** 2; return nz((filt(x, a, "low") * (1 - u) + filt(filt(x, b), a, "high") * u) * e, .9, .01, .02)
def beamhum(d):
    t = T(d); u = t / d; p = 2 * np.pi * np.cumsum(70 + 80 * u ** 2) / SR; x = np.sin(p) + .5 * np.sin(2.01 * p) + .3 * np.sin(5.03 * p) * (.6 + .4 * np.sin(2 * np.pi * 17 * t)); return nz((x + 1.2 * filt(np.random.default_rng(5).normal(size=t.size), 1800)) * (.55 + .45 * u), .9, .05, .02)


def build():
    N = int(TOTAL * SR); X = np.zeros((N + SR, 2)); at = lambda s, t=0.0: S0[s] + t  # noqa: E731
    def put(x, t, v, pan=0.0):
        i = int(t * SR); m = min(len(x), len(X) - i); X[i:i + m, 0] += v * x[:m] * (1 - max(0, pan)); X[i:i + m, 1] += v * x[:m] * (1 + min(0, pan))
    # land
    put(buzz(.42, 760, 520), 0, .10, .3); put(lib("bodyfall_1"), .42, .55); put(buzz(1.4, 500, seed=2), .5, .07, .2); slap = lib("punch_light_1"); put(slap, 1.92, .75); put(onset(web("clap")), 1.92, .5)
    # lamp
    put(lib("ui_toggle_1"), at("lamp", .14), .35); put(buzz(.95, 540, 640, seed=3), at("lamp", 2.05), .13, .5)
    # suit
    put(lib("cloth_3"), at("suit", .28), .7); put(whoosh(.5), at("suit", .66), .5); put(onset(web("pan-hit-sound-effect"))[:int(.8 * SR)], at("suit", 1.42), .42); put(onset(web("slash-sword")), at("suit", 1.90), .38); put(lib("step_wood_2"), at("suit", 2.86), .5)
    # duel
    put(buzz(.7, 520, 480, seed=4), at("duel", .3), .06, .5); put(whoosh(.55, 250, 1200, 4), at("duel", 2.3), .5)
    # slowmo
    put(whoosh(2.2, 120, 500, 6), at("slowmo", .1), .5); put(whoosh(.35, 400, 2200, 7), at("slowmo", 2.3), .55); put(lib("hit_soft_2"), at("slowmo", 2.62), .9); put(lib("cloth_5"), at("slowmo", 2.66), .6); put(buzz(.5, 480, 560, seed=6), at("slowmo", 3.4), .10, .5)
    # hits
    for j, t in enumerate((.32, .60, .86, 1.08, 1.28)): put(lib("punch_%d" % j), at("hits", t), .62, (-.3, .3, 0, -.3, .3)[j]); put(whoosh(.2, 500, 2500, 10 + j), at("hits", t - .16), .22, (-.4, .4, 0, -.4, .4)[j])
    put(lib("punch_3"), at("hits", 1.72), .9); put(lib("bodyfall_2"), at("hits", 2.72), .7); put(lib("cloth_1"), at("hits", 2.74), .4)
    # bite
    g = onset(web("nervous-gulp_6ErE5dC"))[:int(.42 * SR)]
    for j, t in enumerate((.95, 1.42, 1.90)):
        k = 1 + .16 * j; i = np.arange(0, len(g) - 1, 1 / k); put(nz(np.interp(i, np.arange(len(g)), g), .9, .002, .03), at("bite", t - .10), .62 + .1 * j)
    put(lib("bodyfall_3"), at("bite", 2.6), .95)
    # clash
    vac = web("vacuum-cleaner-sound-effect", 2.0, 5.0); vac *= np.interp(np.arange(len(vac)) / SR, [0, .7, 5], [.15, 1, .7]); put(vac, at("clash", .15), .26, -.4); put(beamhum(3.92), at("clash", 1.05), .40)
    # mom
    put(vac[int(2 * SR):int(5 * SR)] * np.interp(T(3.0), [0, .02, 1.9, 2.5, 3.0], [0, 1, .8, 0, 0]), at("mom"), .10, -.4); put(lib("ui_toggle_0"), at("mom", .02), .55, .5); put(buzz(2.6, 780, 760, .04, 9), at("mom"), .05)
    # smack
    put(lib("cloth_2"), at("smack", 1.30), .45, .3); put(buzz(.66, 760, 800, .06, 15), at("smack", 2.2), .07); put(whoosh(.26, 400, 2400, 16), at("smack", 2.66), .5); put(onset(web("clap")), at("smack", 2.86), .95); put(lib("punch_2"), at("smack", 2.86), .6); put(buzz(.5, 900, 260, .03, 17), at("smack", 2.92), .10, -.3); put(whoosh(.38, 700, 3000, 18), at("smack", 4.0), .20)
    # exit
    for j in range(4): put(lib("step_carpet_%d" % j), at("exit", .1 + .36 * j), .35, .2)
    put(whoosh(1.2, 150, 600, 12), at("exit", .1), .22); put(lib("ui_toggle_2"), at("exit", 2.15), .6, .4)
    # night
    put(buzz(2.3, 430, 500, .05, 11), at("night", 1.5), .09, .4); put(whoosh(.55, 250, 1200, 13), at("night", 3.55), .35); put(lib("bodyfall_1"), at("night", 4.08), .5); put(buzz(.42, 520, 760, seed=14), at("night", 4.08), .06)
    f = tempfile.mktemp(".wav"); M.render(f); r, m = wavfile.read(f); os.remove(f); assert r == 44100; m = m / 32768.0
    if SR != r: k = np.arange(0, len(m) - 1, r / SR); m = np.stack([np.interp(k, np.arange(len(m)), m[:, c]) for c in (0, 1)], 1)
    m = m[:N + SR]; m = np.pad(m, ((0, N + SR - len(m)), (0, 0))); m /= np.percentile(np.abs(m), 99.5)
    fx = np.abs(X).max(1); e = np.sqrt(np.convolve(fx ** 2, np.ones(int(.08 * SR)) / int(.08 * SR), "same")); duck = 1 - .45 * np.clip(e / .25, 0, 1); K = int(.05 * SR); duck = np.convolve(duck, np.ones(K) / K, "same")
    lift = np.interp(np.arange(len(m)) / SR, [0, S0["mom"] - .01, S0["mom"] + .02, S0["mom"] + .7, S0["exit"], S0["exit"] + .1, S0["night"], S0["night"] + 1.4, S0["night"] + 2.4], [1, 1, .35, 3.2, 3.2, 2.0, 2.4, 2.2, 1.1])     # the tiny version must still be heard
    m = m * (.36 * lift * duck)[:, None]; tail = m[N:N + SR // 2] * np.linspace(1, 0, SR // 2)[:, None]; Y = X[:N] + m[:N]; Y[:SR // 2] += tail; Y[:SR // 2] += X[N:N + SR // 2]
    Y = filt(Y.T, 40, "high").T; Y = np.tanh(Y * 1.0); k = 200; Y[:k] *= np.linspace(0, 1, k)[:, None]; Y[-k:] *= np.linspace(1, 0, k)[:, None]
    return Y


if __name__ == "__main__":
    x = build(); wavfile.write(sys.argv[1], SR, (x / np.abs(x).max() * 32000).astype("int16")); e = [20 * np.log10(np.sqrt((x[int(i * SR / 2):int((i + 1) * SR / 2)] ** 2).mean()) + 1e-6) for i in range(int(TOTAL * 2))]
    for n, d in ORDER: print("%-7s" % n, " ".join("%4.0f" % v for v in e[int(S0[n] * 2):int((S0[n] + d) * 2)]))
