"""Sinematik hareket modülü. Her çekime kendiliğinden eklenir (CINE=0 kapatır).
- akış: gövde önce, kafa biraz önden, kollar arkadan gelir; pozdan önce ters yöne küçük hazırlık, sonra hafif taşma
- asılı duruş: poz tutulurken bile ağırlık bir ayaktan ötekine geçer, hiçbir kare donmaz
- omuz kamerası: karakteri gecikmeyle izler, hedefin çevresinde yay çizer, her kesmeye yavaşlayarak girer, elde tutulur gibi salınır"""
import math, random
import importlib, json, os
MATCH = {} if os.environ.get("NOMATCH") else json.load(open(os.path.join(os.path.dirname(os.path.realpath(__file__)), "match.json")))   # cutaudit.py yazar: kesmede göz aynı yerde kalsın
A_ = {"torso": (.30, .52), "head": (.27, .46), "larm": (.34, .42), "rarm": (.34, .42), "root.z": (.24, .5), "root.yaw": (.34, .62), "lleg": (.24, .6), "rleg": (.24, .6)}
LAG = dict(root=0.0, torso=0.0, head=-.045, larm=.045, rarm=.03, lleg=0.0, rleg=0.0)
SKIP = ("root.x", "root.y", "root.z", "root.ground", "root.pivot")


def noise(seed, n=3):
    r = random.Random(seed); return [(r.uniform(.7, 1.3) * f, r.uniform(0, 6.28), a) for f, a in zip((.23, .47, .9), (1, .55, .25))][:n]
def wave(N, t): return sum(a * math.sin(6.2832 * f * t + p) for f, p, a in N) / 1.5


def body(a, seated=False, calm=1.0):
    """Yumuşak yaylar + asılı duruş."""
    a.spring.update(A_); a.lag.update(LAG); k = .55 if seated else 1.0; N = {c: noise(a.name + c) for c in "rptnwyg"}
    if not seated: a.pivot_z = -3.0; a.key(0, {"root.pivot": 1})
    def fn(_, t):
        r, p, w = wave(N["r"], t), wave(N["p"], t), wave(N["w"], t); q = calm * k
        return {"torso.roll": 2.6 * q * r, "torso.pitch": 1.5 * q * p, "torso.twist": 3.0 * q * w, "head.tilt": -2.2 * q * wave(N["r"], t + .18), "head.turn": 3.2 * q * wave(N["t"], t), "head.nod": 1.6 * q * wave(N["n"], t), "larm.swing": 2.6 * q * wave(N["y"], t - .1), "rarm.swing": 2.6 * q * wave(N["g"], t - .1), "larm.raise": 1.3 * q * r, "rarm.raise": -1.3 * q * r}
    a.layer(fn)


def flow(a, s, P, tm, pose):
    """Poz dizisi: hazırlık -> hızlı geçiş -> hafif taşma -> oturma -> poz içinde süzülme."""
    prev = None; n = len(P)
    for i, (t, p, f) in enumerate(P):
        t = tm(s, t); q = pose(**p)
        if prev is None: a.key(0, q)
        else:
            dl = {c: q[c] - prev[c] for c in q}; big = min(1.0, max(abs(v) for v in dl.values()) / 60)
            pre = {c: prev[c] - .10 * dl[c] for c in q if c not in SKIP}; pre["root.squash"] = prev["root.squash"] - .055 * (.4 + .6 * big); pre["torso.pitch"] = prev["torso.pitch"] - .10 * dl["torso.pitch"] + 3 * big
            a.key(max(.01, t - .20), {c: v for c, v in cur.items() if c not in SKIP}); a.key(max(.02, t - .05), pre)
            ov = {c: q[c] + .05 * dl[c] for c in q if c not in SKIP}; ov["root.squash"] = q["root.squash"] + .05 * (.4 + .6 * big); a.key(t + .15, ov, "out"); a.key(t + .45, {c: v for c, v in q.items() if c not in SKIP})
        t1 = tm(s, P[i + 1][0]) if i + 1 < n else s.duration + .3; cur = dict(q)                # poz tutulurken derinleşir
        if t1 - t > .9: cur = {c: v * (1.06 if c[:4] in ("larm", "rarm", "tors") else 1.0) for c, v in q.items()}; i + 1 == n and a.key(t1, {c: v for c, v in cur.items() if c not in SKIP})
        if f: a.face(max(0, t - .02), f)
        prev = q


