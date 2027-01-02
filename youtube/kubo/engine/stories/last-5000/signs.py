"""Zincirle yukarıdan düşen 2B levhalar: 3B karelerin üstüne çizilir, karakterin başını takip eder (heads.json).
B(çekim, an, tür, x, y, genişlik, yazı, ...): an = (satır, kelime[, kaçıncı]) ya da çekim içi saniye; x, y levhanın ortası (1280x720)."""
import json, math, os, random
import skia
import shots as X
HERE = os.path.dirname(os.path.realpath(__file__)); W, H = 1280, 720; HD = json.load(open(HERE + "/heads.json")); _T = {}; _F = {}
SLAB, NEON, POP = "AlfaSlabOne-Regular", "Bungee-Regular", "Poppins-ExtraBold"; INK, CREAM, MAR, GOLD, RED, GRN = "#2b2620", "#f8efdb", "#74283a", "#d9a441", "#c8352e", "#2f8a57"


def hx(c, a=255): c = c.lstrip("#"); return skia.Color(int(c[:2], 16), int(c[2:4], 16), int(c[4:6], 16), int(a))
def pt(c, a=255, sw=0): p = skia.Paint(AntiAlias=True, Color=hx(c, a)); sw and (p.setStyle(skia.Paint.kStroke_Style), p.setStrokeWidth(sw), p.setStrokeCap(skia.Paint.kRound_Cap)); return p
def font(n, z): _T.setdefault(n, skia.Typeface.MakeFromFile(HERE + "/fonts/" + n + ".ttf")); return skia.Font(_T[n], z)
def txt(c, s, x, y, z, col, fit=None, f=SLAB, a=255, emboss=None):
    F = font(f, z); w = F.measureText(s)
    if fit and w > fit: z *= fit / w; F = font(f, z); w = F.measureText(s)
    b = skia.TextBlob(s, F); k = .36 if f != NEON else .36
    if emboss: c.drawTextBlob(b, x - w / 2 + 2, y + z * k + 3, pt(emboss, 120))
    c.drawTextBlob(b, x - w / 2, y + z * k, pt(col, a)); return z
def rr(x0, y0, x1, y1, r): p = skia.Path(); p.addRoundRect(skia.Rect(x0, y0, x1, y1), r, r); return p
def clamp(u): return min(1.0, max(0.0, u))
def grad(y0, y1, a, b): return skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [hx(a), hx(b)]))
def bolt(c, x, y, r=5): c.drawCircle(x + 1, y + 2, r, pt("#000000", 90)); c.drawCircle(x, y, r, pt("#cfd3d8")); c.drawCircle(x - 1, y - 1, r * .6, pt("#f4f5f6")); c.drawLine(x - r * .6, y + r * .4, x + r * .6, y - r * .4, pt("#7d838b", 255, 1.4))


def chain(c, x, y0, y1, k=1.0):
    """y0'dan (üst) y1'e zincir; baklalar sırayla önden ve yandan görünür."""
    n = int((y1 - y0) / (13 * k)) + 1
    for i in range(n):
        y = y1 - 13 * k * i
        if i % 2: c.drawRoundRect(skia.Rect(x - 2.2 * k, y - 10 * k, x + 2.2 * k, y + 10 * k), 2 * k, 2 * k, pt("#4b4f57")); c.drawLine(x - .8 * k, y - 7 * k, x - .8 * k, y + 7 * k, pt("#b9bec6", 200, 1.2))
        else: r = skia.Rect(x - 5.5 * k, y - 9.5 * k, x + 5.5 * k, y + 9.5 * k); c.drawRoundRect(r, 5.5 * k, 5.5 * k, pt("#4b4f57", 255, 3.8 * k)); c.drawRoundRect(r.makeOffset(-.7, -.7), 5.5 * k, 5.5 * k, pt("#a7adb6", 230, 1.5 * k))


