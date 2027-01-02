"""Kesme kâğıt 2B sayfalar (1280x720). draw(ad, t) -> skia.Image; t çekimin kendi zamanı. Figürler story.py'deki zz_cut çiziminden ($L5_CUT) yeşil fon silinerek alınır."""
import glob, math, os, random, sys
import numpy as np, skia
HERE = os.path.dirname(os.path.realpath(__file__)); MK = os.path.join(HERE, "..", "market-tricks"); sys.path[:0] = [MK]
import paper as PP  # noqa: E402
from art import hx, pt, text  # noqa: E402
sys.path.insert(0, HERE); sys.modules.pop("shots", None)
import shots as X  # noqa: E402
import art5  # noqa: E402
W, H, sm, lin, lerp, pop, boil = 1280, 720, PP.sm, PP.lin, PP.lerp, PP.pop, PP.boil; INK, RED, YEL, CREAM, WHITE = PP.INK, PP.RED, PP.YEL, PP.CREAM, PP.WHITE
NAVY, MAR, GOLD, SKY, SAND, GRN = "#1f2c56", "#74283a", "#c8963a", "#8cc6dc", "#f0dcae", "#4f8f6a"; GEN = os.path.expanduser("~/town-story-engine/assets/generated/cg_"); CUT = os.environ.get("L5_CUT", "/tmp/claude-0/s/413832936471/scratchpad/l5/cut")
CP = ["stand", "think", "cheer", "shock", "sad", "shrug", "right", "left", "drive", "up", "read", "p_arms", "p_read", "p_point", "w_cheer", "c_up"]; NAMES = {}


def key(i):
    """Yeşil fonu siler."""
    f = "%s/zz_cut_%04d.png" % (CUT, i + 1); o = "%s/k_%02d.png" % (CUT, i)
    if not os.path.exists(o):
        from PIL import Image
        a = np.asarray(Image.open(f).convert("RGB")).astype(np.float32); g = a[..., 1] - np.maximum(a[..., 0], a[..., 2]); al = np.clip(1 - (g - 24) / 90, 0, 1); a[..., 1] = np.minimum(a[..., 1], np.maximum(a[..., 0], a[..., 2]) + 6); Image.fromarray(np.dstack([a, al * 255]).clip(0, 255).astype("uint8"), "RGBA").save(o + ".t.png"); os.replace(o + ".t.png", o)
    return o


def _spr(n):
    if n not in PP._S: PP._S[n] = PP._bake(key(CP.index(n)))
    return PP._S[n]


PP.sprite = _spr


class Page(PP.Page):
    def cg(s, n, x, y, w, rot=0, k=1.0, sx=1.0, sh=True):
        if k <= .01 or abs(sx) < .01: return
        im = PP._S.get("g" + n) or skia.Image.open(GEN + n + ".png"); PP._S["g" + n] = im; h = w * im.height() / im.width(); c = s.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k * sx, k); r = skia.Rect(-w / 2, -h / 2, w / 2, h / 2)
        if sh: c.drawRect(r.makeOffset(7, 10), skia.Paint(AntiAlias=True, Color=skia.Color(30, 20, 10, 85), MaskFilter=PP.SHD))
        c.drawImageRect(im, r, PP.LIN); c.restore(); return h

    def jet(s, x, y, L, rot=0, flip=False, k=1.0):
        if k <= .01: return
        c = s.c; c.save(); c.translate(x, y); c.rotate(rot + boil("j%d" % int(L), s.t, .5)); c.scale(-k if flip else k, k); c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.DropShadow(5, 8, 3, 3, skia.Color(30, 20, 10, 90)))); art5.jet(c, L / 2); c.restore(); c.restore()

    def box(s, x, y, a, rot=0, k=1.0, eyes=None, col=0):
        """Kâğıt koli; eyes = (bakış, kapalı mı)."""
        if k <= .01: return
        c = s.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); s.rect(0, 0, a * 1.15, a, ("#b98d58", "#c49a66", "#a87c48")[col % 3], a * .05, sh=(4, 6)); c.drawRect(skia.Rect(-a * .1, -a / 2, a * .1, a / 2), pt("#e0c795")); c.drawRect(skia.Rect(a * .2, a * .12, a * .5, a * .38), pt("#fbf6e8"))
        if eyes is not None: s.eyes(0, -a * .1, a * .11, eyes[0], eyes[1])
        c.restore()

    def phone(s, x, y, a, col, k=1.0, rot=0):
        if k <= .01: return
        c = s.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k * a / 100, k * a / 100); s.poly([(-46, 36), (-30, -14), (30, -14), (46, 36)], col, sh=(4, 6)); p = skia.Path(); p.addRoundRect(skia.Rect(-54, -40, 54, -16), 12, 12); s.cut(p, col, sh=(3, 4)); c.drawCircle(0, 12, 17, pt("#fbf6e8")); c.drawCircle(0, 12, 6, pt(col)); c.restore()

    def moon(s, x, y, r): s.circ(x, y, r, "#fff0c4"); s.c.drawCircle(x - r * .3, y - r * .2, r * .16, pt("#ead9a4")); s.c.drawCircle(x + r * .3, y + r * .25, r * .22, pt("#ead9a4"))
    def stars(s, n=50, y1=420, a=220):
        r = random.Random(4); [s.c.drawCircle(r.uniform(0, W), r.uniform(0, y1), r.uniform(1.4, 3.6), pt("#fff3cf", int(a * (.55 + .45 * math.sin(s.t * 2 + i))))) for i in range(n)]

    def bundle(s, x, y, a, rot=0, k=1.0):
        if k <= .01: return
        c = s.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); s.rect(0, 0, a, a * .46, "#8fbf98", a * .03, sh=(4, 6)); c.drawRect(skia.Rect(-a * .44, -a * .17, a * .44, a * .17), pt("#5f9470", 255, a * .02)); s.rect(0, 0, a * .24, a * .48, "#f6efdc", 2, sh=None); text(c, "$", 0, 0, a * .24, "#3f7a62"); c.restore()


