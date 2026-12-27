"""Marketin camlarından görünen sokak: apartmanlar, balkonlar, saksılar, dükkânlar, ağaçlar. Ön yüz +y'ye bakar."""
import math, random
import bpy
import sets as S, snack_kit as Q
from snack_kit import P
from sets import Batch, emit_mat


def blob(B, x, y, z, r, m, rng=None, sq=1.0, n=9, k=6):
    """Leafy ball: a low sphere with uneven radius, smooth enough from the shop."""
    vs, fs = B.parts.setdefault(m, ([], [])); o = len(vs); j = rng or random.Random(1)
    vs.append((x, y, z - r * sq))
    for a in range(1, k):
        for b in range(n): p, q = math.pi * a / k, 2 * math.pi * (b + 0.5 * (a % 2)) / n; w = r * j.uniform(0.84, 1.12); vs.append((x + w * math.sin(p) * math.cos(q), y + w * math.sin(p) * math.sin(q), z - w * sq * math.cos(p)))
    vs.append((x, y, z + r * sq)); t = len(vs) - 1
    for b in range(n):
        c = (b + 1) % n; fs.append((o, o + 1 + c, o + 1 + b)); fs.append((t, o + 1 + (k - 2) * n + b, o + 1 + (k - 2) * n + c))
        for a in range(k - 2): u, v = o + 1 + a * n, o + 1 + (a + 1) * n; fs.append((u + b, u + c, v + c, v + b))


LEAF = ("#4f7f42", "#5f9350", "#3f6d3a"); BLOOM = ("#d9425b", "#e8804a", "#f0c64a", "#c46bb0", "#f4efe6")


def plants(B, x, y, z, w, rng, kind=0):
    """A box or a few round pots full of leaves and flowers; w = width along the railing."""
    if kind == 0:
        B.box((x, y, z + 0.17), (w, 0.36, 0.34), P("#9a5a42", 0.85)); n = max(3, int(w / 0.34))
        for i in range(n): blob(B, x - w / 2 + w * (i + 0.5) / n, y + rng.uniform(-0.05, 0.09), z + 0.45 + rng.uniform(0, 0.12), rng.uniform(0.20, 0.30), P(rng.choice(LEAF), 0.9), rng, 0.9, 7, 5)
        c = P(rng.choice(BLOOM), 0.8); [blob(B, x - w / 2 + w * rng.random(), y + rng.uniform(0.02, 0.24), z + rng.uniform(0.38, 0.72), 0.10, c, rng, 1, 6, 4) for _ in range(n * 2)]
        [blob(B, x - w / 2 + w * rng.random(), y + 0.22, z + rng.uniform(-0.15, 0.2), 0.12, P(LEAF[1], 0.9), rng, 1.4, 6, 4) for _ in range(n)]
    else:
        for i in range(kind):
            q = x + (i - (kind - 1) / 2) * 0.75; h = rng.uniform(0.42, 0.62); B.cone((q, y, z), 0.19, 0.28, h, P("#b8674a" if i % 2 == 0 else "#d9cdb8", 0.85), 12); B.cone((q, y, z + h), 0.31, 0.31, 0.08, P("#c4775a" if i % 2 == 0 else "#e4dac8", 0.85), 12); s = rng.uniform(0.30, 0.46); g = P(rng.choice(LEAF), 0.9)
            for e in range(4): blob(B, q + rng.uniform(-0.16, 0.16), y + rng.uniform(-0.1, 0.1), z + h + 0.25 + 0.24 * e, s * (1 - 0.15 * e), g, rng, 1, 7, 5)
            if i % 2: c = P(rng.choice(BLOOM), 0.8); [blob(B, q + rng.uniform(-0.34, 0.34), y + rng.uniform(0.1, 0.34), z + h + rng.uniform(0.2, 0.9), 0.09, c, rng, 1, 6, 4) for _ in range(7)]