def talk(a, s, VO, who, amp=1.0):
    """Konuşurken: her kelimede baş, cümlenin vurgulu (uzun) kelimelerinde gövde ve el."""
    W = [(b - s.t0, e - s.t0, w) for L in VO if L["who"] == who for w, b, e in L["words"] if b < s.t0 + s.duration and e > s.t0]
    if not W: return
    r = random.Random(a.name + str(s.t0)); S = [(b, 1 if r.random() < .5 else -1) for b, e, w in W if e - b > .27 or len(w) > 5]
    hump = lambda u, d: math.sin(math.pi * u / d) ** 2 if 0 <= u < d else 0  # noqa: E731
    def fn(_, t):
        v = min(1, sum(hump(t - b + .04, .26) for b, e, w in W)); z = [(hump(t - b + .05, .48), q) for b, q in S]; g = min(1, sum(h for h, _ in z)); d = max(-1, min(1, sum(h * q for h, q in z)))
        return {"head.nod": amp * (-5 * v + 4 * g), "root.squash": .022 * amp * v, "torso.pitch": amp * (1.2 * v + 4.5 * g), "torso.roll": 2.6 * amp * d, "head.tilt": 4.5 * amp * d, "larm.swing": amp * 7 * g * (d > 0), "rarm.swing": amp * 7 * g * (d <= 0)}
    a.layer(fn)


def camera(Path, keys, lead=None, name="", arc=None, hand=1.0, follow=.22, settle=.09):
    """Path: anim.PathCamera. lead: izlenen oyuncu."""
    r = random.Random("c" + name); ang = arc if arc is not None else r.choice((-1, 1)) * r.uniform(3.0, 5.0); N = [noise(name + c) for c in "xyzr"]
    class Cine(Path):
        def _head(s, t):
            if lead is None: return 0.0, 0.0, 0.0
            p = lead.sample(max(0, t)); y = math.radians(p["root.yaw"]); sx, sy = -3.4 * math.sin(math.radians(p["torso.roll"])), 3.4 * math.sin(math.radians(p["torso.pitch"])); return p["root.x"] + sx * math.cos(y) - sy * math.sin(y), p["root.y"] + sx * math.sin(y) + sy * math.cos(y), p["root.z"]
        def sample(s, t):
            v = super().sample(t); P, T = list(v["pos"]), list(v["target"]); D = max(.3, s.keys[-1][0])
            if lead is not None:
                if not hasattr(s, "_h0"): s._h0 = s._head(0)
                h = [sum(s._head(t - .07 * i)[k] for i in range(1, 5)) / 4 - s._h0[k] for k in range(3)]; L = max(-1.0, min(1.0, h[0])), max(-1.0, min(1.0, h[1])), max(-.6, min(.6, h[2]))
                if s.keys[0][4:7] == s.keys[-1][4:7]: T = [T[k] + follow * L[k] for k in range(3)]; P = [P[k] + follow * .6 * L[k] for k in range(3)]
            a = math.radians(ang) * (min(1, t / D) - .5); dx, dy = P[0] - T[0], P[1] - T[1]; P[0], P[1] = T[0] + dx * math.cos(a) - dy * math.sin(a), T[1] + dx * math.sin(a) + dy * math.cos(a)
            e = settle * (1 - min(1, t / .55)) ** 3; P = [P[k] + (P[k] - T[k]) * e for k in range(3)]      # kesmeye yavaşlayarak girer
            d = math.dist(P, T) / 8; n = [wave(q, t * 1.25) for q in N]; T = [T[0] + .085 * hand * d * n[0], T[1], T[2] + .065 * hand * d * n[2]]; P[2] += .05 * hand * n[1]
            if name in MATCH and t < .7:                                              # önceki çekimde karakterin durduğu yerden açılır, kendi kadrajına süzülür
                u = t / .7; w = 1 - u * u * (3 - 2 * u); mx, my = MATCH[name]; F = [T[k] - P[k] for k in range(3)]; L = math.hypot(*F[:2]) or 1; G = math.dist(P, T) * 2 * math.tan(math.radians(v["fov"]) / 2)
                q = -mx * w * G; T = [T[0] + F[1] / L * q, T[1] - F[0] / L * q, T[2] + my * w * G * 9 / 16]
            return dict(v, pos=tuple(P), target=tuple(T), roll=v["roll"] + .55 * hand * n[3])
    return Cine(keys)