def rope(c, x, y0, y1): c.drawLine(x + 2, y0, x + 2, y1, pt("#000000", 60, 5)); c.drawLine(x, y0, x, y1, pt("#a98250", 255, 5)); [c.drawLine(x - 2, y1 - 9 * i, x + 2, y1 - 9 * i - 4, pt("#dcbd8a", 255, 1.6)) for i in range(int((y1 - y0) / 9))]


def grain(c, w, h, seed, col="#5a3820", a=90):
    r = random.Random(seed)
    for i in range(int(h / 9)):
        y = -h / 2 + 6 + 9 * i + r.uniform(-2, 2); p = skia.Path(); p.moveTo(-w / 2, y); x = -w / 2
        while x < w / 2: p.quadTo(x + 30, y + r.uniform(-5, 5), x + 60, y + r.uniform(-2, 2)); x += 60
        c.drawPath(p, pt(col, r.randint(a // 3, a), r.uniform(1, 2.4)))


# ------------------------------------------------------------------ gövdeler: (tuval, kutu, t) -> yazılar merkezde
def wood(c, w, h, seed=1, col=("#a9713f", "#7d4d28")):
    p = rr(-w / 2, -h / 2, w / 2, h / 2, 9); c.drawPath(p, grad(-h / 2, h / 2, *col)); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); grain(c, w, h, seed)
    c.drawRect(skia.Rect(-w / 2, -h / 2, w / 2, -h / 2 + 4), pt("#e0b17c", 150)); c.drawRect(skia.Rect(-w / 2, h / 2 - 6, w / 2, h / 2), pt("#3f2412", 130)); c.restore(); c.drawPath(p, pt("#4a2c17", 255, 4))
def plate(c, w, h, bg=CREAM, bd=MAR):
    c.drawPath(rr(-w / 2, -h / 2, w / 2, h / 2, 14), pt(bd)); c.drawPath(rr(-w / 2 + 6, -h / 2 + 6, w / 2 - 6, h / 2 - 6, 9), pt(bg)); c.drawPath(rr(-w / 2 + 11, -h / 2 + 11, w / 2 - 11, h / 2 - 11, 6), pt(bd, 255, 2.5))
    c.save(); c.clipPath(rr(-w / 2 + 6, -h / 2 + 6, w / 2 - 6, h / 2 - 6, 9), skia.ClipOp.kIntersect, True); q = skia.Path(); q.moveTo(-w / 2, -h / 2); q.lineTo(-w / 6, -h / 2); q.lineTo(-w / 2 + 10, h / 2); q.lineTo(-w / 2, h / 2); q.close(); c.drawPath(q, pt("#ffffff", 60)); c.restore()
    [bolt(c, sx * (w / 2 - 21), sy * (h / 2 - 21), 4) for sx in (-1, 1) for sy in (-1, 1)] if h > 76 else None
def warn(c, w, h):
    p = rr(-w / 2, -h / 2, w / 2, h / 2, 12); c.drawPath(p, pt("#f4c22b")); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
    for y0, y1 in ((-h / 2, -h / 2 + 18), (h / 2 - 18, h / 2)):
        for i in range(int(w / 30) + 3): x = -w / 2 - 20 + 30 * i; q = skia.Path(); q.moveTo(x, y1); q.lineTo(x + 15, y1); q.lineTo(x + 33, y0); q.lineTo(x + 18, y0); q.close(); c.drawPath(q, pt("#23201c"))
    c.restore(); c.drawPath(p, pt("#23201c", 255, 5))
def dark(c, w, h): c.drawPath(rr(-w / 2, -h / 2, w / 2, h / 2, 12), grad(-h / 2, h / 2, "#3a3f4a", "#21242c")); c.drawPath(rr(-w / 2, -h / 2, w / 2, h / 2, 12), pt("#14161b", 255, 4)); c.drawLine(-w / 2 + 12, -h / 2 + 4, w / 2 - 12, -h / 2 + 4, pt("#8a919e", 200, 2))
def paper(c, w, h, seed=3):
    r = random.Random(seed); p = skia.Path(); p.moveTo(-w / 2, -h / 2); p.lineTo(w / 2, -h / 2); p.lineTo(w / 2, h / 2); n = 12; [p.lineTo(w / 2 - w * (i + 1) / n, h / 2 + r.uniform(-5, 5)) for i in range(n)]; p.close(); c.drawPath(p, pt("#fbf5e4")); [c.drawLine(-w / 2 + 14, -h / 2 + 66 + 24 * i, w / 2 - 14, -h / 2 + 66 + 24 * i, pt("#8fb3cf", 90, 1.4)) for i in range(int((h - 70) / 24) + 1)]


def icon(c, k, x, y, r, u):
    """✓ ya da ✗ fırça darbesiyle çizilir, u 0..1."""
    if u <= 0: return
    p = skia.Path()
    if k == "ok": p.moveTo(x - r, y); p.lineTo(x - r * .25, y + r * .75); p.lineTo(x + r, y - r * .85)
    else: p.moveTo(x - r, y - r); p.lineTo(x + r, y + r); p.moveTo(x + r, y - r); p.lineTo(x - r, y + r)
    L = []; m = skia.PathMeasure(p, False)
    while True:
        L.append(m.getLength()); d = skia.Path(); s0 = sum(L[:-1]); tot = {"ok": 1, "no": 2}[k]; v = clamp(u * tot - len(L) + 1); m.getSegment(0, m.getLength() * v, d, True)
        if v > 0: c.drawPath(d, pt("#ffffff", 235, r * .62)); c.drawPath(d, pt(GRN if k == "ok" else RED, 255, r * .42))
        if not m.nextContour(): break


def flap(c, s, x, y, z, t, prev="", t0=0.0, col=CREAM):
    """Havalimanı tahtası: harf hücreleri dönerek açılır."""
    n = max(len(s), len(prev)); s = s.rjust(n); prev = prev.rjust(n); gap = z * .09; CW = [z * (.40 if q in ",.:" else .74) for q in s]; x0 = x - (sum(CW) + (n - 1) * gap) / 2; rs = "0123456789"
    for i in range(n):
        u = (t - t0 - .05 * i) / .34; ch = prev[i] if u <= 0 else s[i] if u >= 1 or s[i] in ", .$" else rs[(int(u * 6) * 7 + i * 3) % 10]; cw = CW[i]; cx = x0 + sum(CW[:i]) + i * gap + cw / 2; r = skia.Rect(cx - cw / 2, y - z * .62, cx + cw / 2, y + z * .62)
        c.drawRoundRect(r, z * .08, z * .08, grad(r.top(), r.bottom(), "#2d313a", "#17191f")); ch.strip() and txt(c, ch, cx, y, z * .92, col, f=POP)
        c.drawRect(skia.Rect(r.left(), y - 1.2, r.right(), y + 1.2), pt("#0b0c0f")); c.drawRect(skia.Rect(r.left(), y + 1.2, r.right(), y + 2.4), pt("#4a505c", 160))
        if 0 < u < 1: q = (u * 6) % 1; c.drawRect(skia.Rect(r.left(), y - z * .62 * (1 - q), r.right(), y), pt("#3b414d", 200))


def bulbs(c, w, h, t, t0):
    L = []; n = int(w / 26); [L.extend([(-w / 2 + 12 + (w - 24) * i / n, -h / 2 + 11), (w / 2 - 12 - (w - 24) * i / n, h / 2 - 11)]) for i in range(n + 1)]; m = max(1, int(h / 30)); [L.extend([(-w / 2 + 11, h / 2 - 11 - (h - 22) * i / m), (w / 2 - 11, -h / 2 + 11 + (h - 22) * i / m)]) for i in range(1, m)]
    for i, (x, y) in enumerate(L): a = .68 + .32 * math.sin(3.2 * t - i * .5); on = clamp((t - t0) * 3); c.drawCircle(x, y, 9, pt("#ffcf5a", 70 * a * on)); c.drawCircle(x, y, 4.6, pt("#fff0bd" if on > .5 else "#7a6a48", 130 + 125 * a * on))


# ------------------------------------------------------------------ levha listesi
L = []; SFX = []


def gt(n, a): return X.at(*a) if isinstance(a, tuple) else X.T[n][0] + a
def B(shot, at, kind, x, y, w, *s, **k):
    """k: who (takip edilen karakter), h, col, sub, ic ('ok'/'no' + ic_at), to (flap değişimi: (an, yeni)), hung (baştan asılı), snd"""
    g = gt(shot, at); k.update(shot=shot, hit=g, kind=kind, x=x, y=y, w=w, s=s, i=len(L)); L.append(k); return k


def sz(b):
    k = b["kind"]; n = len(b["s"]); return b.get("h") or dict(wood=84, plate=92, warn=116, neon=112, flap=132, paper=70 + 34 * max(0, n - 1), stamp=150, tag=120, row=66 + 44 * max(1, n - 1)).get(k, 90)


def body(c, b, t):
    k, w, h, s = b["kind"], b["w"], sz(b), b["s"]; u = t - b["hit"]; ic = b.get("ic"); off = (h * .30 if ic else 0); fit = w - 46 - 2 * off * (1.25 if ic else 0)
    sh = skia.Paint(AntiAlias=True, Color=hx("#000000", 95), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9)); c.drawPath(rr(-w / 2 + 9, -h / 2 + 14, w / 2 + 9, h / 2 + 14, 12), sh) if k != "stamp" else None
    if k == "wood":
        wood(c, w, h, b["i"]); two = len(s) > 1; two and txt(c, s[0], -off, -h * .25, h * .22, "#f3d9a8", fit, POP); txt(c, s[-1], -off, h * .10 if two else -1, h * (.44 if two else .52), "#fff3d6", fit, SLAB, emboss="#2a1508")
    elif k == "plate":
        plate(c, w, h, b.get("bg", CREAM), b.get("bd", MAR)); two = len(s) > 1; two and txt(c, s[0], -off, -h * .22, h * .20, b.get("bd", MAR), fit, POP); txt(c, s[-1], -off, h * .10 if two else 0, h * (.42 if two else .50), b.get("col", INK), fit, SLAB)
    elif k == "warn": warn(c, w, h); two = len(s) > 1; two and txt(c, s[0], 0, -h * .17, h * .19, INK, w - 40, POP); txt(c, s[-1], 0, h * .10 if two else 0, h * (.34 if two else .42), INK, w - 40, SLAB)
    elif k == "neon":
        dark(c, w, h); bulbs(c, w, h, t, b["hit"]); on = clamp((u - .05) * 4); q = font(NEON, h * .46); z = h * .46; z = z * min(1, (w - 64) / q.measureText(s[0]))
        if on > 0: c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(9, 9), Alpha=int(210 * on))); txt(c, s[0], 0, 0, z, b.get("col", "#ff5f7e"), None, NEON); c.restore()
        txt(c, s[0], 0, 0, z, "#fff1ea" if on > .5 else "#6d5a63", None, NEON)
    elif k == "flap":
        dark(c, w, h); txt(c, s[0], 0, -h / 2 + 25, 22, GOLD, w - 30, POP); cur, pr, t0 = s[1], "", b["hit"] + .02
        for a, v in b.get("to", ()):
            g = gt(b["shot"], a)
            if t >= g - .05: pr, cur, t0 = cur, v, g - .05
        LN = lambda q: sum(.49 if e in ',.:' else .83 for e in q); z = min(62, (w - 44) / max(LN(cur), LN(pr))); flap(c, cur, 0, 17, z, t, pr, t0 if not (b.get("hung") and not pr) else -9, b.get("col", CREAM)); [bolt(c, sx * (w / 2 - 14), -h / 2 + 14, 4) for sx in (-1, 1)]
    elif k == "paper":
        paper(c, w, h, b["i"]); txt(c, s[0], 0, -h / 2 + 34, 27, RED, w - 36, SLAB); [txt(c, q, 0, -h / 2 + 70 + 34 * i, 25, INK, w - 40, POP) for i, q in enumerate(s[1:])]; c.drawCircle(0, -h / 2 + 8, 8, pt("#b8302a")); c.drawCircle(-2, -h / 2 + 6, 3, pt("#ff9a8f"))
    elif k == "row":                                                                        # iki sütunlu satırlar
        plate(c, w, h, CREAM, b.get("bd", "#2f4f43")); txt(c, s[0], 0, -h / 2 + 32, 22, b.get("bd", "#2f4f43"), w - 40, POP)
        for i, (l, r, co) in enumerate(s[1:]):
            y = -h / 2 + 68 + 44 * i; g = gt(b["shot"], b["ats"][i]) if b.get("ats") else -9; F = font(POP, 24); c.drawTextBlob(skia.TextBlob(l, F), -w / 2 + 28, y + 9, pt(INK)); i and c.drawLine(-w / 2 + 26, y - 22, w / 2 - 26, y - 22, pt(INK, 60, 1.5))
            if t > g - .03: z = 34 * (1 + .5 * (1 - clamp((t - g + .03) / .12))); F = font(SLAB, z); c.drawTextBlob(skia.TextBlob(r, F), w / 2 - 28 - F.measureText(r), y + 11, pt(co))
    elif k == "tag":
        p = skia.Path(); p.moveTo(-w / 2, -h / 2); p.lineTo(w / 2 - 34, -h / 2); p.lineTo(w / 2, -h / 2 + 34); p.lineTo(w / 2, h / 2 - 34); p.lineTo(w / 2 - 34, h / 2); p.lineTo(-w / 2, h / 2); p.close(); c.drawPath(p, pt("#e9c98e")); c.drawPath(p, pt("#8f6a36", 255, 3)); c.drawCircle(w / 2 - 26, 0, 9, pt("#8f6a36")); c.drawCircle(w / 2 - 26, 0, 5, pt("#3a2a18")); txt(c, s[0], -14, -h * .25, 21, MAR, w - 80, POP); txt(c, s[1], -14, h * .12, h * .44, INK, w - 84, SLAB)
    elif k == "stamp":
        z = h; F = font(SLAB, z * .62); tw = F.measureText(s[0]); c.drawPath(rr(-tw / 2 - 34, -z / 2, tw / 2 + 34, z / 2, 16), pt("#fff4ea", 225)); c.drawPath(rr(-tw / 2 - 34, -z / 2, tw / 2 + 34, z / 2, 16), pt(RED, 240, 11)); txt(c, s[0], 0, 0, z * .62, RED, None, SLAB, 245)
    if ic: a = gt(b["shot"], b["ic_at"]) if b.get("ic_at") else b["hit"] + .22; icon(c, ic, w / 2 - 20 - h * .26, 0, h * .22, (t - a) / .24)