# ------------------------------------------------------------------ harita
US = [(-124.7, 48.4), (-123, 48.3), (-122.8, 49), (-95.2, 49), (-94.6, 48.7), (-89.6, 48), (-92, 46.7), (-88.4, 47.3), (-84.8, 46.5), (-87.6, 45.1), (-87.9, 42.5), (-87, 41.7), (-86.3, 43.2), (-85.5, 45), (-83.4, 45.2), (-82.5, 43), (-83.2, 41.8), (-79, 42.8), (-76.5, 43.6), (-75, 45), (-71.4, 45.2), (-70.2, 46.4), (-69.2, 47.4), (-67.8, 47), (-67, 44.8), (-70.3, 43.5), (-70.8, 42.3), (-70, 41.7), (-73.8, 40.7), (-74.2, 39.5), (-75.5, 38.2), (-76, 36.8), (-75.7, 35.3), (-78, 33.9), (-81, 32), (-81.3, 30), (-80.1, 27), (-80.5, 25.3), (-81.8, 26), (-82.8, 28.5), (-84, 30), (-86.5, 30.4), (-89.3, 30.3), (-89.3, 29.1), (-91.5, 29.5), (-94, 29.7), (-97, 28), (-97.4, 25.9), (-99.3, 27), (-101, 29.6), (-103, 29), (-104.7, 29.9), (-106.5, 31.8), (-111, 31.3), (-114.8, 32.6), (-117.1, 32.5), (-118.5, 34), (-120.6, 34.6), (-122.4, 37.2), (-124, 39.5), (-124.4, 42), (-124, 46)]
CT = dict(BOSTON=(-71.1, 42.4), DENVER=(-105, 39.7), MEMPHIS=(-90, 35.1), sea=(-122.3, 47.5), la=(-118, 34.1), mia=(-80.3, 25.9), chi=(-87.8, 41.8), dal=(-96.8, 32.8), min=(-93.3, 45), atl=(-84.4, 33.7), slc=(-111.9, 40.7), kc=(-94.6, 39), cle=(-81.7, 41.4), phx=(-112, 33.5), nyc=(-74.5, 40.7), chl=(-79.9, 32.9))
def ll(lo, la): return 640 + (lo + 96) * 19.5 * math.cos(math.radians(la - 38) * .5), 360 - (la - 38.2) * 24.5
def pos(n): return ll(*CT[n])


def usmap(P, col="#e9cf93", bg=SKY, grid=True):
    P.bg(bg); c = P.c; [c.drawLine(0, 60 + 120 * i, W, 60 + 120 * i, pt("#ffffff", 46, 2)) for i in range(6)]; [c.drawLine(80 + 160 * i, 0, 80 + 160 * i, H, pt("#ffffff", 46, 2)) for i in range(8)]; P.blob([ll(*q) for q in US], col, sh=(8, 12), stroke=("#fff8e6", 6))
    if grid: r = random.Random(8); [c.drawPath(tri(r.choice([(330, 300), (380, 350), (350, 400), (420, 280), (900, 380), (930, 340)]), 16 + 8 * r.random(), r), pt("#cfae6a", 190)) for _ in range(14)]


def tri(q, a, r): x, y = q[0] + r.uniform(-60, 60), q[1] + r.uniform(-50, 50); p = skia.Path(); p.moveTo(x, y - a); p.lineTo(x + a, y + a * .6); p.lineTo(x - a, y + a * .6); p.close(); return p
def pin(P, n, name=None, k=1.0, col=RED, dy=-58, sz=30):
    if k <= .01: return
    x, y = pos(n); P.circ(x, y, 13 * k, col, sh=(3, 4)); P.c.drawCircle(x, y, 5 * k, pt("#fff6e6"))
    if name: P.label(x, y + dy, name, sz, WHITE, INK, k=k)
def arc(a, b, u, h=90): x = lerp(a[0], b[0], u); return x, lerp(a[1], b[1], u) - h * 4 * u * (1 - u)