def window(B, x, y, z, w, h, pal, rng, arch=False, shut=None, sill=True):
    """Frame, dark glass with a lighter sky band, curtains, sill, lintel. (x, z) = centre."""
    tr, gl = pal["trim"], P(rng.choice(("#40566a", "#4a6377", "#384c5f")), 0.12, 0.0, 0.8)
    B.box((x, y + 0.05, z), (w + 0.42, 0.14, h + 0.42), tr); B.box((x, y + 0.10, z), (w, 0.10, h), gl); B.box((x, y + 0.155, z + h * 0.30), (w, 0.012, h * 0.36), P("#86a7bf", 0.1, 0.0, 0.8))
    c = rng.random()
    if c < 0.62: m = P(rng.choice(("#efe8da", "#e3d3c0", "#d8dde0")), 0.95); [B.box((x + g * w * 0.37, y + 0.17, z), (w * 0.24, 0.02, h * 0.98), m) for g in (-1, 1)]
    elif c < 0.8: B.box((x, y + 0.17, z + h * 0.24), (w, 0.02, h * 0.50), P("#e9dfca", 0.95))
    elif c < 0.88: B.box((x, y + 0.165, z), (w * 0.98, 0.02, h * 0.98), emit_mat("st_warm", "#ffdfa6", 0.75))
    B.box((x, y + 0.20, z), (0.09, 0.06, h), tr); B.box((x, y + 0.20, z + h * 0.16), (w, 0.06, 0.08), tr)
    if sill: B.box((x, y + 0.20, z - h / 2 - 0.26), (w + 0.75, 0.46, 0.15), tr); B.box((x, y + 0.015, z - h / 2 - 0.48), (w + 0.6, 0.03, 0.30), pal["dark"])
    B.box((x, y + 0.16, z + h / 2 + 0.33), (w + 0.75, 0.34, 0.24), tr)
    if shut:
        for g in (-1, 1):
            q = x + g * (w / 2 + 0.24 + w * 0.22); B.box((q, y + 0.09, z), (w * 0.40, 0.12, h + 0.2), shut)
            for i in range(7): B.box((q, y + 0.16, z - h * 0.42 + h * 0.84 * i / 6), (w * 0.31, 0.04, 0.10), shut)


def balcony(B, x, y, z, w, pal, rng, flowers=True, solid=False):
    """Slab, brackets, bars, handrail, pots; a chair or washing now and then. z = floor."""
    d = 1.5; st, ir = pal["trim"], pal["iron"]; f = y + d
    B.box((x, y + 0.02, z - 0.75), (w + 0.1, 0.04, 1.3), pal["dark"]); B.box((x, y + d / 2, z - 0.12), (w, d, 0.26), st); B.box((x, f - 0.02, z - 0.02), (w + 0.16, 0.16, 0.14), st)
    for g in (-1, 1): B.box((x + g * (w / 2 - 0.45), y + 0.42, z - 0.45), (0.24, 0.84, 0.42), st); B.box((x + g * (w / 2 - 0.45), y + 0.24, z - 0.80), (0.24, 0.48, 0.34), st)
    if solid:
        B.box((x, f - 0.06, z + 0.62), (w, 0.14, 1.24), pal["wall"]); B.box((x, f - 0.06, z + 1.30), (w + 0.12, 0.26, 0.14), st)
    else:
        for i in range(int(w / 0.27) + 1): B.box((x - w / 2 + 0.05 + (w - 0.1) * i / int(w / 0.27), f - 0.07, z + 0.68), (0.06, 0.06, 1.26), ir)
        for h in (0.16, 1.32): B.box((x, f - 0.07, z + h), (w, 0.09, 0.09), ir)
        for g in (-1, 1): B.box((x + g * (w / 2 - 0.04), y + d / 2, z + 1.32), (0.08, d, 0.08), ir); [B.box((x + g * (w / 2 - 0.04), y + 0.2 + 0.36 * i, z + 0.68), (0.06, 0.06, 1.26), ir) for i in range(4)]
    if flowers:
        if rng.random() < 0.72: plants(B, x + rng.uniform(-0.1, 0.1) * w, f + 0.14, z + 0.92, w * rng.uniform(0.42, 0.8), rng); B.box((x, f + 0.06, z + 0.92), (w * 0.4, 0.3, 0.05), ir)
        if rng.random() < 0.75: plants(B, x + rng.choice((-1, 1)) * (w / 2 - 0.95), y + 0.75, z, 1, rng, rng.choice((1, 2, 2)))
    if rng.random() < 0.22:
        for i in range(4): B.box((x - w * 0.3 + i * w * 0.2, f + 0.03, z + 0.85), (w * 0.15, 0.05, 0.9), P(rng.choice(("#f2f0ea", "#8fb0c9", "#d98a7a", "#e9d08a")), 0.95))


