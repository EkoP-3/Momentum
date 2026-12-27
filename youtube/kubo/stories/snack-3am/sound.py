"""3 AM Snack ses kurgusu (konuşmasız): sinsi ajan ritmi -> plak çizilmesi -> evi yıkan gürültü. Ses hem kodla üretilir hem motorun serbest arşivinden gelir.
python sound.py ÇIKTI.wav"""
import os, sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, resample_poly
SR = 44100
HERE = os.path.dirname(os.path.abspath(__file__)); PR = os.path.join(HERE, "..", "pet-rock", "audio")
SFX = os.environ.get("TSE_SFX", os.path.expanduser("~/town-story-engine/assets/sfx")); G = np.random.default_rng(3)
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine", "stories", "snack-3am"))
ORDER = [("bed_a", 1.95), ("hall_a1", 1.35), ("hall_a2", 2.35), ("pantry_a", 1.6), ("kitchen_a", 1.9), ("bed_b", 1.35), ("hall_b1", 2.05), ("hall_brick", 2.15), ("hall_plank", 2.3), ("pantry_b", 1.35), ("kitchen_b1", 2.2), ("kitchen_b2", 2.35), ("chip_close", 0.95), ("street", 1.9), ("finale", 3.55), ("family", 1.9)]
S0, _f = {}, 0
for n, d in ORDER:
    S0[n] = _f / 24; _f += round(d * 24)
TOTAL = _f / 24
T = lambda s: np.arange(int(SR * s)) / SR  # noqa: E731
N = lambda t: G.normal(size=t.size)  # noqa: E731
sw = lambda f: np.sin(2 * np.pi * np.cumsum(f) / SR)  # noqa: E731


def bp(x, lo, hi, o=2):
    return sosfilt(butter(o, [lo, hi], "band", fs=SR, output="sos"), x)


def lp(x, hi, o=2):
    return sosfilt(butter(o, hi, "low", fs=SR, output="sos"), x)


def nz(x, p=1.0, fi=0.002, fo=0.01):
    x = x / (np.abs(x).max() + 1e-9) * p; a, b = int(SR * fi), int(SR * fo); x[:a] *= np.linspace(0, 1, a); x[-b:] *= np.linspace(1, 0, b); return x


def lib(name):
    r, x = wavfile.read(os.path.join(SFX, name + ".wav")); x = x.astype("float64") / (np.iinfo(x.dtype).max if x.dtype.kind == "i" else 1)
    x = x.mean(1) if x.ndim > 1 else x
    return x if r == SR else resample_poly(x, SR, r)


def speed(x, k):
    return np.interp(np.arange(0, len(x) - 1, k), np.arange(len(x)), x)


def boom(k=1.0, d=1.1):
    """Dev adımı: alt frekans düşüşü + tahta çatırtısı + ev zangırtısı."""
    t = T(d); x = 0.7 * sw(42 + 95 * np.exp(-t * 26)) * np.exp(-t * 6)
    x += 1.3 * sw(150 + 420 * np.exp(-t * 22)) * np.exp(-t * 7) + 1.5 * bp(N(t), 230, 1500) * np.exp(-t * 9) + 0.5 * bp(N(t), 1500, 6000) * np.exp(-t * 30)      # telefonda da duyulan orta bant
    x += 0.5 * bp(N(t), 350, 2600) * (np.sin(2 * np.pi * 27 * t) > 0) * np.exp(-t * 4)                                                                         # evin zangırtısı
    return nz(np.tanh(x * 2.0 * k), 0.95, 0.0008, 0.1)


def pluck(f, d=0.5, damp=0.996, bright=0.5):
    n = int(SR / f); buf = lp(G.uniform(-1, 1, n), 900 + 3500 * bright, 1); out = np.empty(int(SR * d))
    for i in range(0, len(out), n):
        m = min(n, len(out) - i); out[i:i + m] = buf[:m]; buf = damp * 0.5 * (buf + np.roll(buf, 1))
    return nz(out, 0.9, 0.002, 0.05)


def stab(notes, d=0.5):
    """Susturuculu nefesli vuruşu."""
    t = T(d); x = sum(sum(np.sin(2 * np.pi * f * h * t * (1 + 0.0016 * k)) / h for h in range(1, 9)) for k, f in enumerate(notes)); return nz(lp(np.tanh(bp(x, 250, 3400) * 0.5) * np.exp(-t * 5) * np.minimum(1, t / 0.012), 3600), 0.8, 0.002, 0.08)