# ------------------------------------------------------------------ sayfalar; w(kelime) yerel an
def p_break(P, t, D, w):
    u = lin(t, 0, .18); v = lin(t, .18, .42); usmap(P); b, d = w(7, "Boston"), w(7, "Denver"); k = pop(t, .5); pt_ = w(7, "part") - .05; x, y = pos("BOSTON"); brk = w(7, "breaks"); sh = 7 * math.sin(t * 60) * (brk < t < brk + .5)
    P.jet(-120 + 250 * t, 640 - 34 * t, 150, -6)                                            # haritanın altından geçen uçak
    pin(P, "BOSTON", "BOSTON", pop(t, b - .05), dy=-46); pin(P, "DENVER", "DENVER", pop(t, d - .05), dy=92)
    if k > .01:
        c = P.c; c.save(); c.translate(x - 150 + sh, y + 170); c.scale(k, k); P.rect(0, 46, 150, 26, "#b9b2a2", 6); P.rect(0, -30, 200, 150, "#ddd5c2", 14); c.drawRoundRect(skia.Rect(-80, -88, 80, 22), 10, 10, pt("#1d2a33" if t > brk else "#2f5a4a")); P.eyes(0, -40, 15, (0, .3), 0) if t < brk else [c.drawLine(g * 34 - 13, -48 - s_ * 13, g * 34 + 13, -48 + s_ * 13, pt("#ff8a7a", 255, 7)) for g in (-1, 1) for s_ in (-1, 1)]; c.drawArc(skia.Rect(-22, -18, 22, 12), 200 if t > brk else 20, 140, False, pt("#ff8a7a" if t > brk else "#bfe8c8", 255, 6)); c.restore()
        if t > brk: [P.c.drawCircle(x - 150 + 22 * math.sin(3 * t + i), y + 60 - 46 * ((t - brk) * .9 + i * .33 - int((t - brk) * .9 + i * .33)) - 22 * i, 15 + 5 * i, pt("#5d5a66", 120)) for i in range(4)]
    g = pop(t, pt_)
    if g > .01: gx, gy = pos("DENVER"); gear(P, gx - 10, gy - 92, 50 * g, 20 * t, "#c9ced6")
    if t > pt_ + .3:
        a, b2 = (pos("DENVER")[0] + 70, pos("DENVER")[1] - 92), (x - 265, y + 165); U = sm(t, pt_ + .3, d); n = 15
        for i in range(n):
            if i / n < U: q = arc(a, b2, i / n, 60); P.c.drawCircle(*q, 6, pt(INK, 200))
        P.txt((a[0] + b2[0]) / 2, 160 + 4 * math.sin(4 * t), "?", 92 * pop(t, d + .1), RED)
    if v < 1:                                                                            # kumarhane kartı açılıp haritaya döner
        P.c.save(); P.c.translate(640, 360); q = math.cos(v * math.pi / 2); P.c.scale(max(.001, q), 1); P.rect(0, 0, 1400, 900, "#fdfaf0", 30, sh=None); P.txt(-420, -210, "K", 190, INK); P.txt(0, 20, "♠", 10, INK); spade(P, 0, 20, 210); P.c.restore()


def spade(P, x, y, r): p = skia.Path(); p.moveTo(x, y - r); p.cubicTo(x + r * .5, y - r * .4, x + r, y - r * .1, x + r * .85, y + r * .4); p.cubicTo(x + r * .7, y + r * .75, x + r * .2, y + r * .7, x + r * .08, y + r * .35); p.lineTo(x + r * .3, y + r); p.lineTo(x - r * .3, y + r); p.lineTo(x - r * .08, y + r * .35); p.cubicTo(x - r * .2, y + r * .7, x - r * .7, y + r * .75, x - r * .85, y + r * .4); p.cubicTo(x - r, y - r * .1, x - r * .5, y - r * .4, x, y - r); p.close(); P.c.drawPath(p, pt(INK))
def gear(P, x, y, r, rot, col):
    p = skia.Path(); n = 9
    for i in range(n * 4): a = math.radians(rot) + 2 * math.pi * i / (n * 4); q = r if i % 4 in (0, 1) else r * .78; (p.lineTo if i else p.moveTo)(x + q * math.cos(a), y + q * math.sin(a))
    p.close(); P.cut(p, col, (4, 6)); P.c.drawCircle(x, y, r * .34, pt("#8b929e"))


def p_sleep(P, t, D, w):
    """Kesit uçak: üstte yolcular, altta koliler. Gece olunca ışık söner, yolcular uyur, koliler bekler."""
    n = sm(t, w(8, "And", 2) - .05, w(8, "And", 2) + .45); m = w(8, "sleep"); c = P.c; col = tuple(int(lerp(a, b, n)) for a, b in zip((140, 198, 220), (31, 44, 86))); P.bg("#%02x%02x%02x" % col); P.stars(60, 480, int(230 * n)); P.moon(1120, lerp(-120, 130, n), 64)
    y = 372 + 7 * math.sin(t * 1.6) * (1 - n) + 60 * n; x = 640 - 10 * lin(t, 0, D); P.circ(1130, lerp(140, 900, n), 74, YEL) if n < .99 else None; [PP.A.cloud(c, (200 + 420 * i - 130 * t) % 1560 - 130, 120 + 60 * (i % 2), 46, "#ffffff") for i in range(4)] if n < .5 else None
    if n > .3: c.drawRect(skia.Rect(0, 610, W, H), pt("#2c3550", int(255 * sm(t, w(8, "And", 2) + .1, w(8, "And", 2) + .5))))
    c.save(); c.translate(x, y); B, R_ = ("#f4efe2", MAR); p = skia.Path(); p.moveTo(520, 10); p.cubicTo(470, -95, 380, -128, 270, -128); p.lineTo(-400, -118); p.lineTo(-560, -30); p.cubicTo(-480, 60, -380, 128, -220, 132); p.lineTo(300, 132); p.cubicTo(420, 128, 500, 90, 520, 10); p.close(); P.cut(p, B, (10, 16)); q = skia.Path(); q.moveTo(-330, -116); q.lineTo(-470, -310); q.lineTo(-590, -310); q.lineTo(-520, -60); q.close(); P.cut(q, R_)
    P.rect(0, -44, 780, 116, "#fff2cf" if n < .5 else "#46507c", 30, sh=None); P.rect(-10, 74, 700, 84, "#8a6f4c", 18, sh=None); c.drawRect(skia.Rect(-420, 20, 470, 32), pt(GOLD)); wb = skia.Path(); wb.moveTo(420, -96); wb.lineTo(478, -44); wb.lineTo(420, -44); wb.close(); c.drawPath(wb, pt(INK))
    for i in range(6): hx_, a = -300 + 122 * i, n * 10 * (1 if i % 2 else -1); c.save(); c.translate(hx_, -44); c.rotate(a); P.rect(-34, 26, 26, 92, "#7a4fb0" if i % 2 else "#3c7bd0", 8, sh=None); headp(P, 0, -6, 29, i, t > m - .25); c.restore()
    for i in range(6): P.box(-280 + 112 * i, 78, 62, 3 * math.sin(i), 1, ((0.5 * math.sin(t * 2 + i), -.6 if t > m else 0), 0), i)
    c.restore()
    if t > m: [P.txt(x - 290 + 122 * i + 18 * math.sin(3 * t + i), y - 150 - 60 * ((t * .7 + i * .37) % 1), "z", 30 + 16 * ((t * .7 + i * .37) % 1), "#dfe6ff") for i in range(6)]