def shop(B, x, y, w, pal, rng, name, awn, front):
    """Ground floor: wood front, lit window with goods, glass door, striped awning, name board."""
    fr = P(front, 0.55); B.box((x, y + 0.10, 2.65), (w - 0.8, 0.24, 5.3), fr); dx = x + (w / 2 - 2.0) * rng.choice((-1, 1)); g = 1 if dx < x else -1; ww = w - 5.0; wx = x + g * 1.3
    B.box((wx, y + 0.20, 2.55), (ww, 0.12, 3.1), emit_mat("st_shop", "#ffe9c2", 0.62)); B.box((wx, y + 0.27, 3.55), (ww, 0.02, 1.1), P("#9fb6c4", 0.1, 0.0, 0.8)); [B.box((wx - ww / 2 + ww * i / 3, y + 0.30, 2.55), (0.12, 0.10, 3.1), fr) for i in range(4)]; B.box((wx, y + 0.34, 0.86), (ww + 0.3, 0.30, 0.18), pal["trim"])
    for i in range(int(ww / 0.62)): h = rng.uniform(0.35, 0.95); B.box((wx - ww / 2 + 0.4 + i * 0.62, y + 0.29, 1.0 + h / 2), (0.44, 0.10, h), P(rng.choice(("#c9744a", "#e6c277", "#7c9a68", "#b2554f", "#efe6d4", "#6d88a3")), 0.8))
    B.box((dx, y + 0.24, 2.30), (1.95, 0.10, 4.4), fr); B.box((dx, y + 0.31, 2.65), (1.45, 0.06, 3.1), P("#5d7486", 0.1, 0.0, 0.8)); B.box((dx + 0.5, y + 0.40, 2.2), (0.08, 0.12, 0.6), P("#d9b45a", 0.3, 0.8)); B.box((dx, y + 0.7, 0.10), (2.4, 1.2, 0.2), pal["trim"])
    B.box((x, y + 0.28, 5.20), (w - 0.8, 0.30, 0.95), P(awn, 0.6)); Q.text(name, 0.74, P("#f8f1e0", 0.6), loc=(x, y + 0.46, 5.18), extrude=0.01)
    n = int((w - 1.2) / 0.8); vs = {}
    for i in range(n):                                                          # sloping striped awning with a scalloped edge
        m = P(awn if i % 2 == 0 else "#f6efe0", 0.85); V, F = B.parts.setdefault(m, ([], [])); a = x - (w - 1.2) / 2 + (w - 1.2) * i / n; b = a + (w - 1.2) / n; o = len(V); V += [(a, y + 0.4, 4.72), (b, y + 0.4, 4.72), (b, y + 2.1, 4.02), (a, y + 2.1, 4.02), (a, y + 2.1, 3.72), (b, y + 2.1, 3.72), ((a + b) / 2, y + 2.1, 3.56)]; F += [(o + 3, o + 2, o + 1, o), (o + 4, o + 6, o + 5, o + 2, o + 3)]
    B.box((x, y + 0.02, 4.3), (w - 0.9, 0.5, 0.5), pal["dark"])