def crunch(d=0.32, k=1.0):
    """Cips: çok sayıda küçük kırılma."""
    t = T(d); x = np.zeros(t.size)
    for _ in range(int(70 * k)):
        a = int(min(0.97, abs(G.normal(0, 0.33))) * (t.size - 900)); m = int(G.uniform(120, 800)); u = np.arange(m) / SR; x[a:a + m] += G.uniform(0.25, 1) * G.normal(size=m) * np.exp(-u * G.uniform(200, 900)) * (1 - 0.6 * a / t.size)
    return nz(np.tanh((bp(x, 700, 9500) + 0.7 * bp(x, 250, 900)) * 1.5), 0.95, 0.0005, 0.02)


def crinkle(d, k=1.0):
    t = T(d); x = np.zeros(t.size)
    for _ in range(int(150 * d * k)):
        a = G.integers(0, max(1, t.size - 500)); m = 420; u = np.arange(m) / SR; x[a:a + m] += G.uniform(0.1, 1) * G.normal(size=m) * np.exp(-u * 700)
    return nz(bp(x, 2200, 12000), 0.8)


t = T(0.62); GROWL = nz(lp(sw(58 + 26 * np.sin(2 * np.pi * 3.1 * t) + 12 * np.sin(2 * np.pi * 11 * t)) * (0.6 + 0.4 * np.sin(2 * np.pi * 19 * t)) + 0.5 * bp(N(t), 70, 260), 420) * np.sin(np.pi * np.minimum(1, t / 0.62)) ** 0.6, 0.9, 0.03, 0.08)
t = T(0.9); GLINT = nz(sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 6) * (t >= i * 0.045) for i, f in enumerate((1760, 2217, 2637, 3520))), 0.6)
t = T(0.06); SNAP = nz(bp(N(t), 1300, 4200) * np.exp(-t * 95), 0.8, 0.0005)
HAT = nz(bp(N(t), 6500, 15000) * np.exp(-t * 110), 0.6, 0.0005)
t = T(0.42); SCRATCH = nz(bp(N(t), 500, 5200) * np.abs(np.sin(2 * np.pi * (3 + 9 * t) * t)) + 0.8 * sw(1500 + 1100 * np.sin(2 * np.pi * 5.5 * t) - 2200 * t) * (t < 0.36), 0.9)
t = T(1.3); f0 = 2550 + 40 * np.sin(2 * np.pi * 7 * t) + 700 * (t / 1.3) ** 2; KETTLE = (sw(f0) + 0.4 * sw(f0 * 1.012) + 0.25 * bp(N(t), 2000, 6000)) * (0.12 + 0.88 * (t / 0.72).clip(0, 1) ** 2)
t = T(1.1); HORN = nz(np.tanh(1.4 * sum(sum(np.sin(2 * np.pi * f * h * t) / h ** 0.8 for h in range(1, 14)) for f in (311, 370, 415, 494, 622)) / 3) * np.minimum(1, t / 0.03) * (1 - 0.25 * np.exp(-t * 12)), 0.9, 0.004, 0.16)
t = T(0.78); f0 = 620 + 520 * np.abs(np.sin(2 * np.pi * 1.5 * t)) + 90 * np.sign(np.sin(2 * np.pi * 31 * t)); SCREECH = nz(np.tanh(2 * sum(sw(f0 * h) / h for h in (1, 2.03, 3.1, 4.2))) * (0.55 + 0.45 * np.sin(2 * np.pi * 24 * t)) + 0.4 * bp(N(t), 1200, 4500), 0.85, 0.02, 0.03)
t = T(0.75); CHOIR = nz(sum(np.sin(2 * np.pi * f * (1 + 0.004 * np.sin(2 * np.pi * 5.2 * t + i)) * t) * (1 / (1 + i % 4)) for i, f in enumerate((523, 659, 784, 1046, 1318, 1568))) * np.sin(np.pi * t / 0.75) ** 0.7, 0.6, 0.05, 0.1)
t = T(0.5); WIND = nz(bp(N(t), 500, 3800) * np.sin(np.pi * t / 0.5) ** 2, 0.8)
t = T(0.45); SIGH = nz(bp(N(t), 500, 2400) * np.sin(np.pi * t / 0.45) * np.exp(-t * 2), 0.7)
t = T(0.95); FALLW = nz(sw(1900 - 1250 * (t / 0.95) + 25 * np.sin(2 * np.pi * 6 * t)) * np.minimum(1, t / 0.05), 0.5, 0.01, 0.03)
t = T(0.8); ph = np.cumsum(9 + 34 * (t / 0.8) ** 2.2) / SR; LID = nz(sum(np.sin(2 * np.pi * f * t) * a for f, a in ((830, 1), (1370, 0.7), (2290, 0.5), (3510, 0.3))) * (0.25 + 0.75 * np.abs(np.sin(np.pi * ph))) + 0.2 * bp(N(t), 2000, 7000) * np.abs(np.sin(np.pi * ph)), 0.8, 0.003, 0.006)
t = T(1.3); BONG = nz(sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) * a for f, d, a in ((196, 3, 1), (433, 4, 0.8), (702, 6, 0.6), (1130, 9, 0.45), (2100, 16, 0.3))) + 0.5 * N(t) * np.exp(-t * 180), 0.9, 0.0005, 0.2)
t = T(0.24); BARK = nz(np.tanh(3 * bp(np.sign(sw(430 - 520 * t)) + 0.5 * N(t), 350, 1900)) * np.sin(np.pi * t / 0.24) ** 0.8, 0.8)
t = T(1.6); ALARM = nz(lp(np.sign(sw(np.where((t * 4.6) % 1 < 0.5, 960, 720))), 3000), 0.6, 0.01, 0.2)
t = T(0.09); CLICK = nz(N(t) * np.exp(-t * 420) + 0.8 * np.sin(2 * np.pi * 340 * t) * np.exp(-t * 90) + np.roll(N(t) * np.exp(-t * 500), int(0.03 * SR)) * (t > 0.03), 0.9, 0.0003)
t = T(1.2); CRICKET = nz(np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 28 * t) > 0) * (((t * 2.2) % 1) < 0.42), 0.5)