def headp(P, x, y, r, i, shut):
    sk, hr = [("#f2c9a0", "#5a3a22"), ("#c98d5e", "#22181a"), ("#f7d9ba", "#d9a441"), ("#8a5a3a", "#1b1416"), ("#f0c3a0", "#a83a2a"), ("#e6b088", "#8f8a86")][i % 6]; P.rect(x, y + r * 1.7, r * 1.9, r * 1.5, ("#c8566f", "#3f8a5b", "#e8a72f")[i % 3], 10, sh=None); P.circ(x, y, r, sk, sh=(3, 4)); h = skia.Path(); h.addArc(skia.Rect(x - r * 1.06, y - r * 1.1, x + r * 1.06, y + r * .9), 180, 180); h.close(); P.c.drawPath(h, pt(hr))
    for g in (-1, 1): (P.c.drawArc(skia.Rect(x + g * r * .4 - 7, y, x + g * r * .4 + 7, y + 10), 10, 160, False, pt(INK, 255, 3)) if shut else P.c.drawCircle(x + g * r * .36, y + 5, 3.6, pt(INK)))
    P.c.drawCircle(x, y + r * .55, 4, pt("#7a3a30")) if shut else P.c.drawArc(skia.Rect(x - 8, y + 8, x + 8, y + 18), 20, 140, False, pt(INK, 255, 3))


def p_mine(P, t, D, w):
    a, b, e = w(9, "planes"), w(9, "night"), w(9, "boxes"); P.bg(NAVY); P.stars(70, 560); P.moon(1120, 120, 58); c = P.c; c.drawRect(skia.Rect(0, 610, W, H), pt("#2c3550")); [c.drawCircle(60 + 110 * i, 640, 6, pt("#ffd27a")) for i in range(12)]
    P.spr("up", 235, 690, 430 * pop(t, .02), k=1)
    P.circ(300 + 4 * math.sin(3 * t), 150, 62 * pop(t, w(9, "idea") - .05), YEL) if t < a else None; P.txt(300, 150, "!", 84 * pop(t, w(9, "idea")), INK) if t < a else None
    for i, (x, y, L) in enumerate(((760, 200, 420), (980, 360, 400), (700, 500, 440))):
        u = 1 - (1 - lin(t, a - .1 + .18 * i, a + .55 + .18 * i)) ** 3; jx = lerp(-520, x, u) + 8 * math.sin(t * 1.5 + i); jy = y + 8 * math.sin(2 * t + 2 * i); P.jet(jx, jy, L, -4)
        if t > e - .5: [P.box(jx - 75 + 52 * j, jy - 62 * (pop(t, e - .45 + .07 * (i * 3 + j))), 42, 5 * math.sin(4 * t + j), pop(t, e - .45 + .07 * (i * 3 + j)), ((.6, 0), 0), i + j) for j in range(4)]


def p_mem(P, t, D, w):
    m = w(10, "Memphis"); usmap(P, bg="#3c5a8c"); x, y = pos("MEMPHIS"); z = 1 + .5 * sm(t, m, D); P.c.translate(x, y); P.c.scale(1, 1)
    P.c.translate(-x, -y); r = pop(t, m - .05)
    for i, n in enumerate(k for k in CT if k != "MEMPHIS"):
        a = pos(n); u = sm(t, .15 + .05 * i, 1.15 + .05 * i); P.c.drawLine(*a, *(lerp(a[j], (x, y)[j], lin(t, .1, .7)) for j in (0, 1)), pt("#ffffff", 120, 3)); P.c.drawCircle(*a, 7, pt(MAR)); q = arc(a, (x, y), u, 46)
        if u < .995: P.box(*q, 40, 30 * u, 1, None, i)
    P.star(x, y, 54 * r + 5 * math.sin(6 * t) * (t > m), YEL, 10 * math.sin(2 * t)); P.label(x, y + 92, "MEMPHIS", 50, WHITE, RED, k=r)
    f = lin(t, D - .42, D - .1)                                                                 # yıldız büyür, ofise geçiş
    if f: P.circ(x, y, 1250 * f ** 2, YEL, sh=None)