def tree(B, x, y, rng, s=1.0):
    B.cone((x, y, 0), 0.26 * s, 0.17 * s, 4.2 * s, P("#6a523f", 0.95), 8); B.box((x, y, 0.06), (2.0, 2.0, 0.12), P("#6b5848", 0.95))
    for i in range(3): a = rng.uniform(0, 6.28); B.cone((x + 0.5 * math.cos(a), y + 0.5 * math.sin(a), 3.6 * s), 0.10, 0.07, 1.6, P("#6a523f", 0.95), 6)
    for i in range(15): a, r, h = rng.uniform(0, 6.28), rng.uniform(0.2, 1.55) * s, rng.uniform(4.6, 7.4) * s; blob(B, x + r * math.cos(a), y + r * math.sin(a), h, rng.uniform(0.8, 1.25) * s, P(("#5d8a4b", "#6f9d58", "#4d7a40")[i % 3], 0.95), rng, 0.85, 9, 6)


def lamp(B, x, y):
    m = P("#2f3a38", 0.5, 0.4); B.cone((x, y, 0), 0.34, 0.20, 0.7, m, 10); B.cone((x, y, 0.7), 0.10, 0.07, 6.2, m, 8); B.box((x, y, 6.9), (1.7, 0.08, 0.08), m)
    for g in (-1, 1): B.cone((x + g * 0.8, y, 6.15), 0.17, 0.27, 0.6, emit_mat("st_lamp", "#fff3d2", 0.9), 8); B.cone((x + g * 0.8, y, 6.75), 0.34, 0.05, 0.28, m, 8)
    plants(B, x, y + 0.35, 4.3, 1.1, random.Random(int(x * 7)))


NAMES = (("BAKERY", "#a8452f", "#5b3b2c"), ("CAFE", "#2f5d4c", "#2c4038"), ("BOOKS", "#2d4c78", "#3b3f52"), ("FLOWERS", "#7c4a78", "#4b3a4a"), ("PIZZA", "#b03a30", "#4a2f28"), ("TAILOR", "#6b5a34", "#3f3a30"))
WALLS = (("#d9c3a2", "#f3ead8"), ("brick", "#e9dfcf"), ("#c9d0cf", "#f4f2ec"), ("#e0b79a", "#f6ead9"), ("#e6dcc6", "#fbf6ea"), ("brick2", "#eadfce"), ("#b9c4ad", "#f1efe2"), ("#dba98a", "#f5e6d6"))


def shade(c, k): v = [int(c[i:i + 2], 16) for i in (1, 3, 5)]; return "#%02x%02x%02x" % tuple(int(q * k) for q in v)


