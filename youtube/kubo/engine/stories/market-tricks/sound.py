"""Efektler ve ses miksi: anlatım + müzik (konuşurken kısılır) + az sayıda efekt.
python sound.py <score.wav> <çıktı.wav>"""
import json, os, subprocess, sys, wave
import numpy as np
import shots as X
from transitions import TR
R = 48000; HERE = os.path.dirname(os.path.realpath(__file__)); K = os.path.realpath(HERE + "/../../../stories"); E = os.path.expanduser("~/town-story-engine/assets/sfx/"); rng = np.random.default_rng(3); N = int(X.TOTAL * R); mix = np.zeros((N + 6 * R, 2)); at, S = X.at, X.start
T = lambda d: np.arange(int(d * R)) / R  # noqa: E731


def load(f):
    p = f if "/" in f else E + f + ".wav"; p = p if os.path.exists(p) else K + "/" + f; return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", "2", "-ar", str(R), "-"], capture_output=True, check=True).stdout, "f4").reshape(-1, 2).astype(float)
def low(x, k): c = np.cumsum(np.concatenate([np.zeros(k), x, np.zeros(k)])); y = (c[k:] - c[:-k]) / k; return y[k // 2:k // 2 + x.size]
def nz(d): return rng.normal(size=int(d * R))
def st(x): return np.stack([x, x], 1) if x.ndim == 1 else x
def norm(x, p=.8): return x / max(1e-9, np.abs(x).max()) * p


def swish(d, up=True, bright=9):
    """Air: noise whose brightness rises and falls."""
    t = T(d); x = nz(d)[:t.size]; a, b = low(x, bright) - low(x, 60), low(x, 40) - low(x, 220); u = t / d; e = np.sin(np.pi * u ** (1.3 if up else .75)) ** 2; m = np.sin(np.pi * u); return norm(st((a * m + 1.6 * b * (1 - m)) * e) * np.stack([1.15 - u * .5, .65 + u * .5], 1))
def paper(d=.55): t = T(d); x = nz(d)[:t.size]; x -= low(x, 8); g = low(np.abs(nz(d)[:t.size]) ** 3, 500); return norm(st(x * (.3 + g / g.max()) * np.clip(t / .1, 0, 1) * np.exp(-((t - d * .55) / (d * .26)) ** 2)))
def cartroll(d):
    t = T(d); x = np.zeros(t.size); e = np.sin(np.pi * t / d) ** 1.5
    for i in range(int(d * 34)): j = rng.integers(0, max(1, t.size - 3000)); q = T(.055); f = rng.uniform(2100, 5200); x[j:j + q.size] += rng.uniform(.2, 1) * np.sin(6.283 * f * q) * np.exp(-q * 85)
    return norm(st((x + .8 * low(nz(d)[:t.size], 30) * 3) * e), .8)
def printer(d):
    t = T(d); x = np.zeros(t.size); q = T(.022)
    for i in range(int(d / .034)): j = int(i * .034 * R); x[j:j + q.size] += (np.sign(np.sin(6.283 * (620 + 90 * (i % 3)) * q)) * .5 + nz(.022)[:q.size] * .5)[:max(0, x.size - j)] * np.exp(-q * 110)
    return norm(st(low(x, 3) * np.clip((d - t) / .08, 0, 1)), .7)
def chime(): return norm(st(sum(np.pad(np.sin(6.283 * f * T(1.0)) * np.exp(-T(1.0) * 4.2) + .3 * np.sin(12.566 * f * T(1.0)) * np.exp(-T(1.0) * 8), (int(o * R), int((.32 - o) * R))) for f, o in ((784, 0), (622, .30)))), .6)
def slide(d): t = T(d); return norm(st(low(nz(d)[:t.size], 24) * np.sin(np.pi * t / d) + .25 * np.sin(6.283 * 62 * t) * np.sin(np.pi * t / d)), .6)
def coin(): t = T(.7); return norm(st(sum(a * np.sin(6.283 * f * t) * np.exp(-t * k) for f, a, k in ((3950, 1, 9), (5320, .7, 12), (7480, .4, 17), (2630, .3, 8)))), .5)
def blip(f=880, d=.09, g=0): t = T(d); return norm(st(np.sin(6.283 * (f * t + g * t * t)) * np.clip(t / .004, 0, 1) * np.exp(-t * 26)), .5)
def ding(): t = T(1.1); return norm(st((np.sin(6.283 * 1568 * t) + .5 * np.sin(6.283 * 3136 * t) * np.exp(-t * 5)) * np.exp(-t * 4.5)), .5)
def register():
    a = norm(load("metal_1") if os.path.exists(E + "metal_1.wav") else slide(.2), .5); d = ding(); o = np.zeros((int(1.5 * R), 2)); o[:min(len(a), len(o))] += a[:len(o)]; i = int(.09 * R); o[i:i + len(d)] += d; return norm(o, .7)
def boing(): t = T(.5); return norm(st(np.sin(6.283 * (190 * t + 34 * np.sin(6.283 * 7 * t) * np.exp(-t * 5) / 6)) * np.exp(-t * 6)), .5)
def thud(): t = T(.4); return norm(st(np.sin(6.283 * (46 * t + 3.2 * (1 - np.exp(-t * 30)))) * np.exp(-t * 9) + .2 * low(nz(.4)[:t.size], 20) * np.exp(-t * 40)), .9)
def buzz(): t = T(.42); return norm(st(low(np.sign(np.sin(6.283 * 155 * t)) + np.sign(np.sin(6.283 * 157 * t)), 14) * np.clip(t / .01, 0, 1) * np.clip((.42 - t) / .05, 0, 1)), .45)
def tapestop(): t = T(1.1); f = 520 * np.exp(-t * 2.4) + 40; return norm(st((np.sin(6.283 * np.cumsum(f) / R) + .4 * np.sin(12.566 * np.cumsum(f) / R)) * np.clip((1.1 - t) / .3, 0, 1)), .4)
def flap(): t = T(1.5); return norm(st(low(nz(1.5)[:t.size], 18) * np.clip(np.sin(6.283 * 7 * t), 0, 1) ** 2 * np.exp(-t * 1.4)), .5)
def carry(): return norm(st(swish(.35)[:, 0]), .3)


CUES = []
def cue(t, x, g=.5): CUES.append((t, load(x) if isinstance(x, str) else x, g))


def cues():
    seen = {}
    for n, (kd, d, k) in TR.items():
        c0 = S(n); a = c0 - d * k.get("pre", .5); v = 1.0
        if kd in ("flip", "page"): cue(a + d * .08, paper(d * .95), .34)
        elif kd == "slide": cue(a, paper(d), .28)
        elif kd in ("whip", "push"): cue(a - .04, swish(d + .12, bright=7 if kd == "whip" else 14), .34 if kd == "whip" else .20)
        elif kd == "strip": cue(a, printer(d), .20)
        elif kd == "match": cue(a - .05, swish(d + .1, True, 16), .26)
        elif kd == "iris": cue(a, swish(d, True, 22), .22)
        elif kd == "wipe": cue(a, cartroll(d) if k["ob"] == "cart" else swish(d, True, 14), .34 if k["ob"] == "cart" else .32)
        elif kd == "hinge": cue(c0 - .12, "door_close_1" if os.path.exists(E + "door_close_1.wav") else "door_close", .40); cue(a, swish(d * .5, True, 30), .16)
        elif kd == "doors": cue(a + .02, chime(), .24); cue(a, slide(d * .45), .26); cue(a + d * .52, slide(d * .45), .26)
    # hikâye anları (aynı anda tek ana efekt)
    for n, o, d in (("d_t1", .14, .26), ("d_t2", .08, .26), ("d_t3", .12, .26)): cue(S(n) + o, paper(d), .30)              # kalem
    cue(S("o_sub") + 3.08, thud(), .34); cue(S("o_sub") + 3.14, ding(), .30); cue(S("o_sub") + 3.45, boing(), .16)      # düğmeye basış
    cue(at(0, "twelve") - .02, register(), .34)
    for w in ("flour", "sugar", "eggs", "butter", "milk"): cue(at(2, w) - .03, blip(620 + 90 * ["flour", "sugar", "eggs", "butter", "milk"].index(w)), .16)
    cue(at(4, "two"), blip(1150), .18); cue(at(11, "bigger"), boing(), .20); cue(at(11, "real") - .10, "garbo/audio/stamp.wav", .42)
    cue(at(14, "tiny") + .12, "hit_soft_light_1" if os.path.exists(E + "hit_soft_light_1.wav") else thud(), .34); cue(at(16, "missing"), coin(), .22); cue(at(17, "quarter") - .25, coin(), .26); cue(at(17, "penny"), coin(), .16)
    cue(at(24, "view") + .1 if True else 0, boing(), .10); cue(at(30, "eight"), ding(), .16); cue(at(31, "only") - .25, buzz(), .22); cue(at(34, "go") - .2, ding(), .24); cue(at(36, "twenty"), flap(), .26)
    cue(at(38, "sideways") - .05, "dance-plague/audio/scratch.wav", .34); cue(at(39, "diet"), swish(.4, False), .2); cue(at(41, "unit"), ding(), .16)
    cue(at(52, "seventeen"), blip(420, .2, -300), .18); cue(at(54, "please") + .3, register(), .30); cue(S("r_ring") + .15, "petrov/audio/ring.wav", .16); cue(at(65, "two") - .1, thud(), .42)
    cue(at(70, "slowed") + .1, tapestop(), .20); cue(at(72, "wasnt"), buzz(), .13); cue(at(72, "knew"), ding(), .20); cue(at(73, "eggs") - .4, boing(), .16); cue(at(79, "sixteen") - .3, register(), .30); cue(at(86, "last") - .25, thud(), .36)
    cue(at(88, "putting") + .5, coin(), .20); cue(at(90, "pocket"), coin(), .18); cue(at(94, "limit") - .1, thud(), .30)


def main(score, out):
    global mix
    vo = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", K + "/market-tricks/audio/vo.flac", "-f", "f32le", "-ac", "1", "-ar", str(R), "-"], capture_output=True, check=True).stdout, "f4").astype(float); vo = np.pad(vo, (0, max(0, mix.shape[0] - vo.size)))[:mix.shape[0]]
    act = np.abs(vo) > .02; vo *= .13 / np.sqrt((vo[act] ** 2).mean()); mus = load(os.path.abspath(score)); mus = np.pad(mus, ((0, max(0, mix.shape[0] - len(mus))), (0, 0)))[:mix.shape[0]]
    e = low(np.abs(vo), int(.05 * R)); e = np.clip(e / .035, 0, 1); a = np.exp(-1 / (R / 200 * .06)); b = np.exp(-1 / (R / 200 * .45)); q = e[::200].copy(); y = 0.0
    for i, v in enumerate(q): y = v + (y - v) * (a if v > y else b); q[i] = y
    d = np.interp(np.arange(mix.shape[0]), np.arange(q.size) * 200, q); mrms = np.sqrt((mus ** 2).mean()); g = .062 / mrms * (1 - .56 * d); mix += mus * g[:, None]
    cues()
    for t, x, v in CUES: i = int(t * R); x = x[-i:] if i < 0 else x; i = max(0, i); m = min(len(x), len(mix) - i); mix[i:i + m] += v * x[:m] * (1 - .25 * d[i:i + m])[:, None]
    mix += vo[:, None]; mix = mix[:N]; f = int(.6 * R); mix[-f:] *= np.linspace(1, 0, f)[:, None]; w = wave.open(out + ".raw.wav", "w"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(mix, -1, 1) * 32767).astype("<i2").tobytes()); w.close()
    j = subprocess.run(["ffmpeg", "-hide_banner", "-i", out + ".raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr; j = json.loads(j[j.rindex("{"):])
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", out + ".raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true" % (j["input_i"], j["input_tp"], j["input_lra"], j["input_thresh"], j["target_offset"]), "-ar", str(R), out]); os.remove(out + ".raw.wav"); print("efekt", len(CUES), "giriş", j["input_i"], "LUFS")


if __name__ == "__main__": main(*sys.argv[1:3])