RING = [(640 + 430 * math.cos(math.radians(a)), 350 + 262 * math.sin(math.radians(a))) for a in range(-90, 270, 36)]; PC = ["#c8403a", "#e0a93a", "#3f8a5b", "#35586a", "#8a4f9a"]
def phones(P, t, t0=-9): [P.phone(x, y, 96, PC[i % 5], pop(t, t0 + .05 * i), 5 * math.sin(9 * t + i) * (t > .9)) for i, (x, y) in enumerate(RING)]


def p_wires(P, t, D, w):
    P.bg("#f3e6c8", "dots", "#e2cd9a"); a, b = w(14, "connect"), D - .25; L = [(i, j) for i in range(10) for j in range(i + 1, 10)]; random.Random(6).shuffle(L); r = random.Random(3)
    for k, (i, j) in enumerate(L):
        t0 = a + (b - a) * (k / len(L)) ** .8; u = lin(t, t0, t0 + .35); bx, by = r.uniform(-110, 110), r.uniform(-90, 90); c1 = r.choice(("#2b2620", "#8a2c34", "#35586a", "#6a4a2a"))
        if u > 0: p = skia.Path(); p.moveTo(*RING[i]); p.quadTo((RING[i][0] + RING[j][0]) / 2 + bx, (RING[i][1] + RING[j][1]) / 2 + by, *RING[j]); m = skia.PathMeasure(p, False); d = skia.Path(); m.getSegment(0, m.getLength() * u, d, True); P.c.drawPath(d, pt("#000000", 40, 8)); P.c.drawPath(d, pt(c1, 255, 5))
    phones(P, t, .05)
    if t > w(14, "everywhere") - .2: P.spr("shock", 640, 590, 330 * pop(t, w(14, "everywhere") - .2))


def p_box(P, t, D, w):
    P.bg("#f3e6c8", "dots", "#e2cd9a"); m = w(15, "box"); q = pop(t, m - .05)
    for i, a in enumerate(RING): u = lin(t, m + .05 + .03 * i, m + .25 + .03 * i); u and P.c.drawLine(*a, lerp(a[0], 640, u), lerp(a[1], 350, u), pt(MAR, 255, 8))
    if t < .3: r = random.Random(3); [P.c.drawLine(*RING[i], *RING[j], pt("#2b2620", int(255 * (1 - t / .3)), 5)) for i in range(10) for j in range(i + 3, 10, 2)]
    phones(P, t); P.box(640, 350, 170, 2 * math.sin(3 * t), q, ((.5 * math.sin(3 * t), 0), 0))


def p_swap(P, t, D, w):
    """Gece yarısı: hepsi iner, koliler yer değiştirir, hepsi döner."""
    a, s_, f = w(17, "lands"), w(17, "swap"), w(17, "flies"); usmap(P, "#5a6a9c", "#1c2750", False); c = P.c; P.stars(40, 720, 120); x0, y0 = pos("MEMPHIS"); N_ = [n for n in ("sea", "la", "mia", "chi", "dal", "nyc", "min", "phx", "atl", "BOSTON")]
    for i in range(10): c.drawCircle(x0 + 150 * math.cos(i * .628), y0 - 20 + 105 * math.sin(i * .628), 5, pt("#ffd27a"))
    for i, n in enumerate(N_):
        p = pos(n); g = (x0 + 150 * math.cos(i * .628), y0 - 20 + 105 * math.sin(i * .628)); u = sm(t, .05 + .03 * i, a + .35 + .03 * i); v = sm(t, f - .1 + .03 * i, f + 1.0 + .03 * i); k = u * (1 - v); q = (lerp(p[0], g[0], k), lerp(p[1], g[1], k)); h = (1 if p[0] > g[0] else -1) * (1 if v <= 0 else -1); P.jet(q[0], q[1] - 30 * math.sin(math.pi * k), 120 - 20 * k, 0, h > 0)
        if s_ - .1 < t < f + .1: j = (i + 3) % 10; g2 = (x0 + 150 * math.cos(j * .628), y0 - 20 + 105 * math.sin(j * .628)); z = sm(t, s_ - .05 + .025 * i, s_ + .55 + .025 * i); b = arc(g, g2, z, 70); P.box(*b, 38, 360 * z, 1, None, i)
    k = pop(t, .02); c.save(); c.translate(150, 150); c.scale(k, k); P.circ(0, 0, 104, GOLD); c.drawCircle(0, 0, 90, pt("#fffdf2")); [c.drawCircle(76 * math.cos(i * math.pi / 6), 76 * math.sin(i * math.pi / 6), 4 if i % 3 else 7, pt(INK)) for i in range(12)]; m = lin(t, 0, a + .3); [c.drawLine(0, 0, L * math.sin(math.radians(q)), -L * math.cos(math.radians(q)), pt(INK, 255, z)) for L, q, z in ((44, 330 + 30 * m + 40 * lin(t, f, D), 11), (70, 360 * m + 480 * lin(t, f, D), 7))]; c.drawCircle(0, 0, 8, pt(RED)); c.restore()


