"""Bölümün özgün müziği (telifsiz, kodla üretilir): 124 BPM ortaçağ halk dansı; hikâyeyle birlikte durur, hızlanır, susar.
python score.py  ->  audio/score.m4a, audio/*.wav (efektler)"""
import json, os, subprocess, wave
import numpy as np
H_ = os.path.dirname(os.path.abspath(__file__)); A, R = os.path.join(H_, "audio"), 48000
WORDS = json.load(open(os.path.join(H_, "words.json"))); END = 79.6
key = lambda s: "".join(c for c in s.lower() if c.isalnum())  # noqa: E731
at = lambda w, n=1: [x[1] for x in WORDS if key(x[0]) == w][n - 1]  # noqa: E731
rng = np.random.default_rng(4); N = int(END * R); B = 60 / 124.0
T = lambda d: np.arange(int(d * R)) / R  # noqa: E731
low = lambda x, k: np.convolve(x, np.ones(k) / k, "same")  # noqa: E731
hz = lambda m: 440.0 * 2 ** ((m - 69) / 12.0)  # noqa: E731


def save(n, x):
    x = np.clip(x / max(1e-6, np.abs(x).max()) * 0.85, -1, 1)
    w = wave.open(os.path.join(A, n + ".wav"), "w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R)
    w.writeframes((x * 32767).astype("<i2").tobytes()); w.close()


def boomd(v=1.0, f=78):
    t = T(0.42); return v * (np.sin(2 * np.pi * (f * t + 26 * (1 - np.exp(-t * 28)) / 28 * 3)) * np.exp(-t * 11) + 0.35 * low(rng.normal(size=t.size), 14) * np.exp(-t * 60))
def tak(v=1.0):
    t = T(0.16); return v * (0.7 * np.sin(2 * np.pi * 310 * t) * np.exp(-t * 38) + 0.5 * low(rng.normal(size=t.size), 5) * np.exp(-t * 55))
def tamb(v=1.0):
    t = T(0.14); x = rng.normal(size=t.size); x -= low(x, 6); return v * 0.35 * x * np.exp(-t * 34)
def pipe(m, d, v=1.0):
    t = T(d); f = hz(m) * (1 + 0.005 * np.sin(2 * np.pi * 5.4 * t) * np.clip(t * 5 - 0.6, 0, 1))
    p = 2 * np.pi * np.cumsum(f) / R; e = np.clip(t / 0.018, 0, 1) * np.clip((d - t) / 0.03, 0, 1)
    return v * 0.3 * e * (np.sin(p) + 0.32 * np.sin(2 * p) + 0.14 * np.sin(3 * p) + 0.05 * low(rng.normal(size=t.size), 4) * (1 + 3 * np.exp(-t * 40)))
def lute(m, d=0.6, v=1.0):
    n = int(R / hz(m)); buf = low(rng.uniform(-1, 1, n), 3); out = np.empty(int(d * R)); k = 0
    while k < out.size:
        q = min(n, out.size - k); out[k:k + q] = buf[:q]; k += q; buf = 0.496 * (buf + np.roll(buf, 1))
    return v * 0.55 * out * np.clip((d - T(d)[:out.size]) / 0.05, 0, 1)
def drone(d, notes, v=1.0, cut=26):
    t = T(d); x = sum(((hz(m) * t * q) % 1.0) * 2 - 1 for m in notes for q in (1.0, 1.004)); x = low(low(x, cut), cut // 2)
    return v * 0.1 * x * np.clip(t / 0.12, 0, 1) * np.clip((d - t) / 0.12, 0, 1) * (0.85 + 0.15 * np.sin(2 * np.pi * t / (B / 2)))
def pad(d, notes, v=1.0):
    t = T(d); x = sum(np.sin(2 * np.pi * hz(m) * q * t + m) * a for m in notes for q, a in ((1, 1), (1.003, .8), (2, .3), (3, .12)))
    return v * 0.07 * x * np.clip(t / 0.35, 0, 1) * np.clip((d - t) / 0.35, 0, 1)
def bell(m, v=1.0):
    t = T(2.4); return v * 0.25 * sum(a * np.sin(2 * np.pi * hz(m) * q * t) * np.exp(-t * k) for q, a, k in ((0.5, .5, 1.2), (1, 1, 1.6), (1.19, .5, 2.2), (2.0, .5, 3), (2.74, .3, 4.5)))


mus = np.zeros(N + R * 4)
def put(t, x, g=1.0):
    i = int(t * R)
    if i < 0: x, i = x[-i:], 0
    mus[i:i + x.size] += g * x[:max(0, mus.size - i)]
def cut(t0, t1, fade=0.012):                                   # sert susma
    a, b, f = int(t0 * R), int(t1 * R), int(fade * R)
    mus[a:a + f] *= np.linspace(1, 0, f); mus[a + f:b] = 0


# re dorian ezgi: (nota, sekizlik sayısı), 4 ölçü
TUNE = [(74, 1), (76, 1), (77, 1), (74, 1), (81, 2), (79, 1), (77, 1), (76, 1), (77, 1), (79, 1), (76, 1), (72, 2), (76, 2),
        (74, 1), (76, 1), (77, 1), (79, 1), (81, 1), (83, 1), (84, 1), (81, 1), (79, 1), (77, 1), (76, 1), (72, 1), (74, 3), (69, 1)]
def tune(t0, t1, b=B, v=1.0, inst=pipe, tr=0, start=0):
    t, k = t0, start
    while t < t1 - 0.05:
        m, q = TUNE[k % len(TUNE)]; d = q * b / 2
        put(t, inst(m + tr, min(d * 0.94, t1 - t) if inst is pipe else 0.5, v)); t += d; k += 1
def drums(t0, t1, b=B, v=1.0, busy=1):
    k = 0
    while t0 + k * b / 4 < t1 - 0.02:
        t, s = t0 + k * b / 4, k % 16
        if s in (0, 6, 8) or (busy > 1 and s in (3, 11, 14)): put(t, boomd(v))
        if s in (4, 12) or (busy and s in (10, 15)): put(t, tak(0.8 * v))
        if k % 2 == 0 and busy: put(t, tamb((1.0 if k % 4 == 2 else 0.6) * v))
        k += 1
def heart(t0, t1, v=1.0, p=0.62):
    t = t0
    while t < t1: put(t, boomd(v, 52)); put(t + 0.17, boomd(0.6 * v, 48)); t += p
def full(t0, t1, b=B, v=1.0, busy=1, start=0):
    drums(t0, t1, b, v, busy); tune(t0, t1, b, 0.85 * v, pipe, 0, start); tune(t0, t1, b, 0.5 * v, lute, -12, start); put(t0, drone(t1 - t0, (38, 45, 50), 0.9 * v))


t_nomus, t_dan, t_hil, t_shoe, t_week = at("no"), at("danced"), at("we"), at("her"), at("one", 3)
t_grab, t_city, t_more, t_wish, t_built = at("he"), at("so"), at("more", 2), at("i", 1), at("they", 2)
t_play, t_fast, t_look = at("played") - 0.12, at("faster"), at("then")
full(0, t_nomus - 0.06)
tune(t_dan, t_hil + 1.7, v=0.8); drums(t_dan, t_hil + 1.7, v=0.5, busy=1)
full(t_hil + 1.7, at("she", 3) , v=0.7, start=6); tune(at("she", 3), t_shoe, v=0.45, tr=-12); put(at("she", 3), drone(t_shoe - at("she", 3), (38, 45), 1.0)); drums(at("she", 3), t_shoe, v=0.4, busy=0)
put(t_shoe, drone(t_week - t_shoe, (38, 44), 1.2)); heart(t_shoe, t_week, 0.8)
drums(t_week, t_grab, v=0.8, busy=2); tune(t_week, t_grab, v=0.55); put(t_week, drone(t_grab - t_week, (38, 45, 50), 0.9))
put(t_grab, pad(t_city - t_grab, (50, 53, 57, 60), 1.0)); heart(t_grab + 0.2, t_city, 0.5)
t_mb = at("more", 2)
for k in range(int((t_mb - t_city) / (B / 2))):                 # sinsi lavta
    put(t_city + k * B / 2, lute((50, 57, 53, 57, 49, 56, 52, 56)[k % 8], 0.35, 0.75))
t_wish = [w[1] for w in WORDS if w[0] == "I" and w[1] > t_mb][0]
full(t_mb, t_wish, v=1.0, busy=2)
t_built = [w[1] for w in WORDS if w[0] == "They" and w[1] > t_wish][0]
drums(t_built, t_built + 1.3, v=0.8, busy=2); full(t_built + 1.3, t_play, v=0.8, busy=1)
full(t_play, t_fast, v=1.0, busy=2); t = t_fast; b = B * 0.72
while t < t_look - 0.05:                                         # giderek hızlanan bölüm
    e = min(t + 2 * b, t_look); full(t, e, b, 1.05, 2, start=int((t - t_fast) * 7)); t = e; b *= 0.94
put(t_look, drone(at("were", 2) - t_look, (38, 44), 1.1)); heart(t_look + 0.1, at("were", 2), 0.9)
t_thr = at("threw") + 0.75
full(at("were", 2), t_thr, v=0.95, busy=2); put(at("hundreds"), pad(t_thr - at("hundreds"), (50, 57, 62, 65, 69), 1.4))
t_try = at("there", 2); t_drag = [w[1] for w in WORDS if w[0] == "So" and w[1] > t_try][0]
put(at("and", 11) if False else at("kept"), drone(t_try - at("kept"), (37, 38), 0.9))
put(t_try, drone(at("shoes", 2) - 0.9 - t_try, (38, 45), 0.7)); drums(t_drag, at("shoes", 2) - 0.8, v=0.7, busy=0)
for k in range(int((at("shoes", 2) - 0.8 - t_try) / (B / 2))):
    put(t_try + k * B / 2, lute((50, 57, 62, 57, 53, 60, 65, 60)[k % 8], 0.45, 0.6))
t_stop = at("stopped"); t0 = at("shoes", 2) - 0.8
put(t0, pad(t_stop - t0, (50, 57, 62, 66), 1.5)); put(t0, bell(74)); put(at("prayer"), bell(69))
put(t_stop + 0.55, pad(1.6, (55, 59, 62, 67, 71), 2.0)); put(t_stop + 0.55, bell(79, 0.9)); put(t_stop + 1.0, bell(83, 0.6))
t_day, t_fear, t_snap = at("to", 5) if False else at("day", 2) - 0.35, at("fear"), at("snapped")
for k in range(int((t_fear - t_day) / (B / 2))): put(t_day + k * B / 2, lute((50, 57, 53, 57, 49, 56, 52, 56)[k % 8], 0.35, 0.7))
put(t_fear, drone(t_snap - t_fear, (37, 38, 44), 1.2)); heart(t_fear, t_snap, 1.0, 0.5)
t_yawn = at("like"); full(t_snap, t_yawn, B * 0.86, 1.0, 2)
t_any = at("anyway")
for k in range(int((t_any - t_yawn) / (B / 2))): put(t_yawn + k * B / 2, lute((62, 57, 65, 57)[k % 4], 0.3, 0.45))
t_wait = at("wait"); full(t_any, t_wait - 0.03, v=0.75, busy=1)
t_mov = at("moving"); drums(t_mov, END - 0.05, v=1.0, busy=2); tune(t_mov, END - 0.05, v=0.85); put(t_mov, drone(END - t_mov, (38, 45, 50), 0.9))
for a, b_ in ((t_nomus - 0.05, t_dan - 0.02), (t_wish, t_built - 0.02), (t_thr, at("kept") - 0.05), (t_stop, t_stop + 0.5), (t_wait - 0.02, t_mov - 0.02)): cut(a, b_)
wet = np.zeros_like(mus)                                         # küçük meydan yankısı
for d, g in ((0.031, .22), (0.057, .17), (0.083, .12), (0.127, .08)): wet[int(d * R):] += g * mus[:-int(d * R)]
mus = np.tanh(1.15 * (mus + wet))[:N]
save("score", mus)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(A, "score.wav"), "-c:a", "aac", "-b:a", "160k", os.path.join(A, "score.m4a")], check=True); os.remove(os.path.join(A, "score.wav"))
# ---- efektler
t = T(1.1); save("crickets", np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 27 * t) > 0.1) * ((t % 0.5) < 0.24) * np.clip(t / 0.05, 0, 1) * np.clip((1.1 - t) / 0.1, 0, 1))
t = T(0.4); save("stamp", low(rng.normal(size=t.size), 30) * np.exp(-t * 26) * 3 + np.sin(2 * np.pi * 90 * t) * np.exp(-t * 18))
t = T(0.45); f = 900 * np.exp(-t * 5) + 200; save("scratch", (np.sin(2 * np.pi * np.cumsum(f) / R) * 0.6 + low(rng.normal(size=t.size), 8)) * np.sin(np.pi * t / 0.45) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 9 * t))))
x = np.zeros(int(1.4 * R))
for d, v in ((0, 1.0), (0.3, .6), (0.5, .4), (0.62, .25)):
    y = boomd(v, 64); x[int(d * R):int(d * R) + y.size] += y; y = tak(v); x[int(d * R):int(d * R) + y.size] += y
save("drum_crash", x)
save("bell", bell(74)); t = T(1.0); save("wind", low(rng.normal(size=int(3 * R)), 60) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.5 * np.arange(3 * R) / R)) * np.clip(np.arange(3 * R) / R / 0.4, 0, 1) * np.clip((3 - np.arange(3 * R) / R) / 0.6, 0, 1))
print("müzik hazır")