def spy(d):
    """Kısık adımlarla sinsi yürüyüş: kontrbas, parmak şıklatma, fırça; 24 karelik plana oturan 144 bpm."""
    b = 60 / 144; out = np.zeros(int(SR * (d + 1))); E = {"E": 82.41, "G": 98.0, "Ab": 103.83, "A": 110.0, "Bb": 116.54, "B": 123.47, "D": 146.83, "e": 164.81}
    riff = ("E", None, "G", "Ab", "A", None, "E", "Bb", "B", None, "Bb", "A", "G", "E", None, "D")
    def put(x, at, v):
        i = int(at * SR); m = min(len(x), len(out) - i); out[i:i + m] += v * x[:m] if m > 0 else 0
    k = 0
    while k * b / 2 < d:
        n = riff[k % 16]; at = k * b / 2 + (0.02 if k % 2 else 0)
        if n:
            put(pluck(E[n], 0.42, 0.994, 0.35), at, 0.95); put(pluck(E[n] * 2, 0.25, 0.99, 0.6), at, 0.22)
        put(HAT, at, 0.20 if k % 2 else 0.11)
        if k % 4 == 2:
            put(SNAP, at, 0.55)
        k += 1
    return out[:int(SR * d)]


def build():
    L = np.zeros((int(SR * (TOTAL + 0.5)), 2)); M = np.zeros_like(L)
    def put(x, shot, t, v, pan=0.0, bus=L):
        i = int((S0[shot] + t) * SR)
        if i < 0:
            x = x[-i:]; i = 0
        m = min(len(x), len(bus) - i)
        if m > 0:
            bus[i:i + m, 0] += v * x[:m] * (1 - max(0, pan)); bus[i:i + m, 1] += v * x[:m] * (1 + min(0, pan))
    # ---------------------------------------------- A: ajan
    a = S0["bed_b"]; m = spy(a); m[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR)); put(m, "bed_a", 0, 0.36, bus=M)
    put(GROWL, "bed_a", 0.10, 0.85); put(lib("ui_toggle_1"), "bed_a", 0.29, 0.35, 0.4); put(lib("cloth_2"), "bed_a", 0.64, 0.5); put(GLINT, "bed_a", 1.12, 0.42); put(WIND, "bed_a", 1.42, 0.55)
    put(WIND, "hall_a1", 0.40, 0.5); put(lib("cloth_1"), "hall_a1", 0.95, 0.4)
    for k in range(9):
        put(lib("step_carpet_%d" % (k % 5)), "hall_a2", 0.03 + 0.069 * k, 0.28, -0.3 + 0.06 * k)
    put(lib("step_carpet_1"), "hall_a2", 0.80, 0.2); put(lib("step_carpet_2"), "hall_a2", 1.10, 0.2); put(WIND, "hall_a2", 1.22, 0.65); put(WIND, "hall_a2", 1.48, 0.45); put(lib("step_carpet_3"), "hall_a2", 1.94, 0.5); put(stab((329.6, 392, 466.2)), "hall_a2", 1.95, 0.5)
    put(CHOIR, "pantry_a", 0.42, 0.42); put(speed(lib("metal_1"), 1.5), "pantry_a", 0.86, 0.16, 0.4); put(lib("ui_toggle_0"), "pantry_a", 1.08, 0.3, 0.3); put(crinkle(0.18, 0.5), "pantry_a", 1.20, 0.14)
    put(WIND, "kitchen_a", 0.12, 0.4); put(lib("cloth_3"), "kitchen_a", 0.74, 0.5); put(WIND, "kitchen_a", 0.86, 0.5); put(lib("ui_drop_1"), "kitchen_a", 1.27, 0.35); put(stab((329.6, 415.3, 493.9, 622.3), 0.7), "kitchen_a", 1.29, 0.62); put(GLINT, "kitchen_a", 1.42, 0.5)
    # ---------------------------------------------- B: gerçek
    put(SCRATCH, "bed_b", -0.02, 0.6); put(boom(1.2, 1.4), "bed_b", 0.80, 1.15)
    for k, tt in enumerate((0.98, 1.08, 1.15, 1.24)):
        put(lib("wood_knock_%d" % k), "bed_b", tt, 0.55, 0.3)
    for i, tt in enumerate((0.22, 0.66, 1.06)):
        put(boom(1.1 + 0.1 * i), "hall_b1", tt, 1.05)
    for tt, p in ((0.95, 0.4), (1.38, -0.3)):
        put(lib("plate_%d" % (p > 0)), "hall_b1", tt, 0.9, p); put(speed(lib("plate_3"), 0.8), "hall_b1", tt + 0.03, 0.7, p)
    put(crunch(0.12, 0.6), "hall_brick", 0.36, 0.7); put(lib("ui_pop_2"), "hall_brick", 0.37, 0.5); put(nz(KETTLE[:int(0.72 * SR)], 0.42), "hall_brick", 0.44, 0.75); put(HORN, "hall_brick", 1.16, 0.55)
    for i, tt in enumerate((1.30, 1.56, 1.82, 2.08)):
        put(boom(0.9, 0.5), "hall_brick", tt, 0.7)
    put(boom(1.1), "hall_plank", 0.42, 0.95); put(speed(SCREECH, 1.6), "hall_plank", 0.44, 0.35); put(FALLW[:int(0.44 * SR)], "hall_plank", 0.54, 0.5, 0.4); put(lib("bodyfall_2"), "hall_plank", 0.97, 0.9); put(lib("hit_soft_1"), "hall_plank", 0.98, 0.5); put(SIGH, "hall_plank", 1.24, 0.42)
    put(lib("plate_2"), "hall_plank", 1.78, 1.1, -0.3); put(speed(lib("plate_4"), 0.75), "hall_plank", 1.80, 1.0, 0.2); put(boom(0.8, 0.5), "hall_plank", 1.78, 0.6)
    put(SCREECH, "pantry_b", 0.04, 0.62); put(crinkle(0.34, 1.6), "pantry_b", 0.92, 0.8)
    for k in range(7):
        put(speed(lib("metal_%d" % (k % 5)), 1.1 + 0.07 * k), "pantry_b", 0.60 + 0.07 * k, 0.10 + 0.05 * k, (-1) ** k * 0.5)
    r = np.random.default_rng(8)
    for k in range(26):
        q = 0.05 + 0.85 * (k / 26) ** 0.8; put(speed(lib(("metal_heavy_%d", "metal_%d", "plate_%d")[k % 3] % (k % 5)), r.uniform(0.75, 1.35)), "kitchen_b1", q, r.uniform(0.45, 0.85), r.uniform(-0.7, 0.7))
    put(boom(1.2, 0.8), "kitchen_b1", 0.34, 0.9); put(boom(1.0, 0.6), "kitchen_b1", 0.62, 0.8); put(BONG, "kitchen_b1", 0.92, 0.9); put(LID, "kitchen_b1", 1.0, 0.55, -0.4); put(lib("step_tile_1"), "kitchen_b1", 1.80, 0.9)
    put(crinkle(0.95, 1.3) * np.linspace(0.25, 1, len(crinkle(0.95, 1.3))), "kitchen_b2", 0.02, 0.6); put(boom(1.5, 1.4), "kitchen_b2", 0.98, 1.15); put(nz(N(T(0.2)) * np.exp(-T(0.2) * 40), 0.9, 0.0003), "kitchen_b2", 0.98, 0.7)
    for k in range(12):
        put(crunch(0.05, 0.12), "kitchen_b2", 1.25 + 0.05 * k, 0.16, (-1) ** k * 0.6)
    put(FALLW[:int(0.55 * SR)], "kitchen_b2", 1.40, 0.16); put(GLINT, "kitchen_b2", 1.95, 0.30)
    put(crunch(0.42, 1.8), "chip_close", 0.66, 1.1); put(boom(1.4, 1.2), "chip_close", 0.66, 0.9)
    for i, tt in enumerate((0.10, 0.62, 1.10)):
        put(lp(crunch(0.4, 1.5), 2600), "street", tt, 0.75 - 0.12 * i); put(boom(1.0, 0.7), "street", tt, 0.62 - 0.1 * i); put(CLICK, "street", tt + 0.06, 0.3, -0.3); put(CLICK, "street", tt + 0.2, 0.25, 0.4)
    for tt, v in ((0.86, 0.3), (1.02, 0.34), (1.36, 0.3), (1.56, 0.3)):
        put(BARK, "street", tt, v, 0.5)
    put(ALARM[:int(0.72 * SR)], "street", 1.18, 0.15, -0.5)
    put(crunch(0.2, 0.9), "finale", 0.14, 0.42); put(crunch(0.2, 0.9), "finale", 0.32, 0.36); put(CLICK, "finale", 0.90, 1.0); put(CRICKET, "finale", 1.1, 0.10, 0.3); put(CRICKET, "finale", 2.2, 0.08, 0.3)
    for tt in (1.72, 2.06, 2.44):
        put(lp(crunch(0.16, 0.6), 2200), "finale", tt, 0.30, 0.2)
    put(crinkle(0.45, 0.8), "finale", 2.80, 0.42); put(bp(N(T(0.5)), 300, 1500) * np.sin(np.pi * T(0.5) / 0.5) * 0.12, "finale", 2.78, 0.8)
    for tt in (0.5, 1.45):
        put(crunch(0.4, 2.0), "family", tt, 1.0); put(crunch(0.35, 1.4), "family", tt + 0.02, 0.6, 0.6); put(boom(1.2, 0.45 if tt > 1 else 1.0), "family", tt, 0.7)
    for tt in (0.74, 0.88, 1.02):
        put(crunch(0.13, 0.5), "family", tt, 0.34)
    # gece uğultusu ve finalde kullanıcının parçası (müziğin kendisi depoya girmez)
    amb = lib("amb_night"); amb = np.tile(amb, int(len(L) / len(amb)) + 1)[:len(L)]; L += 0.10 * amb[:, None] / (np.abs(amb).max() + 1e-9) * 2
    mp = os.path.join(PR, "music_numbers.m4a")
    if os.path.exists(mp):
        import subprocess
        x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-t", "6", "-i", mp, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").reshape(-1, 2).astype("float64")
        i = int((S0["family"] + 0.5) * SR); n = min(len(x), int(TOTAL * SR) - i); w = x[:n] * 1.15; w[-int(0.10 * SR):] *= np.linspace(1, 0, int(0.10 * SR))[:, None]; M[i:i + n] += w
    e = np.sqrt(sosfilt(butter(1, 6, "low", fs=SR, output="sos"), (L ** 2).mean(1)).clip(0)); M *= (1 / (1 + 2.0 * e))[:, None]       # efekt gelince müzik biraz çekilir
    X = sosfilt(butter(2, 38, "high", fs=SR, output="sos"), (L + M)[:int(TOTAL * SR)], axis=0); X = np.tanh(X * 0.95); X[-int(0.03 * SR):] *= np.linspace(1, 0, int(0.03 * SR))[:, None]; return X


if __name__ == "__main__":
    x = build(); wavfile.write(sys.argv[1], SR, (x / max(1, np.abs(x).max()) * 32000).astype("int16")); print(round(TOTAL, 2), "sn", {k: round(v, 2) for k, v in S0.items()})