def p_essay(P, t, D, w):
    P.bg("#8a5f3c"); c = P.c; [c.drawLine(0, 90 + 120 * i, W, 84 + 120 * i, pt("#7a5232", 255, 5)) for i in range(6)]; g = w(18, "C"); u = 1 - (1 - lin(t, 0, .35)) ** 3; P.cg("essay", lerp(1500, 760, u), 372, 520, -5 + 20 * (1 - u)); P.spr("think" if t < g else "shock", 260, 712, 500, -3)
    pen = lin(t, .4, 1.5); c.save(); c.translate(1130, 560); c.rotate(-30); P.rect(0, 0, 250, 22, YEL, 6); P.poly([(125, -11), (160, 0), (125, 11)], "#f2d8b0", sh=None); c.restore(); P.circ(1120, 150, 64, "#fffdf6"); c.drawCircle(1120, 150, 46, pt("#5a3a22"))
    if t > g - .06:
        z = 1 + 1.6 * (1 - lin(t, g - .06, g + .08)); c.save(); c.translate(905, 210); c.rotate(-12); c.scale(z, z); c.drawCircle(0, 0, 92, pt(RED, 255, 13)); P.txt(0, 0, "C", 130, RED); c.restore()


def p_bus(P, t, D, w):
    """Otobüsü sür, benzini de sen öde."""
    g = w(40, "buying"); v = lin(t, 0, g) ; x = 520 + 120 * sm(t, g - .2, g + .3); d = 900 * (t if t < g - .1 else g - .1 + .25 * (1 - math.exp(-(t - g + .1) * 4))); c = P.c; P.bg(SKY); PP.A.cloud(c, 260 - d * .05, 110, 50, "#ffffff"); PP.A.cloud(c, 980 - d * .05, 150, 62, "#ffffff")
    for i in range(12): X_ = (i * 190 - d * .35) % 2280 - 300; hh = 130 + 50 * (i * 7 % 4); P.rect(X_, 560 - hh / 2, 150, hh, ("#d98f5c", "#c9b489", "#8fa38f", "#b9748a")[i % 4], 4, sh=None); [c.drawRect(skia.Rect(X_ - 50 + 36 * q, 575 - hh + 34 * z, X_ - 30 + 36 * q, 597 - hh + 34 * z), pt("#fff2cf")) for q in range(3) for z in range(3)]
    c.drawRect(skia.Rect(0, 556, W, H), pt("#6a6d75")); [c.drawRect(skia.Rect((i * 220 - d) % 1540 - 200, 640, (i * 220 - d) % 1540 - 80, 652), pt("#f1e6cc")) for i in range(7)]
    b = 5 * math.sin(t * 22) * (t < g); px = 1110 + max(0, (g - .1 - t) * 900)
    if px < 1500: P.rect(px, 470, 120, 230, RED, 12); P.rect(px, 420, 84, 70, "#fffdf6", 6, sh=None); P.txt(px, 420, "GAS", 30, INK); P.rect(px, 590, 160, 24, "#4a4f58", 4, sh=None); c.drawArc(skia.Rect(px - 150, 400, px - 20, 600), 0, 180, False, pt(INK, 255, 10))
    c.save(); c.translate(x, 430 + b); P.rect(0, 0, 760, 290, YEL, 34); P.rect(0, 92, 760, 22, MAR, 2, sh=None); [P.rect(-290 + 128 * i, -50, 104, 104, "#cfe8f2", 10, sh=None) for i in range(5)]
    for i in range(4): headp(P, -290 + 128 * i, -36, 30, i, False)
    c.save(); c.clipRect(skia.Rect(170, -140, 372, 40)); P.rect(272, -50, 180, 150, "#cfe8f2", 10, sh=None); P.spr("drive", 262, 150, 300, 0); c.restore(); c.drawRoundRect(skia.Rect(182, -125, 362, 25), 10, 10, pt(INK, 255, 6)); c.drawRect(skia.Rect(350, 60, 384, 90), pt("#fff2a8")); c.restore()
    for q in (-240, 230): c.save(); c.translate(x + q, 578); c.rotate(d * .6); P.circ(0, 0, 56, "#23262e"); c.drawCircle(0, 0, 26, pt("#c9ced6")); [c.drawLine(0, 0, 24 * math.cos(z), 24 * math.sin(z), pt("#5b6470", 255, 5)) for z in (0, 2.09, 4.19)]; c.restore()
    for i in range(4): u = lin(t, g + .05 + .16 * i, g + .5 + .16 * i); 0 < u < 1 and P.bundle(*arc((x + 300, 330), (1110, 420), u, 150), 90, 300 * u)


def p_news(P, t, D, w):
    P.bg("#5b4634"); c = P.c; [c.drawLine(0, 60 + 130 * i, W, 66 + 130 * i, pt("#4d3a2a", 255, 6)) for i in range(6)]; a = w(69, "newspaper"); g = w(69, "two"); u = 1 - (1 - lin(t, .5, .95)) ** 3
    if t < .6: P.spr("left", 330, 712, 520); P.txt(820, 330, "FUNNY THING", 10, "#5b4634")
    c.save(); c.translate(640, lerp(1100, 372, u)); c.rotate(-3 + 300 * (1 - u)); c.scale(.3 + .7 * u, .3 + .7 * u); P.rect(0, 0, 940, 640, "#efe8d6", 4); P.txt(0, -266, "THE DAILY PAPER", 62, INK); c.drawLine(-440, -222, 440, -222, pt(INK, 255, 5)); c.drawLine(-440, -212, 440, -212, pt(INK, 255, 2)); k = lin(t, g - .05, g + .1); P.txt(0, -160, "“I TOOK $???”", 82, INK) if k <= 0 else P.txt(0, -160, "“I TOOK $200”", 82, INK)
    P.rect(-250, 90, 380, 350, "#cfc6b0", 2, sh=None); c.save(); c.clipRect(skia.Rect(-440, -85, -60, 265)); c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Matrix([.33, .5, .17, 0, 0] * 1 + [.33, .5, .17, 0, 0] + [.30, .46, .16, 0, 0] + [0, 0, 0, 1, 0]))); P.spr("shrug", -250, 590, 640); c.restore(); c.restore(); art5.lines(c, 0, 430, -70, 12, 30, "#8d8676", 170, random.Random(2), 9); c.restore()
    if t > g + .35: P.bundle(1060, 560, 190, 14, pop(t, g + .35))


