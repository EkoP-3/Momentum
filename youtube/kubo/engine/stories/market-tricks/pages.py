"""2D kâğıt sahneler: her fonksiyon (P sayfa, t mutlak zaman). Zamanlar anlatımdaki kelimelerden gelir."""
import math, random
import skia
from paper import *  # noqa: F401,F403
from paper import _S
import shots as X
at, start, dur = X.at, X.start, X.dur
ROWS = [("Flour", "i:flour_plain"), ("Sugar", "i:sugar"), ("Eggs", "i:eggs"), ("Butter", "i:butter"), ("Milk", "i:milk")]


def notebook(P, x, y, w, h, rot=0, title="MOM'S CAKE", tc=RED):
    c = P.c; P.rect(x, y, w, h, "#fdf8e6", 8, rot); c.save(); c.translate(x, y); c.rotate(rot)
    for i in range(int((h - 110) // 78) + 1): c.drawLine(-w / 2, -h / 2 + 112 + i * 78, w / 2, -h / 2 + 112 + i * 78, pt("#c9d8ea", stroke=3))
    c.drawLine(-w / 2 + 62, -h / 2, -w / 2 + 62, h / 2, pt("#f0a8a8", stroke=3)); [c.drawCircle(-w / 2 + 28, -h / 2 + 70 + i * 120, 11, pt("#d8cdb4")) for i in range(int(h // 125))]; text(c, title, 26, -h / 2 + 60, 58, tc, fit=w * 0.7); c.restore()


def listpage(P, t, shown, marks=None, boxes=None):
    P.bg("#e9b872", "check", "#d79c50"); notebook(P, 850, 372, 640, 640, 1.2)
    for i, (n, sp) in enumerate(ROWS):
        y = 206 + i * 78 + 40; k = shown(i); q = pop(t, boxes(i), 0.26) if boxes else 1.0
        if boxes and q > 0 and k <= 0: P.c.drawRoundRect(skia.Rect(645 - 23 * q, y - 1 - 23 * q, 645 + 23 * q, y - 1 + 23 * q), 8, 8, pt(INK, stroke=5)); P.txt(740, y, str(i + 1), 46 * q, "#d9cba6")
        if k <= 0: continue
        P.c.save(); P.c.translate(0, 0); P.c.drawRoundRect(skia.Rect(622, y - 24, 668, y + 22), 8, 8, pt(INK, stroke=5)); f = font(50, False); P.c.save(); P.c.clipRect(skia.Rect(690, y - 60, 690 + 330 * min(1, k), y + 60)); P.c.drawString(n, 694, y + 18, f, pt(INK)); P.c.restore(); P.c.restore()
        if marks: marks(i, y)


# ------------------------------------------------------------------ giriş: videodan gerçek anlar, numara kırmızı kalemle işaretlenir
SRC = None


def _shot(P, t, d, src, tail, fps=24):
    """Plays the end of a 3D shot under the marker. tail = seconds left when the teaser ends."""
    c = P.c; im = SRC(src, start(src) + max(0, dur(src) - tail - (start(d) + dur(d) - t))); u = (t - start(d)) / dur(d); z = 1.0 + 0.045 * u; c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2); c.clear(hx("#c8c8c8")); c.drawImageRect(im, skia.Rect(0, 0, W, H), LIN) if im else None


def _mark(P, t, t0, x, y, w, h, rot=-3, edge=True):
    """Red marker loop drawn around something by hand."""
    u = lin(t, t0, t0 + 0.26)
    if u <= 0: return
    p = skia.Path(); n = 60; N_ = int(n * 1.12 * u) + 1
    for i in range(N_): a = -2.2 + 2 * math.pi * i / n; k = 1 + 0.045 * math.sin(a * 2 + 1) + 0.07 * i / n; q = (w / 2 * k * math.cos(a), h / 2 * k * math.sin(a)); p.moveTo(*q) if i == 0 else p.lineTo(*q)
    c = P.c; c.save(); c.translate(x, y); c.rotate(rot)
    for col, s in (("#ffffff", 25), (RED, 15))[0 if edge else 1:]: q = pt(col, stroke=s); q.setStrokeCap(skia.Paint.kRound_Cap); q.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(p, q)
    c.restore()


def _arrow(P, t, t0, x0, y0, x1, y1):
    u = lin(t, t0, t0 + 0.16)
    if u <= 0: return
    x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u; a = math.atan2(y1 - y0, x1 - x0)
    for col, s in (("#ffffff", 27), (RED, 16)):
        q = pt(col, stroke=s); q.setStrokeCap(skia.Paint.kRound_Cap); P.c.drawLine(x0, y0, x, y, q); [P.c.drawLine(x, y, x - 42 * math.cos(a + g), y - 42 * math.sin(a + g), q) for g in (-0.62, 0.62)]


def d_t1(P, t): _shot(P, t, "d_t1", "n_tag", 0.05); _mark(P, t, start("d_t1") + 0.14, 640, 440, 520, 350); P.c.restore()
def d_t2(P, t): _shot(P, t, "d_t2", "l_sign", 0.05); _mark(P, t, start("d_t2") + 0.08, 640, 418, 610, 200, -2); P.c.restore()
def d_t3(P, t): s = start("d_t3"); _shot(P, t, "d_t3", "s_turn", 0.05); _arrow(P, t, s + 0.12, 170, 250, 362, 262); _arrow(P, t, s + 0.24, 690, 160, 488, 218); P.c.restore()
def d_t4(P, t): _shot(P, t, "d_t4", "l_take", 0.05); P.c.restore()


def d_list(P, t):
    w = [at(2, a) for a in ("flour", "sugar", "eggs", "butter", "milk")]; listpage(P, t, lambda i: lin(t, w[i] - 0.05, w[i] + 0.25), boxes=lambda i: at(2, "five") - 0.1 + 0.13 * i); m = at(2, "bake"); P.spr("k:happy" if t > at(2, "mom") else "k:write", 270, 700 - 26 * abs(math.sin(7 * t)) * (1 if at(2, "five") - 0.1 < t < at(2, "five") + 0.7 else 0), 400)
    c = pop(t, m - 0.1); q = 1 - sm(t, w[0] - 0.4, w[0] - 0.1)
    if c * q > 0: P.blob([(110, 60), (300, 0), (500, 50), (540, 140), (450, 225), (250, 240), (90, 180)], WHITE); P.circ(300, 262, 11, WHITE, sh=None) if q > 0.5 else None; P.spr("i:cake", 315, 205, 165, k=c)
    for i, (n, sp) in enumerate(ROWS):
        a = pop(t, w[i], 0.34); x = 1090; y = 246 + 78 * i
        if a > 0: P.spr(sp, x + 200 * (1 - sm(t, w[i], w[i] + 0.2)), y, (96, 92, 46, 40, 104)[i], rot=8 - 5 * i, k=a, mid=True)


def d_list2(P, t):
    a, b = at(4, "two"), at(4, "five"); st = start("d_list2"); T_ = {0: a, 4: a + 0.16}
    def marks(i, y):
        if i in T_ and t > T_[i]: k = pop(t, T_[i], 0.22); c = P.c; c.save(); c.translate(645, y - 2); c.scale(k, k); c.drawPath(_tick(), pt(GRN, stroke=15)); c.restore()
        if i not in T_: u = lin(t, st + 0.35 + 0.12 * i, st + 0.6 + 0.12 * i); P.c.drawLine(684, y, 684 + 230 * u, y - 6, pt(RED, stroke=8)) if u else None
    listpage(P, t, lambda i: 1, marks); P.spr("k:sad", 270, 700, 400)
    for i, (n, sp) in enumerate(ROWS):
        y = 246 + 78 * i; f = max(0, t - st - 0.45 - 0.12 * i) if i not in T_ else 0; P.spr(sp, 1090 + 60 * f, y + 1500 * f * f, (96, 92, 46, 40, 104)[i], rot=8 - 5 * i + 200 * f, mid=True)


def _tick(): p = skia.Path(); p.moveTo(-22, 0); p.lineTo(-5, 18); p.lineTo(30, -26); return p


def clock(P, x, y, r, h, face=WHITE):
    P.circ(x, y, r * 1.1, RED); P.circ(x, y, r, face, sh=None)
    for i in range(12): a = math.radians(30 * i); P.c.drawLine(x + r * 0.82 * math.sin(a), y - r * 0.82 * math.cos(a), x + r * 0.93 * math.sin(a), y - r * 0.93 * math.cos(a), pt(INK, stroke=r * (0.06 if i % 3 == 0 else 0.03)))
    for v, L, w in ((h / 12, 0.5, 0.09), (h % 1.0, 0.76, 0.06)): a = 2 * math.pi * v; P.c.drawLine(x, y, x + r * L * math.sin(a), y - r * L * math.cos(a), pt(INK, stroke=r * w))
    P.c.drawCircle(x, y, r * 0.07, pt(RED))


def d_rewind(P, t):
    """The receipt runs backwards; the items jump off it; the clock goes from six to three."""
    s0 = start("d_rewind"); P.bg("#2f6d77", "dots", "#3d8792"); r, c1, s6, go = at(6, "rewind"), at(6, "one", 1), at(6, "six"), at(6, "going"); u = sm(t, r, s6 - 0.3); y = -260 + 900 * u
    P.pic("receipt1_long", 470, y + 80, 430, -1.5); P.rect(470, 742, 620, 120, "#3a3d45", 14); P.c.drawRect(skia.Rect(230, 690, 710, 700), pt("#15161a"))
    IT_ = [("i:choc", 60), ("i:fish", 130), ("i:cereal", 170), ("i:can", 130), ("i:flour_gold", 160), ("i:sprinkles", 140)]
    for i, (n, h) in enumerate(IT_):
        t0 = r + 0.35 + i * 0.42; v = lin(t, t0, t0 + 0.85)
        if 0 < v < 1: d = (-1) ** i; P.spr(n, 470 + d * 420 * v, 420 - 300 * math.sin(math.pi * v) + 330 * v * v, h * 1.1, rot=-d * 300 * v, mid=True)
    k = 1 - 0.0 * u; h = 6 - 3 * sm(t, r, at(6, "party")); hh = h
    if t > go: pass
    clock(P, 990, 235, 150, hh); fl = pop(t, s6)
    if fl: P.label(990, 445, "PARTY AT 6", 44, INK, YEL, -3, fl)
    g = lin(t, go - 0.1, s0 + dur("d_rewind")); i = int(t * 9) % 4; P.spr("k:walk%d" % i if g > 0 else "k:think", 830 + 330 * g, 712, 225)
    P.shop(1190, 560 + 200 * (1 - pop(t, go - 0.5, 0.4)), 210, RED, "SHOP MORE!") if t > go - 0.5 else None


def d_forty(P, t):
    b, f = at(11, "bigger"), at(11, "forty"); g = at(11, "great"); P.bg("#f2c14e", "rays", "#fff2c4"); P.c.drawRect(skia.Rect(0, 600, W, H), pt("#d99a2b")); k = 1 + 0.85 * pop(t, b, 0.5); x = 690
    P.spr("k:pointR" if t > f else "k:shock" if t > b else "k:stand", x - 440, 655, 330); P.spr("i:cart", x + 60, 668, 250 * k)
    names = ["i:can", "i:milk", "i:cookies", "i:cereal", "i:crackers", "i:sugar", "i:gum", "i:can", "i:flour_gold", "i:eggs"]
    for i, n in enumerate(names):
        t0 = b + 0.35 + 0.13 * i; v = lin(t, t0, t0 + 0.35)
        if v > 0: P.spr(n, x - 70 + 62 * (i % 5) + 8 * i % 17, -80 + (430 - 74 * (i // 5)) * v * v, 96, rot=(-1) ** i * 14, mid=True)
    P.spr("i:cart", x + 60, 668, 250 * k, a=0.55) if t > b + 0.6 else None; z = pop(t, f, 0.35)
    if z: [(P.c.save(), P.c.translate(1080, 200), P.c.rotate(4 * math.sin(t * 5)), A.burst(P.c, 6, 9, 186 * z, 14, "#8f1c1c", 0.84), A.burst(P.c, 0, 0, 186 * z, 14, RED, 0.84), P.txt(0, 0, "+40%", 100 * z, WHITE, -6), P.c.restore())]
    if t > g: [P.star(900 + 330 * ((i * 37) % 10) / 10, 90 + 250 * ((i * 53) % 10) / 10, 20 * pop(t, g + 0.06 * i), WHITE, t * 60 + i * 30) for i in range(6)]


def d_study(P, t):
    """Empty drawers. A moth. The number goes in the bin."""
    a, n, td, rl = at(11, "looking"), at(11, "find"), at(11, "today"), at(11, "real"); P.bg("#5f7f6b", "table", "#8a5f3d")
    for i in range(3):
        o = 90 * pop(t, a + 0.3 + 0.45 * i, 0.35); y = 215 + 140 * i; P.rect(960 - 0, y, 360, 132, "#8f98a5", 8); P.rect(960 - o * 0.5, y + 6, 340 + o * 0.5, 112, "#b4bcc8", 8); P.rect(960 - o * 0.5, y - 14, 150, 34, WHITE, 4, sh=None); P.txt(960 - o * 0.5, y - 14, "STUDY", 24, INK); P.rect(960 - o * 0.5, y + 28, 90, 14, "#5c6470", 6, sh=None)
    v = t - a - 1.2
    if 0 < v < 3.4 and t < td: x, y = 900 - 150 * v + 40 * math.sin(6 * v), 200 - 46 * v + 40 * math.sin(4 * v); f = abs(math.sin(16 * v)); [P.blob([(x, y), (x + g * 40, y - 34 * f - 8), (x + g * 46, y + 14), (x + g * 14, y + 18)], "#d9c9a8", sh=(3, 4)) for g in (-1, 1)]; P.rect(x, y + 6, 10, 34, "#7a5f3d", 5, sh=None)
    P.spr("k:shrug" if n < t < td else "k:look", 420 + 90 * sm(t, a, a + 0.8), 690, 470, flip=False) if t < td + 0.1 else None
    if t > td:
        u = sm(t, td, td + 0.4); P.spr("k:pointL", 610, 690, 470); P.rect(250, 610, 190, 200, "#4a525e", 14); P.rect(250, 512, 220, 26, "#66707e", 8); w = lin(t, td + 0.25, td + 0.85); s = 1 - 0.62 * sm(t, td, td + 0.3)
        if w < 1: R_ = random.Random(4); r = 130 * s; cx, cy = 480 - 230 * w, 260 - 300 * math.sin(math.pi * w) * 0.5 + 240 * w * w; P.c.save(); P.c.translate(cx, cy); P.c.rotate(-300 * w); P.poly([(r * R_.uniform(0.75, 1.05) * math.cos(j * 0.45), r * R_.uniform(0.75, 1.05) * math.sin(j * 0.45)) for j in range(14)], RED); P.txt(0, 0, "+40%", 60 * s + 10, WHITE, 10); P.c.restore()
        z = pop(t, rl - 0.12, 0.25); P.pic("receipt1", 960, 330 + 500 * (1 - sm(t, td + 0.6, td + 1.0)), 330, 3)
        if z: P.c.save(); P.c.translate(960, 330); P.c.rotate(-14); q = 2.0 - z if z < 1 else 1; P.c.scale(q, q); P.c.drawRoundRect(skia.Rect(-190, -58, 190, 58), 14, 14, pt("#fff7e8", 225)); P.c.drawRoundRect(skia.Rect(-190, -58, 190, 58), 14, 14, pt(GRN, stroke=11)); P.txt(0, 0, "CHECKED", 66, GRN); P.c.restore()


# ------------------------------------------------------------------ 4.99
def price(P, x, y, w, d, c_, bg="#fff3a8", rot=0, k=1.0, sx=1.0):
    if k <= 0.01: return
    h = w * 0.62; c = P.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k * sx, k); P.rect(0, 0, w, h, bg, 12); c.save(); p = skia.Path(); p.addRoundRect(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), 12, 12); c.clipPath(p); c.drawRect(skia.Rect(-w / 2, -h / 2, w / 2, -h * 0.30), pt(RED)); c.restore()
    f1, f2 = font(h * 0.70), font(h * 0.34); a, b, s = f1.measureText(d), f2.measureText(c_), f2.measureText("$"); q = -(a + b + s) / 2; K = pt(INK); c.drawString("$", q, h * 0.08, f2, K); c.drawString(d, q + s, h * 0.38, f1, K); c.drawString(c_, q + s + a, h * 0.08, f2, K); c.restore()


def hat(P, x, y, s, rot=0, band=RED): P.c.save(); P.c.translate(x, y); P.c.rotate(rot); P.rect(0, 0, 150 * s, 20 * s, INK, 8); P.rect(0, -52 * s, 92 * s, 96 * s, INK, 6); P.rect(0, -18 * s, 92 * s, 20 * s, band, 2, sh=None); P.c.restore()


def d_hat(P, t):
    n, f, h, h2 = at(14, "four"), at(14, "five"), at(14, "tiny"), at(14, "hat"); P.bg("#f3b6c4", "dots", "#ffffff"); y = 380 + 10 * math.sin(t * 5); u = lin(t, f - 0.22, f + 0.12); sx = abs(math.cos(math.pi * u)); five = u > 0.5
    P.legs(640, y + 130, 90, 120, t); arm = pt(INK, stroke=13); tip = sm(t, h2 + 0.05, h2 + 0.25) * (1 - sm(t, h2 + 0.6, h2 + 0.8)); hx_, hy_ = 890 + 40 * tip, y - 30 - 190 * tip
    P.c.drawLine(420, y + 10, 350, y + 90, arm); P.c.drawLine(860, y + 10, hx_, hy_, arm); no = math.sin(t * 22) * 5 if n < t < n + 0.6 else 0
    price(P, 640, y, 470, "5" if five else "4", "00" if five else "99", rot=no + 2 * math.sin(t * 3), sx=max(0.04, sx)); P.eyes(640, y - 118, 27, (0.6 * math.sin(t * 2), 0.2), 0.0) if sx > 0.8 else None
    k = sm(t, h - 0.10, h + 0.16)
    if k: hat(P, 640 + 235 * tip, -120 + (y - 160 + 120) * k - 70 * tip, 0.95, 24 * tip + (1 - k) * 40)


def brain(P, x, y, r, t, look, shut):
    P.blob([(x - r * 1.2, y + r * 0.2), (x - r * 1.1, y - r * 0.6), (x - r * 0.5, y - r * 1.05), (x + r * 0.2, y - r * 1.1), (x + r * 0.9, y - r * 0.8), (x + r * 1.25, y - r * 0.1), (x + r * 1.0, y + r * 0.6), (x + r * 0.3, y + r * 0.9), (x - r * 0.6, y + r * 0.85)], "#f08fa8")
    for a, b, w, h in ((-0.6, -0.55, 0.5, 0.4), (0.15, -0.75, 0.6, 0.4), (0.7, -0.3, 0.4, 0.5), (-0.85, 0.05, 0.4, 0.5), (0.2, 0.45, 0.7, 0.3)): P.c.drawArc(skia.Rect(x + a * r - w * r / 2, y + b * r - h * r / 2, x + a * r + w * r / 2, y + b * r + h * r / 2), 160, 220, False, pt("#c85f7c", stroke=r * 0.07))
    P.eyes(x, y + r * 0.02, r * 0.27, look, shut); P.c.drawArc(skia.Rect(x - r * 0.2, y + r * 0.30, x + r * 0.2, y + r * 0.58), 20, 140, False, pt(INK, stroke=r * 0.06))


def d_brain(P, t):
    l, f, s = at(15, "left"), at(15, "first"), at(15, "stops"); P.bg("#3b4a8c", "dots", "#5163b0"); z = sm(t, l - 0.1, l + 0.2); sh = sm(t, s - 0.45, s)
    c = P.c
    P.rect(890, 390, 620, 400, "#fff3a8", 14); c.drawRect(skia.Rect(580, 190, 1200, 250), pt(RED)); p = skia.Path(); p.moveTo(410, 400); p.lineTo(690, 262); p.lineTo(905, 262); p.lineTo(905, 578); p.lineTo(690, 578); p.close(); P.c.drawPath(p, pt("#ffb52e", int(120 * z * (1 - 0.8 * sh)))); P.txt(660, 350, "$", 100, INK); P.txt(790, 420, "4", 300 + 46 * z, INK); d = sm(t, f, f + 0.4); P.c.saveLayerAlpha(None, int(255 * (1 - 0.72 * d))); P.txt(1045, 370 + 20 * sh, ".99", 150 - 26 * d, INK, 10 * sh); P.c.restore()
    brain(P, 280, 410 + 12 * math.sin(t * 2.4) * (1 - sh) + 20 * sh, 200, t, (0.9, -0.05 + 0.2 * math.sin(t * 8) * (t < l)), sh); P.c.drawLine(180, 560, 160, 650, pt("#f08fa8", stroke=18)); P.c.drawLine(360, 560, 380, 650, pt("#f08fa8", stroke=18))
    if t > s: [P.txt(430 + 46 * i + 10 * math.sin(3 * t + i), 230 - 60 * i, "z", 50 + 22 * i, WHITE, 12, heavy=True) for i in range(3) if t > s + 0.16 * i]


def d_cents(P, t):
    """25 little stores, a wall of tags, then one cent that acts like a quarter."""
    a, ch, sh, m, q, e = at(16, "checked"), at(16, "twentyfive"), at(16, "shoppers"), at(16, "missing"), at(16, "fifteen"), at(16, "cents"); P.bg("#efe3c4", "check", "#dccb9f"); o = sm(t, sh - 0.35, sh + 0.05)
    if o < 1:
        P.c.save(); P.c.translate(-1300 * o, 0); R_ = random.Random(6)
        for i in range(25):
            k = pop(t, ch - 0.1 + 0.035 * i, 0.22); x, y = 640 + (i % 5) * 132, 130 + (i // 5) * 122
            if k: P.c.save(); P.c.translate(x, y); P.c.scale(k, k); P.shop(0, 0, 100, (RED, BLUE, GRN, "#e8862e", PURP)[(i * 7) % 5]); P.c.restore()
        for i in range(22):
            t0 = a + 0.05 * i; v = lin(t, t0, t0 + 0.7)
            if 0 < v < 1: price(P, 640 + 660 * (R_.random()) * v + 40 * v, 420 - 340 * v * R_.uniform(0.2, 1.1) + 200 * v * v, 104, str(R_.randint(1, 9)), "99", rot=360 * v * R_.uniform(-1, 1))
            else: R_.random(); R_.uniform(0, 1); R_.randint(1, 9); R_.uniform(0, 1)
        x, y = 290, 330; P.poly([(150, 720), (180, 500), (290, 460), (400, 500), (430, 720)], "#4a5a78"); P.poly([(262, 470), (318, 470), (290, 600)], RED); P.circ(x, y, 120, "#e6b088"); p = skia.Path(); p.addArc(skia.Rect(x - 126, y - 130, x + 126, y + 110), 180, 180); p.close(); P.cut(p, "#8f8a86", sh=None)
        P.eyes(x, y + 5, 26, (0.7, 0.3 * math.sin(4 * t))); [P.c.drawCircle(x + g * 33, y + 5, 42, pt(INK, stroke=7)) for g in (-1, 1)]; P.rect(430, 600, 150, 190, "#a8743f", 8, -8); P.rect(430, 610, 126, 156, WHITE, 4, -8, sh=None); [P.c.drawLine(384, 570 + 24 * i, 384 + 80 * lin(t, a + 0.3 * i, a + 0.3 * i + 0.3), 566 + 24 * i, pt(BLUE, stroke=6)) for i in range(5)]; P.c.restore()
    if o > 0:
        P.c.save(); P.c.translate(1300 * (1 - o), 0); [P.head(120 + 208 * i, 560 + 10 * math.sin(6 * t + i), 62, i, (0.2, -0.8), 1.0 if t > q else 0) for i in range(6)]
        g = sm(t, m - 0.05, m + 0.15); b = sm(t, q - 0.05, q + 0.5); price(P, 640 - 270 * g, 250, 420, "4", "99", rot=-2)
        if g: r = 74 + 128 * b; P.coin(900, 250 - 10 * abs(math.sin(5 * t)), r * pop(t, m, 0.3), "1¢" if b < 0.5 else "25¢", *(("#d08a4e", "#9a5a2a") if b < 0.5 else ("#ccd2da", "#747c88")), sx=abs(math.cos(math.pi * b)) if 0 < b < 1 else 1)
        if b >= 1: [P.star(900 + 250 * math.cos(a_ + t * 0.4), 250 + 215 * math.sin(a_ + t * 0.4), 22, YEL, t * 50) for a_ in [i * math.pi / 4 for i in range(8)]]
        P.c.restore()


# ------------------------------------------------------------------ göz hizası
def d_estate(P, t):
    """The shelf is an apartment block. The can with the money gets the floor with the view."""
    e, b, p_, s = at(22, "estate"), at(22, "brands"), at(22, "pay"), at(22, "spot"); P.bg("#5fb0b7", None); [P.blob([(x + 14 * t % 40, y), (x + 60, y - 34), (x + 130, y - 18), (x + 190, y + 6), (x + 90, y + 22)], WHITE, sh=None, a=0.8) for x, y in ((40, 90), (1010, 130), (900, 60))]
    P.c.drawRect(skia.Rect(0, 640, W, H), pt("#3f7f6a")); x0, x1 = 400, 880; r_ = 60 * pop(t, e, 0.4); P.rect(640, 390, 500, 530, "#f1efe8", 6); P.poly([(370, 128), (640, 128 - r_ - 2), (910, 128)], RED) if r_ > 1 else None
    G_ = [["i:cookies", "i:crackers", "i:cookies"], None, ["i:sugar", "i:milk", "i:eggs"], ["i:flour_plain", "i:bunny", "i:flour_plain"]]
    for j in range(4):
        y = 150 + 122 * j; hot = j == 1; P.rect(640, y + 54, 470, 104, "#ffe9a8" if hot else "#c4d2d4", 4, sh=None); P.c.drawRect(skia.Rect(392, y + 104, 888, y + 116), pt("#d8302f" if hot else "#9fb0b4"))
        if G_[j]: [P.spr(n, 500 + 140 * i, y + 105, 40 if n == "i:eggs" else 58 if n == "i:bunny" else 86) for i, n in enumerate(G_[j])]
    v = sm(t, s - 0.1, s + 0.45); y1 = 254 + 122
    if t < s + 0.2: P.label(640, 326, "FOR RENT", 48, WHITE, BLUE, -3, pop(t, e + 0.1) * (1 - sm(t, s - 0.05, s + 0.2)))
    m = sm(t, b - 0.1, b + 0.3); cx, cy = lerp(-150, 210, m), 640; cx, cy = lerp(cx, 640, v), lerp(cy, 377, v) - 150 * math.sin(math.pi * v); P.spr("i:flour_gold", cx, cy, 230 - 130 * v); hat(P, cx, cy - 226 + 128 * v, 0.62 - 0.32 * v, 0, YEL)
    P.spr("m:proud" if t > p_ + 0.3 else "m:pointL", 1080, 680, 400); w = sm(t, p_ - 0.05, p_ + 0.35)
    if m > 0.5: x, y = lerp(330, 985, w), 520 - 190 * math.sin(math.pi * w); P.blob([(x - 48, y + 46), (x - 56, y), (x - 24, y - 40), (x + 24, y - 40), (x + 56, y), (x + 48, y + 46)], "#c9a468"); P.txt(x, y + 8, "$", 52, "#5f8f4a")


def d_moved(P, t):
    """Same product, two spots: the line of carts follows the spot, not the product."""
    mv, sp, bg = at(22, "moved"), at(22, "spot", 2), at(22, "bought"); P.bg("#efd9b4", "table", "#c79a5e"); P.rect(400, 330, 560, 520, "#f1efe8", 6); L = (110, 270, 430)
    for j, y in enumerate(L): P.rect(400, y + 50, 530, 142, "#ffe9a8" if j == 1 else "#d3dcdf", 4, sh=None); P.c.drawRect(skia.Rect(124, y + 120, 676, y + 136), pt("#d8302f" if j == 1 else "#9fb0b4"))
    u = [sm(t, mv + 0.55 * i, mv + 0.55 * i + 0.4) for i in range(5)]; ia, ib = 1.0, 2.0
    seq = [(2, 1), (1, 0), (0, 1), (1, 2), (2, 1)]; pa = 2
    for i, (a, b) in enumerate(seq): pa = lerp(a, b, u[i]) if u[i] > 0 else pa
    other = 2 if pa < 1.5 else 3 - pa; y = lerp(L[0], L[2], pa / 2) + 120; hand = 0 < sum(1 for q in u if 0 < q < 1)
    for i in range(3): P.spr("i:cereal", 250 + 150 * i, y, 124)
    if hand: P.arrow([(730, y - 60), (800, y - 60 - 60 * (1 if int(t * 2) % 2 else -1))], RED, 12)
    eye = 1 - min(1, abs(pa - 1)); n = 0.8 + 4.2 * eye
    for i in range(5):
        k = min(1, max(0, n - i)); yy = 610 - 100 * i
        if k > 0.02: P.spr("i:cart", 1010, yy + 20, 104, k=k); P.spr("i:cereal", 1016, yy - 22, 62, k=k, rot=10)
    P.head(840, 560, 44, 1, (-0.9, -0.4 * (pa < 1.2))); P.head(1190, 560, 44, 2, (-0.9, -0.4 * (pa < 1.2)))


# ------------------------------------------------------------------ en fazla sekiz
def d_never(P, t):
    b, a, c = at(33, "buy"), at(33, "told", 2), at(33, "myself"); P.bg("#f29a4a", "rays", "#ffd29a"); P.pic("sign_limit", 420, 300, 470, -2 + 2 * math.sin(2 * t)); P.eyes(420, 122, 30, (0.6, 0.4), 0 if int(t * 1.5) % 4 else 1); [P.c.drawLine(420 + g * 90, 468, 420 + g * 90, 660, pt("#8a5a2a", stroke=20)) for g in (-1, 1)]
    P.spr("k:stand" if t < a else "k:sad", 750, 700, 380); v = sm(t, a - 0.1, a + 0.2)
    if v: P.spr("k:smug", 1130 + 260 * (1 - v), 700, 380); P.poly([(1060, 392), (960, 340), (960, 450)], YEL); P.rect(1070, 394, 30, 42, INK, 6); [P.c.drawArc(skia.Rect(900 - 30 * i, 395 - 46 - 18 * i, 960, 395 + 46 + 18 * i), 145, 70, False, pt(RED, stroke=9)) for i in range(3) if t > a + 0.15 * i]
    if b < t < a: k = pop(t, b); P.c.save(); P.c.translate(420, 300); P.c.scale(k, k); P.c.drawCircle(0, 0, 40, pt(WHITE, 0)); P.c.restore(); P.label(420, 600, "I SAID STOP!", 46, WHITE, INK, 3, k)


def d_limit(P, t):
    v, s, a = at(34, "valuable"), at(34, "sell"), at(34, "limit"); P.bg("#3f7f6a", "table", "#2f5f50"); c = P.c; c.drawRect(skia.Rect(636, 0, 644, 540), pt("#ffffff", 60))
    k = pop(t, start("d_limit") + 0.15); price(P, 330, 200, 330, "1", "25", rot=-2, k=k); P.spr("i:can", 330, 520, 170); g = sm(t, a - 0.1, a + 0.3); price(P, 950, 170, 330, "1", "25", rot=2, k=k); 
    z = pop(t, v - 0.35, 0.4)
    if z:
        for i in range(10): q = 2 * math.pi * i / 10 + t * 0.5; P.star(950 + 200 * math.cos(q), 430 + 130 * math.sin(q), 20 * z, YEL, t * 70)
        P.poly([(890, 326), (890, 270 + 0), (920, 300), (950, 256), (980, 300), (1010, 270), (1010, 326)], YEL) if z > 0.5 and not g else None
    if t > start("d_limit"):
        for side, x, n in ((0, 330, 2), (1, 950, 14)):
            for i in range(n):
                t0 = (s - 0.3 if side else s - 0.1) + (0.09 * i if side else 0.5 * i); q = lin(t, t0, t0 + 0.6)
                if 0 < q: P.spr("i:can", x + (-1 if i % 2 else 1) * (90 + 24 * (i % 5)) * q, 520 - 260 * math.sin(math.pi * min(q, 0.98)) + 140 * q, 74, rot=(1 - q) * 200, mid=True)
    P.spr("i:can", 330, 520, 170); P.spr("i:can", 950, 520, 170 + 20 * sm(t, v - 0.4, v))
    if g: P.label(950, 296, "LIMIT 8", 60, WHITE, RED, -2, pop(t, a))


def octa(x, y, r): return [(x + r * math.cos(math.radians(22.5 + 45 * i)), y + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]


def d_go(P, t):
    st, g = at(34, "stop"), at(34, "go"); P.bg("#8fc9e8", None); P.c.drawRect(skia.Rect(0, 560, W, H), pt("#5a5f68")); [P.c.drawRect(skia.Rect((i * 220 - (t - g) * (900 if t > g else 0)) % 1540 - 160, 632, (i * 220 - (t - g) * (900 if t > g else 0)) % 1540 - 40, 646), pt(YEL)) for i in range(7)]
    P.rect(640, 470, 26, 300, "#7d8590", 4); u = lin(t, g - 0.2, g + 0.12); sx = abs(math.cos(math.pi * u)); c = P.c; c.save(); c.translate(640, 260); c.scale(max(0.04, sx), 1); k = 1 + 0.06 * math.sin(20 * t) * (st < t < st + 0.3)
    if u < 0.5: P.poly(octa(0, 0, 205 * k), WHITE); P.poly(octa(0, 0, 188 * k), RED, sh=None); P.txt(0, 0, "STOP", 106, WHITE)
    else: P.circ(0, 0, 200, WHITE); P.circ(0, 0, 184, "#2f9e58", sh=None); P.txt(0, 0, "GO", 170, WHITE)
    c.restore()
    for i in range(4):
        x0 = -330 * i + 330; x = x0 - 50 if t < g else x0 - 50 + 1500 * (t - g) ** 1.3
        if x > -300: P.spr("i:cart", x, 705, 190); P.spr("i:can", x + 10, 600, 90, rot=8); P.head(x - 120, 560, 36, i, (0.9, 0))


def d_gone(P, t):
    r, tw, g, k_ = at(36, "right"), at(36, "twenty"), at(36, "gone"), at(36, "know"); P.bg("#6b4a8c", "dots", "#8461a8"); f = font(44, False); c = P.c; P.rect(930, 330, 440, 600, "#fbfaf5", 4, 2); P.txt(930, 100, "SHOP MORE!", 50, INK, 2)
    rows = [("SPRINKLES", "4.99"), ("GOLDEN CLOUD", "5.49"), ("PEACHES x8", "10.00")]
    for i, (a, b) in enumerate(rows):
        if t > r - 0.4 + 0.3 * i: P.c.drawString(a, 730, 200 + 74 * i, font(34, False), pt(INK)); P.c.drawString(b, 1132 - font(38).measureText(b), 200 + 74 * i, font(38), pt(INK))
    if t > g - 0.4: c.drawLine(730, 385, 1132, 390, pt(INK, stroke=5)); P.txt(960, 470, "$20.48", 92 * pop(t, g - 0.4), RED, 2)
    v = max(0, t - tw); x, y = 330 + 50 * v, 300 - 210 * v; fl = math.sin(t * 22) * 26
    if x < 1500: [P.blob([(x + q * 70, y - 20), (x + q * 170, y - 100 - fl), (x + q * 250, y - 40 - fl), (x + q * 200, y + 20 - fl), (x + q * 80, y + 34)], WHITE) for q in (-1, 1)] if v > 0 else None; P.rect(x, y, 230, 106, "#8fc48a", 6, 4 * math.sin(6 * t)); P.txt(x, y, "$20", 62, "#2f6b45")
    P.spr("k:walk%d" % (int(t * 7) % 4) if t < k_ else "k:happy", 330, 700, 330)


# ------------------------------------------------------------------ küçülen kutu
def d_diet(P, t):
    d, b = at(39, "diet"), at(39, "put"); P.bg("#9fd0ee", "table", "#6fa8cc"); u = sm(t, b, d + 0.25); run = t * 16 if t < d + 0.5 else 0; P.rect(560, 640, 620, 40, "#3a3d45", 18); [P.c.drawLine(280 + (i * 80 - t * 420) % 560, 624, 300 + (i * 80 - t * 420) % 560, 624, pt("#80858f", stroke=5)) for i in range(7)]; P.rect(850, 480, 26, 330, "#7d8590", 6); P.rect(836, 330, 110, 70, "#17181d", 10); P.txt(836, 330, "DIET", 32, "#5dff9a")
    j = abs(math.sin(run * 0.5)) * 16; P.legs(560, 540 - j, 40, 76, t * 1.6); P.spr("i:cereal", 560, 560 - j, 390, sx=1 - 0.62 * u, rot=4); [P.blob([(560 + (170 + 40 * q) * (1 - 0.5 * u), 190 + 60 * q + 60 * ((t * 2 + q * 0.3) % 1)), (572 + (170 + 40 * q) * (1 - 0.5 * u), 214 + 60 * q + 60 * ((t * 2 + q * 0.3) % 1)), (548 + (170 + 40 * q) * (1 - 0.5 * u), 214 + 60 * q + 60 * ((t * 2 + q * 0.3) % 1))], "#4aa3df", sh=None) for q in range(3)]
    price(P, 1080, 240, 290, "5", "79", rot=3); P.eyes(1080, 130, 22, (-0.8, 0.5)); P.spr("m:evil", 165, 700, 340)


def d_pepper(P, t):
    """Everyone looks at the price; the weight sits in the dark; then pepper shrinks and nobody notices."""
    pr, w, pe, sm_, mi = at(40, "price"), at(40, "weight"), at(40, "pepper"), at(40, "smaller"), at(40, "missed"); P.bg("#e8d3a8", "check", "#d6ba82"); o = sm(t, at(40, "when") - 0.25, at(40, "when") + 0.15)
    if o < 1:
        P.c.save(); P.c.translate(0, -760 * o); P.rect(640, 330, 640, 500, "#1766b0", 16); P.txt(640, 135, "QUACK-O'S", 70, WHITE); bt = max(0, 1 - abs(t - pr - 0.12) / 0.22); price(P, 640, 320, 380 * (1 + 0.10 * bt), "5", "79"); P.c.saveLayerAlpha(None, 95 if t < w else 240); hd = at(40, "hardly"); P.txt(812, 536 - (16 * abs(math.sin(8 * (t - hd))) if hd < t < w + 0.2 else 0), "NET WT 12 OZ", 30, WHITE); P.c.restore(); R_ = random.Random(1)
        if t > w - 0.1: k = pop(t, w - 0.1); P.c.drawArc(skia.Rect(700, 480, 780, 560), 180, 90, False, pt("#cfe0f0", stroke=3)); [P.c.drawLine(960, 566, 960 - 60 * math.cos(a) * k, 566 - 60 * math.sin(a) * k, pt("#cfe0f0", stroke=3)) for a in (0.1, 0.5, 0.9, 1.3)]; [P.c.drawArc(skia.Rect(960 - r, 566 - r, 960 + r, 566 + r), 180, 90, False, pt("#cfe0f0", stroke=2.5)) for r in (22, 40, 58)]
        for i in range(4): u = sm(t, start("d_pepper") + 0.05 + 0.18 * (i % 2), start("d_pepper") + 0.75 + 0.18 * (i % 2)); x = (90, 235, 1045, 1190)[i] + (1 - u) * (-320 if i < 2 else 320); P.head(x, 590 - 9 * abs(math.sin((9 if u < 1 else 3.2) * t + i)), 54, i, (0.9 if i < 2 else -0.9, -1.0 if t > pr - 0.3 else 0))
        P.c.restore()
    if o > 0:
        P.c.save(); P.c.translate(0, 760 * (1 - o)); z = 1 - 0.26 * sm(t, sm_ - 0.1, sm_ + 0.35); x = 640; hh = 330 * z; y = 440
        P.rect(x, 470, 1280, 60, "#b98a5a", 4); P.c.save(); P.c.translate(x, y); P.c.scale(0.5 + 0.5 * z, z); P.rect(0, -150, 210, 300, "#23262e", 14); P.rect(0, -312, 170, 40, RED, 10); P.rect(0, -150, 210, 110, WHITE, 0, sh=None); P.txt(0, -150, "PEPPER", 48, INK); P.c.restore()
        if t > sm_: q = 1 - lin(t, sm_ + 0.6, sm_ + 1.2); P.c.saveLayerAlpha(None, int(200 * max(q, 0.35))); pa = pt(INK, stroke=4); P.c.drawRoundRect(skia.Rect(x - 108, y - 335, x + 108, y), 14, 14, pa); P.c.restore()
        for i in range(9):
            hx_ = (i * 160 + (t - pe) * 150) % 1440 - 80; no = i == 4 and t > mi - 0.4; P.head(hx_, 590 + 6 * math.sin(9 * t + i), 50, i, (0.9, 0) if not no else (0, -1.0), 1.0 if no else 0)
        P.c.restore()


def tagpage(P, z=1.0, look=0): P.bg("#d3dcdf"); P.pic("tag_cereal", 640, 360, 1010)


def d_unit(P, t):
    """Inside the tag itself: the lens finds the corner."""
    u, o = at(41, "unit"), at(41, "ounce"); tagpage(P); v = sm(t, start("d_unit") + 0.15, u + 0.15); x, y = lerp(420, 985, v), lerp(250, 560, v); x, y = lerp(420, 930, v), lerp(250, 470, v)
    def big(p): p.rect(x, y, 600, 600, "#fff3a8", 0, sh=None); p.txt(x, y - 44, "48¢", 150, INK); p.txt(x, y + 72, "PER OZ", 62, INK)
    P.lens(x, y, 150 + 40 * pop(t, u + 0.1, 0.4), (lambda p: tagpage(p)) if v < 0.9 else big, 1.8 if v < 0.9 else 1.0, (lerp(420, 928, v), lerp(250, 623, v)) if v < 0.9 else (x, y))
    k = pop(t, o - 0.1); P.spr("i:cereal", 250, 620, 230, k=pop(t, at(41, "pay"), 0.3)) if t > at(41, "pay") else None
    if k: P.poly([(420, 520), (480, 500), (540, 520), (540, 590), (480, 612), (420, 590)], "#e8b04a"); P.txt(480, 560, "1 OZ", 34, INK)


def d_flex(P, t):
    b, l, c_ = at(42, "big"), at(42, "little"), at(42, "cant"); P.bg("#e85d4a", "rays", "#ffb199"); k = 1 + 0.45 * pop(t, b - 0.25, 0.4) * (1 - sm(t, l, l + 0.3)) + (-0.18) * sm(t, l, l + 0.3); P.spr("i:cereal", 430, 660, 340 * (0.8 + 0.2 * k), sx=0.85 * k); w = 150 * k
    for g in (-1, 1): p = skia.Path(); p.moveTo(430 + g * w, 440); p.quadTo(430 + g * (w + 110), 470, 430 + g * (w + 90), 350); p.lineTo(430 + g * (w + 40), 300); P.c.drawPath(p, pt("#1766b0", stroke=40 + 18 * k)); P.circ(430 + g * (w + 36), 290, 34, "#ffd12e")
    P.legs(960, 580, 40, 90, 0); q = pop(t, l - 0.1); P.rect(960, 500, 330, 170, "#fff3a8", 12); P.txt(960, 478, "48¢", 84, INK); P.txt(960, 548, "PER OZ", 34, INK); P.eyes(960, 392, 22, (-0.9, -0.2 if t < l else 0), 0.35); P.arrow([(1160, 230), (1050, 370)], WHITE, 12, sm(t, l, l + 0.3)) if t > l else None


# ------------------------------------------------------------------ süt
def d_map(P, t):
    """The store from above. Two reasons on one scale."""
    c1, tr, fr, ar, mo = at(45, "milk"), at(45, "truck"), at(45, "fridges"), at(45, "argue"), at(45, "more"); P.bg("#2a4f86", "dots", "#37609c"); o = sm(t, at(45, "people") - 0.2, at(45, "people") + 0.25); s0 = start("d_map")
    if o < 1:
        P.c.save(); P.c.translate(-1300 * o, 0); P.rect(640, 410, 760, 520, "#f3ead2", 10); P.rect(640, 176, 720, 50, "#cfe6f2", 4, sh=None); P.txt(420, 176, "MILK" if t < fr else "FRIDGES", 40, BLUE); [P.rect(400 + 160 * i, 390, 54, 260, ("#e9a13a", RED, GRN, PURP)[i], 6) for i in range(4)]; P.rect(640, 668, 150, 18, "#8f98a5", 3, sh=None)
        q = sm(t, s0 - 0.1, c1 - 0.1); pts = [(640, 650), (640, 560), (320, 560), (320, 220), (480, 220), (480, 560), (720, 560) if False else (560, 560), (560, 215)]; p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*z) for z in pts[1:]]; m = skia.PathMeasure(p, False); d = skia.Path(); L = m.getLength(); m.getSegment(0, L * q, d, True); pn = pt(RED, stroke=9); pn.setPathEffect(skia.DashPathEffect.Make([22, 16], 0)); P.c.drawPath(d, pn); g, _ = m.getPosTan(L * q); P.spr("k:walk%d" % (int(t * 8) % 4), g.fX, g.fY + 20, 110)
        if t > c1 - 0.2: x = 1420 - 470 * sm(t, c1 - 0.2, tr); y = 92; P.rect(x, y, 260, 92, WHITE, 8); P.txt(x + 14, y, "COLD", 48, BLUE); P.rect(x - 168, y + 10, 84, 74, BLUE, 10); P.rect(x - 184, y - 2, 40, 30, "#cfe6f2", 4, sh=None); [P.circ(x + dx, y + 50, 19, INK) for dx in (-170, -60, 80)]
        if t > tr: [P.spr("i:milk", 860 - 58 * i, 100 + 90 * lin(t, tr + 0.2 * i, tr + 0.2 * i + 0.35), 74, k=1 if t > tr + 0.2 * i else 0) for i in range(4)]
        P.c.restore()
    if o > 0:
        P.c.save(); P.c.translate(1300 * (1 - o), 0); a = 9 * math.sin(3.2 * (t - ar)) * (1 - 0.6 * sm(t, mo, mo + 0.4)); P.poly([(600, 640), (680, 640), (652, 250), (628, 250)], "#c9a13c"); P.rect(640, 650, 300, 34, "#a8812a", 8); P.c.save(); P.c.translate(640, 250); P.c.rotate(a); P.rect(0, 0, 720, 22, "#c9a13c", 8); P.c.restore()
        for g, tx, n in ((-1, "LONG WALK", "k:walk1"), (1, "COLD TRUCK", "i:milk")): x = 640 + g * 340 * math.cos(math.radians(a)); y = 250 + g * 340 * math.sin(math.radians(a)); P.c.drawLine(x, y, x - 90, y + 200, pt(INK, stroke=4)); P.c.drawLine(x, y, x + 90, y + 200, pt(INK, stroke=4)); P.rect(x, y + 208, 230, 20, "#a8812a", 8); P.spr(n, x, y + 202, 150); P.label(x, y + 252, tx, 34, WHITE, RED if g < 0 else BLUE)
        P.circ(640, 250, 24, "#a8812a"); P.c.restore()


# ------------------------------------------------------------------ kasa
def d_uk(P, t):
    c0, aw, pk, sv, fe = at(52, "clear"), at(52, "away"), at(52, "packs"), at(52, "seventeen"), at(52, "fewer"); P.bg("#c9b6e4", "check", "#b39ad6"); o = sm(t, at(52, "people") - 0.3, at(52, "people") + 0.1)
    if o < 1:
        P.c.save(); P.c.translate(0, -760 * o); P.rect(700, 610, 1000, 170, "#ece8df", 10); P.c.drawRect(skia.Rect(200, 560, 1200, 584), pt(RED)); P.rect(700, 520, 1000, 26, "#3a3d45", 8); v = sm(t, aw - 0.35, aw + 0.35); R_ = random.Random(2)
        for i in range(16): x = 330 + 100 * (i % 8); y = 505 - 92 * (i // 8); P.spr(("i:choc", "i:gum", "i:cookies", "i:choc")[(i * 3) % 4], x - 1100 * v * (1 - 0.03 * (i % 8)), y - 100 * math.sin(math.pi * min(1, v)) * R_.random(), 74 if (i * 3) % 4 == 2 else 44, rot=-160 * v * R_.random())
        P.spr("m:pointL", 1090 - 900 * v, 520, 330) if v < 1 else None; b = at(52, "britain"); k = pop(t, b - 0.1); P.label(330, 130, "BRITAIN", 60, WHITE, BLUE, -4, k); [P.c.drawRect(skia.Rect(0, 0, 0, 0), pt(RED)) for _ in ()]; P.c.restore()
    if o > 0:
        P.c.save(); P.c.translate(0, 760 * (1 - o)); R_ = random.Random(11); off = set(R_.sample(range(100), 17)); n = 0
        for i in range(100):
            x, y = 385 + 56.5 * (i % 10), 84 + 62 * (i // 10); f = 0
            if i in off: n += 1; f = max(0, t - sv - 0.05 * n)
            yy = y + 900 * f * f; P.rect(x, yy, 47, 50, (PURP, "#ff6fa5", "#e8862e", "#3c7bd0")[(i * 7 + i // 10) % 4], 7, 260 * f, sh=(3, 4)); P.c.drawRect(skia.Rect(x - 23, yy - 5, x + 23, yy + 5), pt("#ffffff", 150)) if f == 0 else None
        P.label(1100, 330, "-17%", 96, WHITE, RED, 5, pop(t, fe - 0.1)); P.spr("k:up" if t > fe else "k:stand", 175, 700, 370); P.c.restore()


def d_proof(P, t):
    n, h = at(52, "perfect"), at(52, "good"); P.bg("#5a3d86", "rays", "#7a58ad"); c = P.c
    for a0, col in ((180, "#c8566f"), (240, YEL), (300, "#3f8a5b")): p = skia.Path(); p.addArc(skia.Rect(290, 170, 990, 870), a0, 59); p.arcTo(skia.Rect(430, 310, 850, 730), a0 + 59, -59, False); p.close(); P.cut(p, col)
    for s, x, y, r_ in (("NO IDEA", 396, 382, -60), ("GOOD HINT", 640, 238, 0), ("PROOF", 884, 382, 60)): P.txt(x, y, s, 34, WHITE if s != "GOOD HINT" else INK, r_)
    v = -80 + 118 * sm(t, start("d_proof") + 0.1, n) - 34 * sm(t, h - 0.5, h) + 2.5 * math.sin(14 * t); c.save(); c.translate(640, 520); c.rotate(v); P.poly([(-15, 0), (15, 0), (3, -205), (-3, -205)], WHITE); c.restore(); P.circ(640, 520, 38, INK); P.spr("k:think" if t < h else "k:smug", 150, 700, 330)


# ------------------------------------------------------------------ beş kural
def d_rules(P, t):
    """The list turns over; a pencil writes the five rules."""
    s0 = start("d_rules"); P.bg("#cfa876", "check", "#bf9460"); R_ = [("1", "Round up", at(64, "round")), ("2", "Look down", at(64, "look")), ("3", "MY number", at(64, "my")), ("4", "Price per ounce", at(64, "check")), ("5", "Touch nothing", at(64, "checkout"))]; tw, tf = at(63, "wrote"), at(63, "five"); u = sm(t, at(63, "over") - 0.55, at(63, "over") + 0.1); sx = math.cos(math.pi * u); c = P.c
    c.save(); c.translate(560, 360); c.scale(max(0.03, abs(sx)), 1); c.translate(-560, -360)
    if sx > 0: notebook(P, 560, 360, 760, 670); [P.txt(470, 230 + 84 * i, n, 56, INK, heavy=False) for i, (n, _) in enumerate(ROWS)]
    else:
        notebook(P, 560, 360, 760, 670, title=""); pen = None; q = lin(t, tw - 0.1, tw + 0.6); c.save(); c.clipRect(skia.Rect(400, 40, 420 + 290 * q, 150)); P.txt(560, 98, "5 RULES", 62, RED); c.restore(); pen = (420 + 280 * q, 112 + 8 * math.sin(40 * t) * (q < 1)) if q > 0 else None
        for i in range(5): z = pop(t, tf - 0.05 + 0.13 * i, 0.26); P.c.drawCircle(300, 205 + 100 * i, 32 * z, pt("#d9cba6", stroke=6)) if z > 0 else None
        for i, (n, s, t0) in enumerate(R_):
            y = 205 + 100 * i
            if t > t0 - 0.05:
                P.circ(300, y, 34 * pop(t, t0 - 0.05), (RED, BLUE, GRN, "#e8862e", PURP)[i]); P.txt(300, y, n, 44, WHITE); f = font(56, False); w = f.measureText(s); q = lin(t, t0, t0 + 0.55); c.save(); c.clipRect(skia.Rect(350, y - 60, 356 + w * q, y + 60)); c.drawString(s, 356, y + 20, f, pt(INK)); c.restore(); pen = (356 + w * q, y + 14 + 8 * math.sin(40 * t) * (q < 1))
    c.restore()
    if sx < 0 and pen: x, y = pen; c.save(); c.translate(x, y); c.rotate(-52); P.poly([(0, 0), (34, -13), (34, 13)], "#f1d3a4", sh=(4, 6)); P.rect(150, 0, 232, 27, YEL, 2); P.rect(278, 0, 34, 27, "#f08fa8", 5); P.poly([(0, 0), (11, -4), (11, 4)], INK, sh=None); c.restore()
    k = [i for i, r in enumerate(R_) if t > r[2] - 0.05]; j = k[-1] if k else -1; x, y = 1110, 330; z = pop(t, R_[j][2], 0.3) if j >= 0 else 0
    if j == 0: price(P, x, y - 40, 230, "5", "00", rot=4, k=z); hat(P, x + 90, y - 190, 0.5, 24)
    elif j == 1: P.spr("i:flour_plain", x, y + 60, 200, k=z); P.arrow([(x - 90, y - 230), (x - 90, y - 110)], RED, 15, z if z < 1 else 1); P.spr("i:bunny", x + 90, y + 66, 90, k=z)
    elif j == 2: P.pic("sign_limit", x, y - 40, 230, 4, z); P.c.drawLine(x - 110, y - 130, x - 110 + 220 * min(1, z), y + 50, pt(INK, stroke=16))
    elif j == 3: P.rect(x, y - 30, 230, 120, "#fff3a8", 10, 3); P.txt(x, y - 30, "¢ / OZ", 58 * z, INK, 3)
    elif j == 4: P.spr("i:choc", x, y - 10, 100, k=z); P.c.drawCircle(x, y - 60, 118 * z, pt(RED, stroke=20)); P.c.drawLine(x - 82 * z, y - 60 - 82 * z, x + 82 * z, y - 60 + 82 * z, pt(RED, stroke=20))
    P.spr("k:write", 1110, 705, 280)


# ------------------------------------------------------------------ rövanş
def d_slow(P, t):
    sl, so, sp, ne, dp = at(71, "slow"), at(71, "slower"), at(71, "spend"), at(71, "newer"), at(71, "depends"); P.bg("#d9825b", "dots", "#e79a76"); c = P.c; a = t * (30 if t > sl else 160); P.rect(300, 400, 460, 420, "#6b3f28", 20); P.circ(280, 400, 170, "#17181d", sh=None)
    c.save(); c.translate(280, 400); c.rotate(a); [c.drawCircle(0, 0, r, pt("#3a3d45", stroke=3)) for r in (90, 115, 140, 158)]; c.drawCircle(0, 0, 60, pt(RED)); P.txt(0, -30, "SLOW", 24, WHITE); c.drawCircle(0, 0, 9, pt(WHITE)); c.restore(); c.drawLine(490, 230, 470, 330, pt("#c9ccd2", stroke=15)); c.drawLine(470, 330, 390, 420, pt("#c9ccd2", stroke=13)); P.circ(490, 230, 26, "#c9ccd2")
    o = sm(t, ne - 0.2, ne + 0.25); P.c.save(); P.c.translate(760 * o, 0); P.c.drawRect(skia.Rect(560, 600, 1300, 612), pt("#a85a38")); q_ = 1 - sm(t, sl - 0.25, sl + 0.05); P.rect(900, 330 - 700 * (1 - q_), 300, 390, "#f3e6c4", 4, 4) if q_ > 0 else None; P.txt(900, 210 - 700 * (1 - q_), "OLD STUDY", 42, RED, 4) if q_ > 0 else None; [c.drawLine(790, 262 + 34 * j - 700 * (1 - q_), 1004 - 40 * (j % 3), 268 + 34 * j - 700 * (1 - q_), pt("#b9a77c", stroke=7)) for j in range(7)] if q_ > 0 else None
    for i in range(3):
        x = 1230 - 190 * i - 34 * (t - sl); k = pop(t, sl + 0.12 * i)
        if k: P.circ(x + 30, 540, 58 * k, ("#c79a5e", "#a8743f", "#d9b06a")[i]); c.drawArc(skia.Rect(x, 510, x + 60, 570), 0, 300, False, pt("#7a4a26", stroke=7)); P.rect(x, 588, 150, 28, "#e6c79a", 14); P.head(x - 72, 534, 34, i, (-0.6, 0)); n = 1 + int(3 * lin(t, sp - 0.2, sp + 1.0)) if t > sp - 0.2 else 0; [P.spr(("i:can", "i:cookies", "i:milk", "i:sugar")[q], x + 30, 486 - 56 * q, 62, rot=(-1) ** q * 8) for q in range(n)]
    P.c.restore()
    if o > 0:
        P.c.save(); P.c.translate(760 * (1 - o), 0)
        for i, (s, col) in enumerate((("YES", GRN), ("NO", RED), ("SOMETIMES", BLUE))): k = pop(t, ne + 0.12 + 0.24 * i); x, y = 700 + 180 * i, 250 + 26 * (i % 2); P.rect(x, y, 200, 260, WHITE, 6, -8 + 8 * i) if k else None; [c.drawLine(x - 66, y - 80 + 22 * j, x + 66 - 30 * (j % 2), y - 80 + 22 * j, pt("#b9bec8", stroke=6)) for j in range(4)] if k else None; P.label(x, y + 60, s, 34, WHITE, col, -8 + 8 * i, k)
        P.spr("k:shrug" if t > dp - 0.2 else "k:think", 900, 710, 285); P.c.restore()


def d_sugar(P, t):
    """Two bags, two tiny numbers: this time the small one wins."""
    u2, w, k_, two = at(72, "usually", 2), at(72, "wasnt"), at(72, "knew"), at(72, "two"); P.bg("#f3c6d6", "table", "#d98ba6"); g = sm(t, w - 0.1, w + 0.3); P.spr("i:sugar", 400, 560, 400, rot=-6 * g); P.spr("i:sugar", 850, 560, 235, k=1 + 0.12 * pop(t, k_, 0.3))
    price(P, 400, 632, 220, "5", "28"); price(P, 850, 630, 220, "2", "49", k=1 + 0.12 * pop(t, two, 0.3)); x = lerp(400, 850, sm(t, w, k_ - 0.1)); R_ = 104
    def small(p, q, s, b): p.rect(q, 300, 230, 130, "#fff3a8", 8, sh=None); p.txt(q, 282, s, 62, INK); p.txt(q, 334, "PER OZ", 26, INK)
    if x < 625: P.lens(400, 250, R_, lambda p: small(p, 400, "4.4¢", 0), 0.95, (400, 300)); P.txt(560, 120, "?", 90 * (u2 < t < w), RED, 8) if u2 < t < w else None
    else: P.lens(850, 190, R_, lambda p: small(p, 850, "3.9¢", 0), 0.95, (850, 300)); [P.star(850 + 190 * math.cos(a + t), 420 + 160 * math.sin(a + t), 20 * pop(t, k_), YEL, t * 60) for a in [i * math.pi / 3 for i in range(6)]] if t > k_ else None
    if t > w: c = P.c; kk = pop(t, w); c.drawLine(300, 270, 300 + 200 * kk, 270 + 230 * kk, pt(RED, stroke=20)); c.drawLine(500, 270, 500 - 200 * kk, 270 + 230 * kk, pt(RED, stroke=20))
    P.spr("k:happy" if t > k_ else "k:think", 1120, 700, 380)


# ------------------------------------------------------------------ son numara
def jar(P, x, y, s, u, rot=0):
    c = P.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); P.rect(0, 0, 230, 300, "#dff0f4", 40, a=0.75); c.save(); p = skia.Path(); p.addRoundRect(skia.Rect(-104, -138, 104, 140), 32, 32); c.clipPath(p, skia.ClipOp.kIntersect, True); n = int(34 * u); [P.coin(-80 + 40 * (i % 5) + (18 if (i // 5) % 2 else 0), 118 - 32 * (i // 5), 23, "¢", "#ffcf4a", "#b8862a") for i in range(n)]; c.restore(); P.rect(0, -158, 180, 34, "#8a5a34", 8); c.drawLine(-84, -100, -84, 70, pt("#ffffff", 180, 12)); c.restore()


def d_aus(P, t):
    ta, ti, un, wo, sa, el = at(87, "taught"), at(87, "tiny"), at(87, "unit"), at(87, "worked"), at(87, "saving"), at(87, "eleven"); P.bg("#e9a35a", "rays", "#ffcf9a"); o = sm(t, at(87, "by") - 0.2, at(87, "by") + 0.2); c = P.c
    if o < 1:
        c.save(); c.translate(-1300 * o, 0); k = pop(t, at(87, "australia") - 0.2, 0.4); c.save(); c.translate(760, 330); c.scale(k, k); P.blob([(-330, 40), (-350, -40), (-270, -90), (-200, -110), (-150, -190), (-60, -200), (-30, -150), (30, -170), (60, -110), (120, -230), (160, -160), (220, -90), (300, 10), (310, 100), (240, 200), (150, 230), (90, 170), (20, 110), (-100, 120), (-190, 190), (-290, 170)], "#c8622f"); P.blob([(170, 270), (230, 262), (222, 310), (190, 318)], "#c8622f"); c.restore()
        if t > ta - 0.2: z = pop(t, ta - 0.2); P.rect(760, 300, 430, 260, "#2f5f50", 10) if z > 0.3 else None; P.txt(760, 230, "$5.79", 78, WHITE); P.txt(760, 340, "48¢ PER OZ", 34 + 26 * sm(t, ti, ti + 0.3), YEL if t > ti else WHITE); P.c.drawOval(skia.Rect(570, 295, 950, 385), pt(YEL, stroke=8)) if t > un else None
        P.head(1110, 330, 62, 4, (-0.9, 0)); P.c.drawLine(1060, 420, 965, 350, pt("#8a5a34", stroke=12)); up = 1 if t > wo else 0; [P.head(150 + 190 * i, 590 - 26 * abs(math.sin(8 * t + i)) * up, 56, i, (0.3, -0.9), up) for i in range(6)]; c.restore()
    if o > 0:
        c.save(); c.translate(1300 * (1 - o), 0); u = lin(t, sa - 0.5, el + 0.7); jar(P, 830, 380, 1.45, u); z = el - 0.1; P.pic("receipt1", 390, 350, 360, -3); cu = sm(t, sa, sa + 0.5)
        if cu: c.save(); c.translate(390 - 60 * cu, 640 + 30 * cu); c.rotate(-3 - 12 * cu); P.rect(0, 0, 360, 64, "#fbfaf5", 2); c.restore(); P.rect(390, 640, 380, 74, "#e9a35a", 0, sh=None) if False else None
        for i in range(9): v = lin(t, sa + 0.16 * i, sa + 0.16 * i + 0.5); P.coin(lerp(440, 830, v), lerp(560, 200, v) - 180 * math.sin(math.pi * v), 24, "¢", "#ffcf4a", "#b8862a") if 0 < v < 1 else None
        P.label(1100, 600, "11-13%", 76, WHITE, GRN, 4, pop(t, el)); c.restore()


def d_reinv(P, t):
    """The jar tips over into the cart."""
    re, ri, ca, mo = at(88, "receipts"), at(88, "putting"), at(88, "cart"), at(88, "more"); P.bg("#3f7f8c", "table", "#2f606b"); u = sm(t, ri - 0.2, ri + 0.5); P.spr("i:cart", 860, 690, 300); left = 1 - lin(t, ri + 0.3, ca + 0.2); jar(P, 460 + 60 * u, 330 - 60 * u, 1.05, left, 112 * u)
    for i in range(18):
        t0 = ri + 0.35 + 0.1 * i; v = lin(t, t0, t0 + 0.45)
        if 0 < v < 1: P.coin(690 + 150 * v, 300 + 260 * v * v, 24, "¢", "#ffcf4a", "#b8862a")
    names = ["i:cookies", "i:choc", "i:can", "i:crackers", "i:milk", "i:gum", "i:cereal", "i:can"]
    for i, n in enumerate(names):
        k = pop(t, ca - 0.5 + 0.2 * i, 0.3)
        if k: P.spr(n, 780 + 58 * (i % 4), 520 - 78 * (i // 4), 92 if n not in ("i:choc", "i:gum") else 46, rot=(-1) ** i * 10, k=k)
    P.spr("i:cart", 860, 690, 300, a=0.5)
    if t < ri: v = sm(t, re - 0.9, re); P.lens(860, 300, 130, lambda p: p.pic("receipt1", 860, 300, 420, sh=False), 1.5, (860, 240 + 160 * v))
    P.spr("k:shock" if t > ri + 0.5 else "k:look", 160, 700, 390); P.spr("m:evil", 1160, 700, 380, k=pop(t, mo - 0.2)) if t > mo - 0.2 else None


def draw(name, c, t): P = Page(c, t); c.save(); globals()[name](P, t); c.restore(); grain(c)


if __name__ == "__main__":
    import sys, time
    out, cols = sys.argv[1], 5; names = [n for n in X.ORDER if n[:2] == "d_"] if len(sys.argv) < 3 else sys.argv[2].split(); fr = (0.12, 0.38, 0.62, 0.84, 0.97); w, h = 420, 236; S = skia.Surface(cols * w, len(names) * h); C = S.getCanvas(); t0 = time.time()
    for j, n in enumerate(names):
        for i, u in enumerate(fr): q = skia.Surface(W, H); draw(n, q.getCanvas(), start(n) + dur(n) * u); C.drawImageRect(q.makeImageSnapshot(), skia.Rect.MakeXYWH(i * w, j * h, w, h), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); C.drawString(n, i * w + 6, j * h + 16, font(14), pt("#ff00aa"))
    S.makeImageSnapshot().save(out, skia.kJPEG, 88) if hasattr(skia, "kJPEG") else None; print("%.2f sn/kare" % ((time.time() - t0) / len(names) / len(fr)))