def head(b, t):
    """Takip: başın düşme anına göre ne kadar kaydığı (yumuşatılmış)."""
    V = HD.get(b["shot"], {}).get(b.get("who", "k"))
    if b.get("who", "k") is None or not V: return 0, 0
    V = [v for v in V]; i0 = (b["hit"] - X.T[b["shot"]][0]) * X.FPS; i = (t - X.T[b["shot"]][0]) * X.FPS
    def av(j): q = [V[m] for m in range(max(0, int(j) - 2), min(len(V), int(j) + 4)) if V[m]]; return (sum(v[0] for v in q) / len(q), sum(v[1] for v in q) / len(q)) if q else None  # noqa: E731
    a, e = av(max(0, min(i0 + 3, len(V) - 1))), av(min(i, len(V) - 1)); return ((e[0] - a[0]) * .85, (e[1] - a[1]) * .6) if a and e else (0, 0)


def draw(c, n, t, post=False):
    """n çekiminin levhaları; t genel zaman."""
    for b in sorted((b for b in L if b["shot"] == n), key=lambda b: 'on' not in b):
        u = t - b["hit"]; h = sz(b); hung = b.get("hung")
        if b["kind"] == "stamp":
            if u < -.04: continue
            dx, dy = head(b, t); z = 1 + 1.3 * (1 - clamp((u + .04) / .10)) ** 2; j = 5 * math.exp(-16 * max(0, u - .06)) * math.sin(70 * u); c.save(); c.translate(b["x"] + dx + j, b["y"] + dy); c.rotate(b.get("rot", -11)); c.scale(z, z); body(c, b, t); c.restore(); continue
        if u < -.24 and not hung: continue
        dx, dy = head(b, t); v = u + .24; y0 = b["y"] + dy; pa = L[b['i'] - 1] if 'on' in b else None; top = pa['y'] + dy if pa else -h - 30
        y = y0 if hung else lerp(top, y0, clamp(v / .24) ** 2) if v < .24 else y0 - (8 if pa else 30) * math.exp(-6.5 * u) * abs(math.sin(13 * u)) + 9 * math.exp(-5 * u) * math.sin(22 * u)
        s = (pa or b)["i"] * 1.7; rot = (0 if hung or u < 0 else 4.2 * math.exp(-2.1 * u) * math.sin(6.2 * u + .4) * (1 if b["i"] % 2 else -1)) + .75 * math.sin(1.5 * t + s)
        c.save(); px, py = b["x"] + dx, -70; c.translate(px, py); c.rotate(rot); c.translate(-px, -py); f = rope if b["kind"] in ("wood", "paper", "tag") else chain
        X_ = (0,) if b["kind"] in ("paper",) else (b["w"] * .36,) if b["kind"] == "tag" else (-b["w"] * .36, b["w"] * .36); [f(c, px + q, pa['y'] + dy + sz(pa) / 2 - 6 if pa else -90, y - h / 2 + (4 if b["kind"] != "tag" else 20)) for q in X_]
        c.translate(px, y); fl = b.get("flip")
        if fl:                                                                                # dönüp arkasındaki yazıyı gösterir
            q = clamp((t - gt(n, fl[0]) + .12) / .34); a = math.cos(math.pi * (q * q * (3 - 2 * q))); c.scale(max(.02, abs(a)), 1)
            if a < 0: b = dict(b, s=fl[1], **(fl[2] if len(fl) > 2 else {}))
        body(c, b, t); c.restore()
    for e in CONF:
        if e[0] == n and 0 <= t - gt(n, e[1]) < 2.6: confetti(c, t - gt(n, e[1]))


def lerp(a, b, u): return a + (b - a) * u
def confetti(c, u):
    r = random.Random(5)
    for i in range(90):
        x = r.uniform(0, W); v = r.uniform(250, 430); d = r.uniform(0, .7); y = -30 + v * max(0, u - d); w = r.uniform(9, 15); co = ("#f4c22b", "#c8352e", "#2f8a57", "#3c7bd0", "#f8efdb")[i % 5]; ph = r.uniform(0, 6)
        if u > d and y < H + 20: c.save(); c.translate(x + 26 * math.sin(3 * u + ph), y); c.rotate(120 * u + 57 * ph); c.scale(1, abs(math.cos(5 * u + ph)) + .1); c.drawRect(skia.Rect(-w / 2, -w / 3, w / 2, w / 3), pt(co, 255 * clamp((2.6 - u) * 2))); c.restore()


CONF = []
import board  # noqa: E402,F401  levha yerleşimi