def p_book(P, t, D, w):
    P.bg("#35586a", "rays", "#41687c"); g = w(70, "five"); c = P.c; P.spr("p_read" if t < g - .2 else "p_point", 250, 715, 520); o = 1 - (1 - lin(t, .05, .5)) ** 3
    c.save(); c.translate(780, 372); c.rotate(2); P.rect(0, 0, 770, 520, MAR, 16); P.rect(-185, 0, 360, 490, "#fbf6e6", 6, sh=None); P.rect(185, 0, 360, 490, "#fbf6e6", 6, sh=None); c.drawRect(skia.Rect(-14, -245, 14, 245), pt("#d9cfb4", 190)); art5.lines(c, -340, -30, -200, 13, 32, "#8d8676", 150, random.Random(4), 8); art5.lines(c, 40, 340, -200, 3, 32, "#8d8676", 150, random.Random(5), 8); art5.lines(c, 40, 340, 90, 5, 32, "#8d8676", 150, random.Random(6), 8)
    if o < 1: c.save(); c.scale(max(.01, 1 - 2 * o) if o < .5 else .001, 1); P.rect(190, 0, 380, 520, MAR, 12); c.restore()
    c.restore(); z = pop(t, g - .05); P.c.drawOval(skia.Rect(805, 295, 1135, 415), pt(YEL, int(150 * min(1, z)))); P.txt(970, 356, "$5,000", 84 * max(.01, z), INK)