def house(B, x, y, w, floors, i, rng):
    wl, tr = WALLS[i % len(WALLS)]; br = {"brick": ("#a9685a", "#985b4d", "#cbb9ac"), "brick2": ("#b98a68", "#a87a5a", "#d9cbb8")}.get(wl); wm = S._brick_mat("st_" + wl, *br) if br else P(wl, 0.95); base = br[0] if br else wl
    pal = dict(trim=P(tr, 0.8), wall=wm, dark=P(shade(base, 0.72), 0.95), iron=P("#23272d", 0.5, 0.3)); G0, FH = 6.0, 5.2; H = G0 + floors * FH; d = 9.0; yc = y - d / 2
    B.box((x, yc, H / 2), (w, d, H), wm); B.box((x, y + 0.12, 0.35), (w, 0.3, 0.7), pal["dark"]); B.box((x, y + 0.16, G0 - 0.12), (w + 0.05, 0.42, 0.34), pal["trim"]); B.box((x, y + 0.02, G0 - 0.5), (w, 0.03, 0.42), pal["dark"])
    for f in range(1, floors): B.box((x, y + 0.08, G0 + f * FH - 0.05), (w, 0.20, 0.20), pal["trim"])
    for j, (o, h) in enumerate(((0.30, 0.5), (0.55, 0.32), (0.80, 0.22))): B.box((x, y + o / 2, H + sum((0.5, 0.32, 0.22)[:j]) + h / 2), (w + 0.1 + o, o, h), pal["trim"])
    [B.box((x - w / 2 + 0.5 + q * 0.9, y + 0.22, H - 0.18), (0.30, 0.44, 0.34), pal["trim"]) for q in range(int((w - 0.6) / 0.9))]; B.box((x, y + 0.02, H - 0.55), (w, 0.03, 0.42), pal["dark"])
    for g in (-1, 1): [B.box((x + g * (w / 2 - 0.38), y + 0.07, G0 + 0.45 + q * 1.0), (0.76 if q % 2 else 0.54, 0.14, 0.80), pal["trim"]) for q in range(int((H - G0 - 1) / 1.0))] if i % 3 != 2 else None
    n = max(3, int(w / 4.1)); s = w / n; sh = [None, P("#5f7a6c", 0.8), None, P("#6d7f92", 0.8), P("#8a5a4a", 0.8)][i % 5]; mode = (1, 0, 2, 1, 0, 3, 1)[i % 7]
    for f in range(floors):
        z0 = G0 + f * FH; c = [x - w / 2 + s * (q + 0.5) for q in range(n)]
        wide = mode == 1
        if wide: balcony(B, x, y, z0 + 0.12, w - 2.4, pal, rng)
        for q, lx in enumerate(c):
            has = wide or (mode == 0 and (q + f) % 2 == 0) or (mode == 2 and q in (0, n - 1)) or (mode == 3 and 0 < q < n - 1)
            if has: window(B, lx, y, z0 + 2.12, 1.75, 3.5, pal, rng, shut=sh if not wide else None, sill=False); balcony(B, lx, y, z0 + 0.12, min(3.5, s - 0.45), pal, rng, solid=(i % 5 == 2)) if not wide else None
            else:
                window(B, lx, y, z0 + 2.45, 1.55, 2.6, pal, rng, shut=sh)
                if rng.random() < 0.42: plants(B, lx, y + 0.42, z0 + 1.0, 1.7, rng)
                elif rng.random() < 0.16: B.box((lx, y + 0.45, z0 + 0.62), (1.3, 0.7, 0.75), P("#d9dcdc", 0.6)); B.box((lx, y + 0.81, z0 + 0.62), (0.9, 0.02, 0.5), P("#8b9296", 0.6))
    B.box((x + (w / 2 - 0.15) * (1 if i % 2 else -1), y + 0.18, H / 2), (0.20, 0.22, H), P("#7e8a8c", 0.6))
    if i % 2 == 0:                                                              # mansard roof with dormers, or a flat roof with things on it
        rf = P(("#5b6570", "#7a4f42")[i // 2 % 2], 0.75); V, F = B.parts.setdefault(rf, ([], [])); o = len(V); z = H + 1.04; V += [(x - w / 2, y + 0.3, z), (x + w / 2, y + 0.3, z), (x + w / 2, y - 2.0, z + 3.6), (x - w / 2, y - 2.0, z + 3.6), (x - w / 2, y - 8.5, z), (x + w / 2, y - 8.5, z), (x + w / 2, y - 6.5, z + 3.6), (x - w / 2, y - 6.5, z + 3.6)]; F += [(o + 3, o + 2, o + 1, o), (o + 7, o + 6, o + 2, o + 3), (o, o + 4, o + 7, o + 3), (o + 1, o + 2, o + 6, o + 5)]
        for q in range(0, n): lx = x - w / 2 + s * (q + 0.5); B.box((lx, y - 1.0, z + 1.35), (2.1, 2.2, 2.5), pal["trim"]); B.box((lx, y + 0.12, z + 1.3), (1.35, 0.06, 1.8), P("#4a6377", 0.12, 0.0, 0.8)); B.box((lx, y + 0.16, z + 1.3), (0.08, 0.06, 1.8), pal["trim"]); B.box((lx, y - 0.9, z + 2.72), (2.5, 2.6, 0.24), rf)
        for g in (-0.33, 0.30): B.box((x + g * w, y - 4.2, z + 4.6), (1.7, 1.2, 2.8), P("#a9705c", 0.95)); B.box((x + g * w, y - 4.2, z + 6.05), (2.0, 1.5, 0.22), pal["trim"]); [B.cone((x + g * w - 0.45 + 0.9 * q, y - 4.2, z + 6.15), 0.22, 0.17, 0.7, P("#b8674a", 0.9), 9) for q in range(2)]
    else:
        B.box((x, y - 0.2, H + 1.5), (w, 0.35, 0.95), wm); B.box((x, y - 0.2, H + 2.05), (w + 0.15, 0.6, 0.18), pal["trim"]); plants(B, x - w * 0.22, y - 0.15, H + 2.1, w * 0.3, rng)
        a = x + w * 0.24; wd = P("#7d5c43", 0.95); [B.box((a + g * 1.1, y - 4 + e * 1.1, H + 2.4), (0.2, 0.2, 2.8), wd) for g in (-1, 1) for e in (-1, 1)]; B.cone((a, y - 4, H + 3.6), 1.7, 1.7, 3.0, P("#8f6a4c", 0.95), 16); B.cone((a, y - 4, H + 6.6), 1.95, 0.05, 1.3, P("#5e5148", 0.9), 16); [B.cone((a, y - 4, H + 3.9 + e), 1.74, 1.74, 0.09, P("#3c3a38", 0.6), 16) for e in (0, 1.1, 2.2)]
    nm = NAMES[i % len(NAMES)]; shop(B, x, y, w - 0.6, pal, rng, *nm)


def build(yw):
    """yw = y of the shop window. Near pavement, road with parked cars, far pavement, houses."""
    rng = random.Random(12); y = yw - 42.0; B = Batch("street")
    B.box((0, yw - 5, -0.06), (260, 9.4, 0.12), S.concrete_mat("st_pave", "#cbc4b8")); B.box((0, yw - 21, -0.12), (260, 24, 0.12), S.asphalt_mat()); B.box((0, y + 4.4, 0.02), (260, 9.2, 0.24), S.concrete_mat("st_pave2", "#d2cabc")); B.box((0, y + 9.0, 0.03), (260, 0.4, 0.28), P("#e4dfd4", 0.9)); B.box((0, yw - 9.7, 0.0), (260, 0.4, 0.2), P("#e4dfd4", 0.9))
    [B.box((-120 + 8 * i, yw - 21, -0.05), (3.6, 0.28, 0.02), P("#f0ead9", 0.9)) for i in range(31)]
    x = -96.0; i = 0
    while x < 96: w = (17.0, 14.0, 19.0, 15.0, 16.0)[i % 5]; house(B, x + w / 2, y, w, (2, 3, 2, 1, 3, 2, 1)[i % 7], i, rng); x += w; i += 1
    for q in range(-5, 6): tree(B, q * 15.5 + 5.5, y + 7.0, rng, 0.78 + 0.1 * (q % 3)); lamp(B, q * 15.5 - 2.4, y + 7.6)
    for q in (-31, -9, 14, 38): B.box((q, y + 6.2, 0.75), (2.9, 0.75, 0.14), P("#8a5f3d", 0.8)); B.box((q, y + 5.85, 1.35), (2.9, 0.10, 0.75), P("#8a5f3d", 0.8)); [B.box((q + g * 1.1, y + 6.1, 0.38), (0.12, 0.7, 0.75), P("#2f3a38", 0.5)) for g in (-1, 1)]
    for q in (-24, -4, 20): plants(B, q, y + 1.6, 0.14, 1, rng, 3)
    B.build(shadows=False)
    for k, (cx, col, fl) in enumerate(((-34, "#8a3b34", 0), (-13, "#46698f", 1), (9, "#d8d4c8", 0), (31, "#4c6b57", 1), (52, "#c39a4a", 0))): S._car(cx, y + 12.2, col, flip=bool(fl), name="car_%d" % k)
