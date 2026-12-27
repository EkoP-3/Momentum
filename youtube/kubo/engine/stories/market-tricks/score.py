"""Videonun özgün müziği (telifsiz, kodla üretilir). Her bölümün havası ayrı; müdür müziği yavaşlatınca müzik gerçekten yavaşlar.
python score.py <çıktı.wav>"""
import sys, wave
import numpy as np
import shots as X
R = 48000; rng = np.random.default_rng(7); N = int((X.TOTAL + 3) * R); L = np.zeros(N); Rr = np.zeros(N)
hz = lambda m: 440.0 * 2 ** ((m - 69) / 12.0)  # noqa: E731
T = lambda d: np.arange(int(d * R)) / R  # noqa: E731


def low(x, k): c = np.cumsum(np.concatenate([np.zeros(k), x, np.zeros(k)])); y = (c[k:] - c[:-k]) / k; return y[k // 2:k // 2 + x.size]
_C = {}
def memo(f):
    def g(*a):
        k = (f.__name__,) + a
        if k not in _C: _C[k] = f(*a)
        return _C[k]
    return g
def env(t, a, k): return np.clip(t / a, 0, 1) * np.exp(-t * k)


@memo
def bass(m, d): t = T(d); e = np.clip(t / .008, 0, 1) * np.exp(-t * 2.6) * np.clip((d - t) / .04, 0, 1); f = hz(m); return .55 * e * (np.sin(6.2832 * f * t) + .45 * np.sin(12.566 * f * t) * np.exp(-t * 4) + .16 * np.sin(18.85 * f * t) * np.exp(-t * 9))
@memo
def pizz(m, d):
    n = max(8, int(R / hz(m))); b = low(np.random.default_rng(m).uniform(-1, 1, n * 3), 5)[n:2 * n]; out = np.empty(int(.55 * R)); k = 0
    while k < out.size: q = min(n, out.size - k); out[k:k + q] = b[:q]; k += q; b = .485 * (b + np.roll(b, 1))
    t = T(.55)[:out.size]; return 1.1 * out * np.exp(-t * 5.5) * np.clip((.55 - t) / .05, 0, 1)
@memo
def marimba(m, d): t = T(.9); f = hz(m); return .42 * (np.sin(6.2832 * f * t) * env(t, .002, 6.5) + .28 * np.sin(6.2832 * 3.93 * f * t) * env(t, .001, 17) + .08 * np.sin(6.2832 * 9.2 * f * t) * env(t, .001, 40))
@memo
def vibes(m, d): D = max(1.0, d + .7); t = T(D); f = hz(m); return .30 * (np.sin(6.2832 * f * t) + .22 * np.sin(6.2832 * 4 * f * t) * np.exp(-t * 5)) * env(t, .004, 1.9) * (1 + .22 * np.sin(6.2832 * 5.2 * t)) * np.clip((D - t) / .2, 0, 1)
@memo
def rhodes(m, d): D = d + .35; t = T(D); f = hz(m); return .20 * np.sin(6.2832 * f * t + 1.1 * np.exp(-t * 5) * np.sin(6.2832 * f * t) + .35 * np.exp(-t * 14) * np.sin(6.2832 * 14 * f * t)) * env(t, .006, 1.5) * np.clip((D - t) / .3, 0, 1)
@memo
def flute(m, d): t = T(d + .06); f = hz(m) * (1 + .004 * np.sin(6.2832 * 5 * t) * np.clip(t * 4 - .8, 0, 1)); p = 6.2832 * np.cumsum(f) / R; return .20 * (np.sin(p) + .22 * np.sin(2 * p) + .06 * np.sin(3 * p)) * np.clip(t / .04, 0, 1) * np.clip((d + .06 - t) / .07, 0, 1)
@memo
def clav(m, d): t = T(.22); f = hz(m); return .16 * np.sign(np.sin(6.2832 * f * t)) * env(t, .002, 14) + .22 * np.sin(6.2832 * f * t) * env(t, .002, 12)
def noise(d, k, hp, s=0): t = T(d); x = np.random.default_rng(s).normal(size=t.size); x -= low(x, hp); return x * np.exp(-t * k)
KICK = (lambda t: .75 * np.sin(6.2832 * (52 * t + 60 * (1 - np.exp(-t * 34)) / 34)) * np.exp(-t * 13))(T(.32)); HAT = .085 * noise(.06, 75, 4); BRUSH = .10 * noise(.20, 20, 7, 2); SHK = .07 * noise(.09, 42, 5, 3) * np.clip(T(.09) / .02, 0, 1)
RIM = (lambda t: .28 * (np.sin(6.2832 * 820 * t) + .5 * np.sin(6.2832 * 1720 * t)) * np.exp(-t * 60))(T(.09)); CLAP = .22 * sum(np.pad(noise(.12, 32, 10, 5 + i), (int(.011 * i * R), int(.011 * (2 - i) * R))) for i in range(3)); TICK = (lambda t: .16 * np.sin(6.2832 * 2100 * t) * np.exp(-t * 130))(T(.05))


class Sec:
    def __init__(s, t0, t1, bpm, sw=0.0): s.t0, s.t1, s.b, s.sw = t0, t1, 60 / bpm, sw; n = int((t1 - t0 + 3) * R); s.l, s.r = np.zeros(n), np.zeros(n)
    def put(s, beat, x, g=1.0, pan=0.0):
        q = beat % 1; beat = beat + (s.sw if abs(q - .5) < .01 else 0); t = beat * s.b
        if t >= s.t1 - s.t0 - .02 or t < 0: return
        i = int((t + abs(rng.normal(0, .0035))) * R); g *= 1 + rng.normal(0, .05); m = min(x.size, s.l.size - i); s.l[i:i + m] += g * (1 - max(0, pan)) * x[:m]; s.r[i:i + m] += g * (1 + min(0, pan)) * x[:m]
    def bars(s, n=4): return int(np.ceil((s.t1 - s.t0) / s.b / n))
    def mix(s, fi=.02, fo=.10, v=1.0):
        n = s.l.size; e = np.ones(n); a, z = int(fi * R), int((s.t1 - s.t0) * R); e[:a] = np.linspace(0, 1, a); f = int(fo * R); e[z - f // 2:z - f // 2 + f] = np.linspace(1, 0, f); e[z - f // 2 + f:] = 0; i = int(s.t0 * R); m = min(n, N - i); L[i:i + m] += v * (s.l * e)[:m]; Rr[i:i + m] += v * (s.r * e)[:m]


# akorlar: (kök, sesler)
def ch(r, q): return r, {"M": (0, 4, 7), "m": (0, 3, 7), "M7": (0, 4, 7, 11), "m7": (0, 3, 7, 10), "7": (0, 4, 7, 10), "6": (0, 4, 7, 9), "o": (0, 3, 6, 9), "9": (0, 4, 10, 14), "m9": (0, 3, 10, 14)}[q]
def voic(c, lo=57): r, q = c; o = [r + i for i in q]; return tuple(sorted((n - lo) % 12 + lo for n in o))
RH = [[(0, .5), (.5, .5), (1, 1), (2.5, .5), (3, 1)], [(0, 1), (1.5, .5), (2, .5), (2.5, .5), (3, 1)], [(.5, .5), (1, .5), (1.5, 1), (3, .5), (3.5, .5)], [(0, 1.5), (2, .5), (2.5, 1.5)]]


def tune(s, prog, inst, scale, seed, lo=69, g=.5, pan=.15, beats=4, rest=(3, 7), every=1, start=0):
    """Eight-bar melody A A' B A'; leaves holes so the voice has air."""
    r = np.random.default_rng(seed); pat = [r.integers(len(RH)) for _ in range(4)]; steps = [n for n in range(lo - 3, lo + 17) if n % 12 in scale]; mem = {}
    for b in range(start, s.bars(beats)):
        k = b % 8
        if k in rest or b % every: continue
        c = prog[b % len(prog)]; form = [0, 1, 0, 2, 3, 1, 0, 2][k]
        if form not in mem: mem[form] = [r.integers(-1, 2) for _ in range(8)]
        tones = [n for n in steps if (n - c[0]) % 12 in [q % 12 for q in c[1]]] or steps; p = min(tones, key=lambda n: abs(n - (lo + 5 + form)))
        for j, (o, d) in enumerate(RH[pat[form % 4]]):
            if o >= beats: break
            if o % 1 == 0 and j: p = min(tones, key=lambda n: abs(n - p - 2 * mem[form][j]))
            elif j: i = min(range(len(steps)), key=lambda z: abs(steps[z] - p)) + (mem[form][j] or 1); p = steps[max(0, min(len(steps) - 1, i))]
            s.put(b * beats + o, inst(p, round(d * s.b, 3)), g, pan)


MAJ = lambda k: [(k + i) % 12 for i in (0, 2, 4, 7, 9)]  # noqa: E731
MIN = lambda k: [(k + i) % 12 for i in (0, 2, 3, 5, 7, 10)]  # noqa: E731


def sneak(t0, t1, bpm=100, k=48, seed=1, lead=pizz, dens=1, v=1.0):
    s = Sec(t0, t1, bpm, .10); P = [ch(k, "m"), ch(k, "m"), ch(k + 8, "7"), ch(k + 7, "7")]
    for b in range(s.bars()):
        c = P[b % 4]; w = [c[0], c[0] + c[1][1], c[0] + 7, c[0] + (10 if b % 2 else 12)]
        for i in range(4): s.put(4 * b + i, bass(w[i] - 12, round(s.b * .8, 3)), .62); s.put(4 * b + i, TICK if i % 2 else HAT, .9, -.2)
        for o in (1.5, 3.5): [s.put(4 * b + o, pizz(n, .5), .30, .25) for n in voic(c, 60)]
        if dens > 1: s.put(4 * b + 1, RIM, .5, -.3); s.put(4 * b + 3, RIM, .5, -.3); s.put(4 * b, KICK, .5)
    tune(s, P, lead, MIN(k), seed, 67, .55); s.mix(v=v)


def bossa(t0, t1, bpm=120, k=53, seed=2, lead=vibes, v=1.0):
    s = Sec(t0, t1, bpm); P = [ch(k, "M7"), ch(k + 9, "m7"), ch(k + 2, "m7"), ch(k + 7, "7")]
    for b in range(s.bars()):
        c = P[b % 4]; r = c[0] - 12 if c[0] > 52 else c[0]; [s.put(4 * b + o, bass(n - 0, round(d * s.b, 3)), .55) for o, n, d in ((0, r, 1.4), (1.5, r + 7 - 12, .5), (2, r + 7 - 12, 1.4), (3.5, r, .5))]
        for o in ((0, 1.5, 3) if b % 2 == 0 else (.5, 2, 3.5)): [s.put(4 * b + o, rhodes(n, round(.7 * s.b, 3)), .42, -.2) for n in voic(c, 58)]
        for i in range(8): s.put(4 * b + i / 2, SHK, .9 if i % 2 else 1.3, .3)
        for o in ((0, 1.5, 3) if b % 2 == 0 else (1, 2.5)): s.put(4 * b + o, RIM, .5, -.35)
        s.put(4 * b, KICK, .4); s.put(4 * b + 2, KICK, .35)
    tune(s, P, lead, MAJ(k), seed, 72, .5); s.mix(v=v)


def stroll(t0, t1, bpm=104, k=55, seed=3, lead=marimba, v=1.0, clap=False):
    s = Sec(t0, t1, bpm, .14); P = [ch(k, "6"), ch(k + 9, "m7"), ch(k + 5, "6"), ch(k + 7, "7")]
    for b in range(s.bars()):
        c = P[b % 4]; r = (c[0] - 40) % 12 + 40 - 4
        s.put(4 * b, bass(r, round(s.b * .7, 3)), .62); s.put(4 * b + 2, bass(r + 7 if r < 43 else r - 5, round(s.b * .7, 3)), .55); s.put(4 * b, KICK, .5); s.put(4 * b + 2, KICK, .4)
        for i in (1, 3): [s.put(4 * b + i, pizz(n, .5), .34, .2) for n in voic(c, 62)]; s.put(4 * b + i, CLAP if clap else BRUSH, .55 if clap else .9, -.15)
        for i in range(8): s.put(4 * b + i / 2, HAT, .5, .35)
    tune(s, P, lead, MAJ(k), seed, 71, .6); s.mix(v=v)


def cha(t0, t1, bpm=116, k=57, seed=4, v=1.0):
    s = Sec(t0, t1, bpm); P = [ch(k, "m7"), ch(k + 5, "7"), ch(k, "m7"), ch(k + 7, "7")]
    for b in range(s.bars()):
        c = P[b % 4]; r = c[0] - 24 if c[0] > 57 else c[0] - 12; [s.put(4 * b + o, bass(n, .3), .6) for o, n in ((0, r), (1.5, r + 7), (2.5, r + 7), (3, r + 12))]
        for o in (.5, 1.5, 2.5, 3.5): [s.put(4 * b + o, clav(n, .2), .34, .25) for n in voic(c, 60)]
        for o in (2, 2.5, 3): s.put(4 * b + o, RIM, .45, -.3)
        for i in range(8): s.put(4 * b + i / 2, SHK, 1.1, .3)
        s.put(4 * b, KICK, .5)
    tune(s, P, flute, MIN(k), seed, 72, .55); s.mix(v=v)


def waltz(t0, t1, bpm=126, k=50, seed=5, lead=vibes, v=1.0, soft=False):
    s = Sec(t0, t1, bpm); P = [ch(k, "M7"), ch(k + 11, "m7"), ch(k + 4, "m7"), ch(k + 9, "7"), ch(k + 7, "M7"), ch(k + 2, "m7"), ch(k + 9, "7"), ch(k + 9, "7")]
    for b in range(s.bars(3)):
        c = P[b % 8]; r = (c[0] - 38) % 12 + 38; s.put(3 * b, bass(r, round(s.b * 1.6, 3)), .55)
        for i in (1, 2): [s.put(3 * b + i, (rhodes if soft else pizz)(n, round(.5 * s.b, 3)), .34 if soft else .28, .2) for n in voic(c, 59)]; s.put(3 * b + i, BRUSH, .0 if soft else .6, -.2)
    r = np.random.default_rng(seed); sc = MAJ(k)
    for b in range(s.bars(3)):
        if b % 8 in (3, 7): continue
        c = P[b % 8]; q = [n for n in range(72, 88) if (n - c[0]) % 12 in [i % 12 for i in c[1]]]; [s.put(3 * b + o, lead(int(q[(i * 2 + b) % len(q)]), round(d * s.b, 3)), .5, .1) for i, (o, d) in enumerate([[(0, 2), (2, 1)], [(0, 1), (1, 1), (2, 1)], [(0, 2.8)], [(0, 1.5), (1.5, .5), (2, 1)]][r.integers(4) if b % 2 else 0])]
    s.mix(v=v, fo=.25)


def tense(t0, t1, bpm=96, k=45, v=1.0):
    s = Sec(t0, t1, bpm)
    for b in range(s.bars()):
        for i in range(8): s.put(4 * b + i / 2, TICK, 1.0 if i % 2 == 0 else .55, .3 if i % 2 else -.3)
        s.put(4 * b, bass(k - 12 + (0, 0, 1, -1)[b % 4], round(1.4 * s.b, 3)), .7); s.put(4 * b + 2.5, bass(k - 12, .3), .45); s.put(4 * b, KICK, .5); s.put(4 * b + 2.5, KICK, .3)
        if b % 2: [s.put(4 * b + o, pizz(n, .5), .4, .1) for o, n in ((1, k + 15), (1.5, k + 18), (2, k + 15), (3, k + 14))]
        else: [s.put(4 * b, vibes(n, 1.6), .22, -.2) for n in (k + 12, k + 15, k + 18)]
    s.mix(v=v)


def sad(t0, t1, bpm=66, k=57, v=1.0):
    s = Sec(t0, t1, bpm); P = [ch(k, "m9"), ch(k + 8, "M7"), ch(k + 3, "M7"), ch(k + 7, "7")]; m = [(0, 76, 1.5), (1.5, 74, .5), (2, 72, 2), (4, 71, 1.5), (5.5, 72, .5), (6, 67, 2), (8, 74, 1.5), (9.5, 72, .5), (10, 71, 2), (12, 68, 3)]
    for b in range(s.bars()):
        c = P[b % 4]; s.put(4 * b, bass(c[0] - 12 if c[0] < 62 else c[0] - 24, round(3.4 * s.b, 3)), .4); [s.put(4 * b + i * .5, rhodes(n, round(3 * s.b, 3)), .55, -.15 + .1 * i) for i, n in enumerate(voic(c, 57))]
        for o, n, d in m:
            if int(o // 4) == b % 4: s.put(4 * b + o % 4, rhodes(n + (0 if b < 4 else 0), round(d * s.b, 3)), .75, .1)
    s.mix(v=v, fi=.4, fo=.5)


def groove(t0, t1, bpm=112, k=50, seed=9, v=1.0, slow=None):
    """Rematch. slow = (a, b, c, d): speed falls from a to b and comes back from c to d."""
    sp = lambda t: 1.0 if not slow else np.interp(t, slow, [1, .58, .58, 1])  # noqa: E731
    n = int((t1 - t0) * R); pos = np.cumsum(sp(t0 + np.arange(n) / R)) / R; s = Sec(0, float(pos[-1]) + .1, bpm); P = [ch(k, "m7"), ch(k, "m7"), ch(k + 5, "9"), ch(k + 5, "9")]
    for b in range(s.bars()):
        c = P[b % 4]; r = c[0] - 12 if c[0] > 47 else c[0]; [s.put(4 * b + o, bass(r + i, .24), .66) for o, i in ((0, 0), (.75, 0), (1.5, 10), (2.5, 7), (3, 10), (3.5, 12))]
        for o in (.5, 1.75, 2.5, 3.25): [s.put(4 * b + o, clav(q, .2), .32, .25) for q in voic(c, 60)]
        for o in (0, 1.75, 2.5): s.put(4 * b + o, KICK, .8)
        for o in (1, 3): s.put(4 * b + o, CLAP, .75, -.1)
        for i in range(8): s.put(4 * b + i / 2, HAT, 1.0 if i % 2 else .6, .3)
    tune(s, P, marimba, MIN(k), seed, 74, .5); g = np.arange(s.l.size) / R; e = np.ones(n); f = int(.12 * R); e[:480] = np.linspace(0, 1, 480); e[-f:] = np.linspace(1, 0, f); i = int(t0 * R); L[i:i + n] += v * e * np.interp(pos, g, s.l); Rr[i:i + n] += v * e * np.interp(pos, g, s.r)


def button(t, k=53):
    """Closing hit."""
    s = Sec(t, t + 4, 120)
    for o, q in ((0, (0, 4, 7, 9)), (.5, (2, 5, 9, 12)), (1, (4, 7, 11, 14)), (2, (0, 4, 7, 12, 16))): [s.put(o, f(k + 12 + n, .3 if o < 2 else 1.6), .55, .1) for n in q for f in (vibes, pizz)]
    s.put(2, KICK, 1.0); s.put(2, bass(k - 12, 1.8), .8); s.mix(fo=.6)


def room(x, seed):
    """Small bright room: a few seconds of soft noise tail by FFT."""
    n = int(1.1 * R); t = np.arange(n) / R; h = np.random.default_rng(seed).normal(size=n) * np.exp(-t * 6.5) * np.clip(t / .012, 0, 1); h = low(h, 5); h /= np.sqrt((h ** 2).sum()); m = 1 << int(np.ceil(np.log2(x.size + n))); return np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(h, m), m)[:x.size]


def build():
    S = X.start; a = X.at
    sneak(.05, S("d_rewind"), 100, 48, 1); sneak(S("d_rewind") + .35, S("e_enter") - .1, 124, 50, 11, dens=2); bossa(S("e_enter"), S("n_aisle"), 122, 53, 2)
    stroll(S("n_aisle"), S("n_toss"), 104, 55, 3); stroll(S("n_toss") + .1, S("d_estate"), 112, 58, 13, vibes); sneak(S("d_estate"), S("l_glow") - .05, 104, 52, 14, marimba, 2)
    cha(S("l_glow") + .7, S("d_gone"), 116, 57, 4); sneak(S("d_gone"), S("s_duck"), 96, 45, 15); stroll(S("s_duck"), S("s_turn") + .9, 124, 60, 6, vibes)
    sneak(S("d_diet"), S("m_far") - .1, 106, 49, 7, marimba, 2); waltz(S("m_far"), S("c_queue"), 132, 50, 5); tense(S("c_queue"), S("c_total"), 96); tense(S("c_total") + 1.9, S("r_curb") - .4, 84, 44, .8)
    sad(S("r_curb") + .3, S("d_rules")); stroll(S("d_rules"), S("R_again") - .1, 100, 50, 8, pizz, clap=True)
    groove(S("R_again"), S("R_total") - .05, slow=(a(70, "slowed"), a(70, "slowed") + 1.3, S("R_walk") + 2.6, S("R_walk") + 3.7)); bossa(S("R_total") + .9, S("z_won"), 116, 55, 12)
    stroll(S("z_won"), a(86, "last") - .5, 132, 57, 16, marimba, 1.1, True); sneak(a(86, "last"), S("d_aus"), 92, 47, 17); stroll(S("d_aus"), S("d_reinv") + 3.4, 106, 53, 18, vibes); sneak(S("d_reinv") + 3.5, S("z_paying"), 96, 53, 19)
    waltz(S("z_paying"), S("o_cake") - .1, 96, 55, 20, vibes, 1.0, True); waltz(S("o_cake"), a(94, "limit") - .05, 138, 55, 21); button(a(94, "eight") + .55)
    bossa(a(94, "eight") + 3.0, X.TOTAL + 1.5, 116, 53, 22)      # bitiş ekranının altında çalar, sonda kısılır


if __name__ == "__main__":
    build(); w = .16; l, r = L + w * room(L, 1), Rr + w * room(Rr, 2); y = np.stack([l, r], 1); y /= np.percentile(np.abs(y), 99.95); y = np.tanh(y * .9) * .8
    e = int(X.TOTAL * R); q = int(1.8 * R); y[e - q:e] *= np.linspace(1, 0, q)[:, None] ** 1.4; y[e:] = 0
    f = wave.open(sys.argv[1], "w"); f.setnchannels(2); f.setsampwidth(2); f.setframerate(R); f.writeframes((y * 32767).astype("<i2").tobytes()); f.close(); print("müzik", y.shape[0] / R)