def p_week(P, t, D, w):
    """Yedi bundle, yedi gün: her gün biri gider."""
    P.bg("#f0e2c0", "check", "#fff6de"); g = w(73, "bought"); e = D - .25; c = P.c; P.rect(470, 380, 720, 470, "#fffdf6", 12); P.rect(470, 180, 720, 90, RED, 12, sh=None); P.txt(470, 180, "NEXT WEEK", 50, WHITE); n = 7; k = (t - g) / max(.1, e - g) * n
    for i in range(n):
        x, y = 190 + 188 * (i % 4) - 0 + (94 if i > 3 else 0), 312 + 166 * (i // 4); P.rect(x, y, 160, 140, "#f3ead2", 8, sh=None); P.txt(x, y - 40, "MTWTFSS"[i], 34, "#8d8676"); u = lin(t, .05 + .04 * i, .35 + .04 * i); v = lin(k, i + .1, i + .8); v < 1 and P.bundle(x, y + 22, 128, 0, pop(t, .05 + .05 * i) * (1 - v))
        if v > .3: q = lin(v, .3, 1); c.drawLine(x - 52, y - 30, x - 52 + 104 * min(1, 2 * q), y - 30 + 92 * min(1, 2 * q), pt(RED, 255, 12)); q > .5 and c.drawLine(x + 52, y - 30, x + 52 - 104 * (2 * q - 1), y - 30 + 92 * (2 * q - 1), pt(RED, 255, 12))
    P.spr("cheer" if k < 2 else "sad" if k > 5 else "shock", 1060, 716, 520)


def p_fuel(P, t, D, w):
    g = w(74, "exploded"); c = P.c; P.bg("#f3c96a" if t < g else "#e0602f", "rays", "#ffe6a8" if t < g else "#ffb03a"); s_ = 6 * math.sin(50 * t) * sm(t, .2, g); k = 1 + .10 * sm(t, .2, g)
    if t > g: [P.poly([(640 + (r_ if i % 2 == 0 else r_ * .62) * math.cos(i * math.pi / 14), 360 + (r_ if i % 2 == 0 else r_ * .62) * math.sin(i * math.pi / 14)) for i in range(28)], q) for r_, q in ((760 * pop(t, g, .25), "#ffd23f"), (520 * pop(t, g + .04, .25), "#fff3c4"))]
    a, b = (200, 640), (1120, 60); u = sm(t, .05, g + .2); P.arrow([(120, 610), (380, 600), (lerp(380, 1150, u), lerp(600, 70, u ** 2.2))], INK, 15, 1.0) if u > .1 else None
    c.save(); c.translate(640 + s_, 400 - 40 * pop(t, g)); c.rotate(s_ * .3); c.scale(k, k); P.rect(0, 20, 300, 460, MAR, 26); P.rect(0, -90, 230, 150, "#fffdf6", 12, sh=None); P.txt(0, -140, "JET FUEL", 34, INK); n = 3 if t < g else 5; P.txt(0, -72, "$" * (1 + int(lin(t, .15, g) * 2)) if t < g else "$$$$$", 66, RED, fit=210); P.rect(0, 120, 150, 110, "#8a3a4a", 12, sh=None); P.eyes(0, 110, 24, (0, -.5), 0); c.restore()



def p_rule(P, t, D, w):
    """21 kuralı: pistte sayılar; uçak 21'e yaklaşır, geçerse uçurumdan düşer."""
    c = P.c; P.bg("#2f7a56", "check", "#338059"); a, b, o, l = w(138, "Get") , w(138, "win"), w(138, "over"), w(138, "lose"); X0 = lambda n: 90 + 132 * (n - 15); e = X0(21) + 74  # noqa: E731
    [PP.A.cloud(c, (180 + 430 * i + 26 * t) % 1500 - 60, 110 + 70 * (i % 2), 46, "#e9f1e2") for i in range(3)]
    P.poly([(-40, 470), (e, 470), (e - 46, 760), (-40, 760)], "#8a5f3c", sh=(8, 12)); c.drawRect(skia.Rect(-40, 470, e, 506), pt("#4a4f58")); [c.drawRect(skia.Rect(-20 + 96 * i, 485, 30 + 96 * i, 491), pt("#f1e6cc")) for i in range(int((e - 40) / 96))]
    for n in range(15, 22): k = pop(t, .05 + .05 * (n - 15)); q = n == 21; P.circ(X0(n), 585, (54 if q else 40) * k, YEL if q else "#fffdf2"); k > .3 and P.txt(X0(n), 585, str(n), (54 if q else 38) * k, RED if q else INK)
    P.spr("think" if t < b - .1 else "cheer" if t < o else "shock", 1130, 716, 400, 0) if t < l else P.spr("sad", 1130, 716, 400, 0)
    u = 1 - (1 - lin(t, .1, b)) ** 2.2; x = lerp(-180, X0(20) + 10, u); y = 408; rot = 0
    if b - .05 < t < o: z = pop(t, b - .05); [P.star(X0(20) + 170 * math.cos(q) * z, 300 + 120 * math.sin(q) * z, 24 * z, YEL, 60 * t) for q in (-2.6, -2.0, -1.4, -.8)]
    if t > o - .1: v = max(0, t - o + .1); x += min(250, 420 * v ** 1.3) + 60 * max(0, v - .45); f = max(0, v - .42); y += 900 * f * f; rot = min(78, 190 * f); [P.bundle(x - 60 - 70 * i + 30 * math.sin(4 * t + i), y - 190 - 80 * i - 60 * f, 92, 200 * t + 60 * i) for i in range(4) if f > .06 + .05 * i]
    P.jet(x, y, 300, rot)


def p_lose(P, t, D, w):
    """Her ay bir milyon dolar deliğe düşer."""
    P.bg("#35466e"); c = P.c; g = w(74, "million"); m = w(74, "month"); P.c.drawOval(skia.Rect(330, 560, 950, 690), pt("#141a30")); P.c.drawOval(skia.Rect(330, 556, 950, 686), pt("#8fa6d8", 255, 6))
    for i in range(16):
        t0 = .15 + .19 * i; u = lin(t, t0, t0 + .62)
        if 0 < u < 1: c.save(); cl = skia.Path(); cl.addRect(skia.Rect(0, 0, W, 622)); cl.addOval(skia.Rect(330, 560, 950, 686)); c.clipPath(cl, skia.ClipOp.kIntersect, True); P.bundle(640 + 190 * math.sin(i * 2.4), -60 + 760 * u ** 1.7, 170, 220 * u * (1 if i % 2 else -1)); c.restore()
    P.spr("sad", 190, 715, 480); k = pop(t, g - .1); P.label(640, 250, "–$1,000,000", 92, WHITE, RED, -2, k); q = pop(t, m - .15)
    if q > .01: c.save(); c.translate(1090, 380); c.scale(q, q); c.rotate(5); P.rect(0, 0, 210, 230, "#fffdf6", 10); P.rect(0, -84, 210, 62, MAR, 10, sh=None); P.txt(0, -84, "EVERY", 34, WHITE); P.txt(0, 24, "MONTH", 50, INK); c.restore()


def p_mag(P, t, D, w):
    P.bg("#b9c7d2", "rays", "#cfdae3"); n = w(75, "nosedive"); u = 1 - (1 - lin(t, 0, .4)) ** 3; P.cg("mag", lerp(-400, 640, u), 372, 540, -4 * u - 14 * (1 - u)); v = lin(t, n - .05, n + .8)
    if t > n - .1: P.jet(lerp(300, 1120, v), lerp(-90, 980, v ** 1.6), 420, lerp(18, 62, v)); [P.c.drawCircle(lerp(300, 1120, v - .05 * i) - 90, lerp(-90, 980, max(0, v - .05 * i) ** 1.6) - 130, 20 - 2 * i, pt("#5d5a66", 130)) for i in range(1, 7) if v > .05 * i]


def draw(n, t, K=1.0):
    t = math.floor(t * 12 + 1e-6) / 12; s = skia.Surface(round(W * K), round(H * K)); c = s.getCanvas(); c.scale(K, K); t0, D = X.T[n]; P = Page(c, t)
    def w(line, word, nth=1): return X.at(line, word, nth) - t0
    globals()[n](P, t, D, w); c.restoreToCount(1); c.resetMatrix(); c.scale(K, K); PP.grain(c); return s.makeImageSnapshot()


if __name__ == "__main__":                                                                # önizleme: pages.py <çıktı.jpg>
    from PIL import Image
    L = [n for n in X.ORDER if n[0] == "p"]; C_ = Image.new("RGB", (4 * 480, len(L) // 2 * 270 + 270))
    for i, n in enumerate(L):
        for j, f in enumerate((.35, .88)): a = draw(n, X.T[n][1] * f).toarray(colorType=skia.kRGBA_8888_ColorType); C_.paste(Image.fromarray(a[..., :3]).resize((480, 270), 3), ((i % 2 * 2 + j) * 480, i // 2 * 270))
    C_.save(sys.argv[1], quality=90)
