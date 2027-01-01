"""Telefon ekranları, tabelalar, yazı tahtası -> assets/generated/sc_*.png"""
import importlib.util, os, skia
HERE = os.path.dirname(os.path.realpath(__file__))
src = open(os.path.join(HERE, "..", "market-tricks", "art.py")).read(); exec(src[:src.index("    if out: c.drawTextBlob")] + "    if out: c.drawTextBlob(b, -w / 2, yy, pt(out, stroke=ow))\n    c.drawTextBlob(b, -w / 2, yy, pt(col)); c.restore(); return sz\n")


def card(name, w, h, bg, fn):
    s = skia.Surface(w, h)
    with s as c: c.clear(hx(bg)); fn(c, w, h)
    s.makeImageSnapshot().save(OUT + "sc_%s.png" % name, skia.kPNG)


def rr(c, x, y, w, h, r, col, stroke=0): c.drawRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r, pt(col, stroke=stroke))
def circ(c, x, y, r, col, stroke=0): c.drawCircle(x, y, r, pt(col, stroke=stroke))
def line(c, x0, y0, x1, y1, w, col): c.drawLine(x0, y0, x1, y1, pt(col, stroke=w))


def handset(c, x, y, s, col, rot):
    c.save(); c.translate(x, y); c.rotate(rot); p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(-s, -s * 0.35, s, s * 1.5), 200, 140); c.drawPath(p, pt(col, stroke=s * 0.34)); rr(c, -s * 1.12, -s * 0.02, s * 0.56, s * 0.52, s * 0.14, col); rr(c, s * 0.56, -s * 0.02, s * 0.56, s * 0.52, s * 0.14, col); c.restore()


def status(c, w, t="2:00"): text(c, t, 110, 54, 40, "#ffffff"); rr(c, w - 130, 36, 74, 36, 9, "#ffffff", 4); rr(c, w - 122, 44, 50, 20, 4, "#ffffff")


def caller(name, title, sub, bg, ic, t="2:00"):
    def f(c, w, h):
        status(c, w, t); circ(c, w / 2, 400, 150, ic); text(c, title[0] if title[0].isalpha() else "?", w / 2, 400, 170, "#ffffff"); text(c, title, w / 2, 660, 100, "#ffffff", fit=640); text(c, sub, w / 2, 760, 46, "#c6cede", heavy=False, fit=640)
        circ(c, 190, 1190, 92, "#e5484d"); handset(c, 190, 1180, 42, "#ffffff", 135); circ(c, w - 190, 1190, 92, "#30b566"); handset(c, w - 190, 1180, 42, "#ffffff", 0)
    card(name, 720, 1440, bg, f)


caller("bank", "MY BANK", "incoming call", "#16233d", "#2f6fd6"); caller("unknown", "UNKNOWN", "incoming call", "#1c1c24", "#70757f", "9:41"); caller("realbank", "REAL BANK", "the actual one", "#123326", "#1f9a63", "2:47")


def code(c, w, h):
    status(c, w, "7:00"); text(c, "7:00", w / 2, 250, 190, "#ffffff"); rr(c, 40, 430, 640, 470, 44, "#f4f5f8"); text(c, "REAL BANK", 200, 500, 42, "#1f9a63"); text(c, "Your code is", w / 2, 590, 46, "#40444e", heavy=False); text(c, "4 1 7 9 0 2", w / 2, 680, 100, "#15171c", fit=560)
    rr(c, 70, 770, 580, 92, 24, "#ffe3e0"); text(c, "DO NOT SHARE WITH ANYONE", w / 2, 817, 38, "#d8302f", fit=540)
card("code", 720, 1440, "#31406a", code)


def refund(c, w, h):
    status(c, w, "9:12"); circ(c, w / 2, 420, 150, "#1f9a63"); line(c, 290, 425, 342, 480, 34, "#ffffff"); line(c, 342, 480, 440, 365, 34, "#ffffff"); text(c, "+$160.00", w / 2, 700, 130, "#ffffff", fit=620); text(c, "Burger Planet cards, frozen", w / 2, 810, 44, "#bfe6d2", heavy=False, fit=620); rr(c, 60, 940, 600, 120, 28, "#1b4a37"); text(c, "$240.00  eaten", w / 2, 1000, 54, "#ff9d8a")
card("refund", 720, 1440, "#123326", refund)


def menu(c, w, h):
    status(c, w, "9:42"); text(c, "WELCOME TO KUBO", w / 2, 210, 62, "#ffffff", fit=640)
    for i, (n, t, col) in enumerate((("1", "SUBSCRIBE", "#e5322d"), ("2", "LIKE", "#2f6fd6"), ("3", "HOLD FOREVER", "#5b6070"))):
        y = 400 + i * 260; rr(c, 50, y, 620, 200, 40, col); circ(c, 160, y + 100, 64, "#ffffff"); text(c, n, 160, y + 100, 84, col); text(c, t, 440, y + 100, 62, "#ffffff", fit=390)
card("menu", 720, 1440, "#15171f", menu)
def incall(c, w, h):
    status(c, w, "5:00"); text(c, "KEVIN", w / 2, 300, 120, "#ffffff"); text(c, "(Steve)", w / 2, 410, 56, "#9aa3b5", heavy=False); text(c, "03:00:00", w / 2, 620, 110, "#7ee0a6"); circ(c, w / 2, 1190, 92, "#e5484d"); handset(c, w / 2, 1180, 42, "#ffffff", 135)
card("incall", 720, 1440, "#16233d", incall)


def board(n):
    def f(c, w, h):
        text(c, "TODAY YOU ARE:", w / 2, 90, 78, "#2b3a55"); line(c, 120, 145, w - 120, 145, 6, "#2b3a55"); names = ["STEVE", "KEVIN", "AN OFFICER"]
        for i, s in enumerate(names):
            y = 240 + i * 120; text(c, s, 420, y, 84, "#1f4fa8" if i == n else "#9aa3b5", fit=520, rot=-1.5)
            if i < n: line(c, 190, y + 6, 650, y - 8, 12, "#d8302f")
            if i == n: line(c, 90, y, 160, y, 14, "#d8302f"); line(c, 132, y - 26, 162, y, 14, "#d8302f"); line(c, 132, y + 26, 162, y, 14, "#d8302f")
        rr(c, 0, 520, w, 120, 0, "#e4e8ee"); text(c, "EARNED TODAY:", 340, 580, 58, "#2b3a55"); text(c, "$400" if n == 0 else "$0", 790, 580, 104, "#1f9a63" if n == 0 else "#d8302f")
    card("board%d" % n, 1000, 640, "#f6f7f9", f)
board(0); board(1)


def sucker(c, w, h):
    text(c, "PEOPLE WHO", w / 2, 90, 88, "#2b2b2b"); text(c, "FELL FOR IT", w / 2, 185, 88, "#d8302f"); line(c, 70, 250, w - 70, 250, 6, "#2b2b2b")
    for i, (s, k) in enumerate((("1. Kubo", 3), ("2. Linda", 1), ("3. Gary's mom", 1), ("4. Kubo again?", 0))):
        y = 345 + i * 140; text(c, s, 300, y, 66, "#1f4fa8", fit=440, rot=-1); line(c, 70, y + 56, w - 70, y + 56, 3, "#b9c4d6")
        for q in range(k): circ(c, 570 + q * 58, y, 22, "#ffcf3a"); circ(c, 570 + q * 58, y, 22, "#c8901a", 5)
card("list", 760, 960, "#fffbe9", sucker)


def burger(c, x, y, s):
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - s, y - s * 0.95, x + s, y + s * 0.75), 180, 180); p.close(); c.drawPath(p, pt("#e59a3c")); rr(c, x - s * 1.05, y - s * 0.10, s * 2.1, s * 0.20, s * 0.1, "#63b04a"); rr(c, x - s, y + s * 0.10, s * 2, s * 0.25, s * 0.1, "#6b3a22"); rr(c, x - s, y + s * 0.38, s * 2, s * 0.30, s * 0.14, "#e59a3c")
    for dx, dy in ((-0.5, -0.5), (0, -0.68), (0.45, -0.48), (-0.15, -0.38), (0.25, -0.3)): c.drawOval(skia.Rect.MakeXYWH(x + dx * s - s * 0.07, y + dy * s - s * 0.04, s * 0.14, s * 0.09), pt("#fff3cf"))
def planet(c, x, y, s): burger(c, x, y, s); c.save(); c.translate(x, y); c.rotate(-16); c.drawOval(skia.Rect.MakeLTRB(-s * 1.75, -s * 0.42, s * 1.75, s * 0.42), pt("#ffe08a", stroke=s * 0.13)); c.restore(); c.save(); c.clipRect(skia.Rect.MakeLTRB(x - s * 1.2, y - s * 1.1, x + s * 1.2, y - s * 0.02)); burger(c, x, y, s); c.restore()
card("bplanet", 1000, 620, "#c0262b", lambda c, w, h: (planet(c, w / 2, 210, 130), text(c, "BURGER", w / 2, 430, 130, "#ffe08a"), text(c, "PLANET", w / 2, 545, 110, "#ffffff")))
card("gift", 640, 400, "#c0262b", lambda c, w, h: (planet(c, 165, 190, 72), text(c, "GIFT CARD", 445, 100, 50, "#ffe08a"), text(c, "$50", 470, 215, 130, "#ffffff"), text(c, "BURGER PLANET", w / 2, 345, 56, "#ffe08a")))
card("gift_b", 640, 400, "#a31d22", lambda c, w, h: (rr(c, 0, 50, w, 70, 0, "#2a1012"), rr(c, 60, 180, 520, 90, 10, "#f4ead0"), text(c, "4821 7730 0915 2264", w / 2, 225, 46, "#2b2b2b", fit=490), text(c, "never read this to a stranger", w / 2, 330, 34, "#ffe08a", fit=520)))
card("bcard", 860, 540, "#1f5fb8", lambda c, w, h: (rr(c, 0, 60, w, 96, 0, "#14161c"), rr(c, 60, 210, 480, 74, 6, "#f4f5f8"), text(c, "Kubo", 200, 247, 50, "#26406e"), text(c, "LOST? SCAMMED? CALL US:", w / 2, 345, 40, "#d7e6ff"), rr(c, 110, 390, 640, 110, 26, "#ffffff"), text(c, "THE NUMBER ON THE BACK", w / 2, 445, 44, "#1f5fb8", fit=600)))


def serving(n):
    card("serving%d" % n, 1100, 560, "#11141b", lambda c, w, h: (text(c, "NOW SERVING", w / 2, 100, 92, "#ffffff"), rr(c, 180, 170, w - 360, 330, 30, "#1d222d"), text(c, str(n), w / 2, 335, 290, "#ff5a3c")))
serving(3); serving(4)
card("ticket", 420, 560, "#fffdf2", lambda c, w, h: (text(c, "YOUR NUMBER", w / 2, 80, 48, "#2b2b2b"), text(c, "900", w / 2, 260, 190, "#d8302f"), text(c, "thank you for holding", w / 2, 430, 32, "#5b6070", fit=360), [line(c, 60 + k * 26, 480, 60 + k * 26, 530, 6 + k % 3 * 4, "#2b2b2b") for k in range(13)]))
for n, a, b, bg, fg in (("moo", "PLEASE", "MOO", "#ffffff", "#d8302f"), ("loud", "YOUR CALL IS", "IMPORTANT", "#ffd23d", "#a8221f"), ("press", "1 ENGLISH", "2 LOUDER", "#2f6fd6", "#ffffff")):
    card("sign_" + n, 900, 560, bg, lambda c, w, h, a=a, b=b, fg=fg: (rr(c, 24, 24, w - 48, h - 48, 30, fg, 14), text(c, a, w / 2, 170, 110, fg, fit=740), text(c, b, w / 2, 370, 220, fg, fit=740)))
def can(c, x, y, s): rr(c, x - s * 0.5, y - s * 0.7, s, s * 1.4, s * 0.1, "#f2a33c"); rr(c, x - s * 0.5, y - s * 0.3, s, s * 0.6, 0, "#fff3d8"); circ(c, x, y, s * 0.2, "#f0803c"); rr(c, x - s * 0.52, y - s * 0.76, s * 1.04, s * 0.12, s * 0.05, "#c9ced6")
card("peach", 620, 860, "#ffe9c9", lambda c, w, h: (can(c, w / 2, 330, 330), text(c, "PEACHES", w / 2, 690, 110, "#d9622b", fit=540), text(c, "PRESS 3", w / 2, 785, 64, "#8a4a2a")))
card("patience", 620, 860, "#dff0f2", lambda c, w, h: (circ(c, w / 2, 330, 190, "#ffffff"), circ(c, w / 2, 330, 190, "#2b5f6b", 18), line(c, w / 2, 330, w / 2, 200, 16, "#2b5f6b"), line(c, w / 2, 330, w / 2 + 90, 380, 16, "#d8302f"), text(c, "ALMOST", w / 2, 640, 100, "#2b5f6b"), text(c, "THERE", w / 2, 740, 100, "#2b5f6b")))
card("keys", 900, 300, "#2a2e38", lambda c, w, h: [rr(c, 20 + i * 87, 20 + j * 88, 76, 76, 12, "#e9ebf0" if (i + j * 3) % 7 else "#aeb6c6") for i in range(10) for j in range(3)])
card("screen", 900, 560, "#0f2b3c", lambda c, w, h: (rr(c, 30, 30, w - 60, 70, 12, "#1d4b66"), text(c, "VICTIM: KUBO", 250, 66, 42, "#ffffff"), [rr(c, 40, 130 + i * 62, 300 + (i * 97) % 380, 34, 8, "#3d7f9e") for i in range(6)], text(c, "$400", 720, 420, 110, "#7ee0a6")))
card("pad", 640, 800, "#fff6b8", lambda c, w, h: ([line(c, 30, 130 + i * 90, w - 30, 130 + i * 90, 3, "#d9c87a") for i in range(8)], text(c, "CODE:", 170, 85, 70, "#1f4fa8"), text(c, "7", 120, 180, 80, "#1f4fa8"), line(c, 60, 180, 180, 176, 9, "#d8302f"), text(c, "4", 120, 275, 80, "#1f4fa8"), text(c, "14", 130, 365, 80, "#1f4fa8"), line(c, 60, 365, 200, 360, 9, "#d8302f"), text(c, "achoo", 190, 455, 70, "#1f4fa8"), text(c, "WHY", 320, 620, 200, "#d8302f", rot=-8)))
card("sky", 1024, 512, "#9fd0f2", lambda c, w, h: [(circ(c, x + d * 40, y, 46 - abs(d) * 9, "#ffffff")) for x, y in ((180, 130), (620, 90), (880, 190)) for d in (-2, -1, 0, 1, 2)])
def skyline(c, w, h):
    import random
    R_ = random.Random(4)
    for col, y0 in (("#33406a", 200), ("#232c4c", 290)):
        x = 0
        while x < w:
            q = R_.randrange(60, 130); t = y0 + R_.randrange(0, 130); rr(c, x, t, q, h - t, 0, col); [rr(c, x + 12 + i * 24, t + 18 + j * 34, 12, 18, 2, "#ffd98a") for i in range((q - 16) // 24) for j in range((h - t) // 34) if R_.random() < 0.35]; x += q + 4
card("dusk", 1024, 512, "#4a4f86", lambda c, w, h: (rr(c, 0, 0, w, 120, 0, "#3a3f74"), circ(c, 820, 110, 44, "#ffe9b8"), skyline(c, w, h)))
print("sc art hazır")


# ------------------------------------------------------------------ pencere dışı: gök, dağlar, uzak şehir
def far(tod):
    import random
    SK = dict(day=("#8fc3ea", "#dcedf5"), sunset=("#5b5f9e", "#ffc08a"), night=("#141a3a", "#3a4378"))[tod]; M_ = dict(day=("#a9c0d6", "#8fabc4", "#7f9f9c"), sunset=("#a886a8", "#87719c", "#6c5f86"), night=("#2f3a68", "#28315a", "#222a4c"))[tod]; BL = dict(day=("#b9c4cf", "#a3b2c0"), sunset=("#8d749c", "#765f8a"), night=("#252d55", "#1e2547"))[tod]
    s = skia.Surface(2048, 1024); c = s.getCanvas(); W_, H_ = 2048, 1024; hz = 700
    c.drawRect(skia.Rect(0, 0, W_, H_), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 60), (0, hz)], [skia.Color(*[int(x[i:i + 2], 16) for i in (1, 3, 5)]) for x in SK])))
    r = random.Random(8); so = skia.Paint(AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9))
    if tod == "night": [circ(c, r.uniform(0, W_), r.uniform(0, 520), r.uniform(1.2, 2.6), "#c9d4ff") for _ in range(90)]; circ(c, 1210, 300, 40, "#fdf3d2")
    else:
        so.setColor(skia.Color(255, 255, 255, 190 if tod == "day" else 110) if tod == "day" else skia.Color(255, 214, 190, 120))
        for _ in range(9):
            x, y = r.uniform(0, W_), r.uniform(200, 520); [c.drawOval(skia.Rect.MakeXYWH(x + d * 46, y - 18 + abs(d) * 9, 120, 46 - abs(d) * 8), so) for d in (-2, -1, 0, 1, 2)]
    for k, (col, y0, a) in enumerate(((M_[0], 560, 120), (M_[1], 620, 80))):                     # iki sıra dağ
        p = skia.Path(); p.moveTo(0, H_); x = 0; p.lineTo(0, y0)
        while x < W_: d = r.uniform(70, 170); x += d; p.lineTo(x, y0 - r.uniform(0.2, 1) * a if k == 0 else y0 - r.uniform(0, 1) * a); x += r.uniform(50, 130); p.lineTo(x, y0 + r.uniform(0, 26))
        p.lineTo(W_, H_); p.close(); c.drawPath(p, pt(col))
    for k, col in enumerate(BL):                                                                 # uzak şehir
        x = 0
        while x < W_:
            q = r.randrange(26, 60); t = 690 + 26 * k - r.randrange(10, 74); c.drawRect(skia.Rect(x, t, x + q, H_), pt(col))
            if tod != "day": [c.drawRect(skia.Rect.MakeXYWH(x + 6 + 10 * i, t + 8 + 14 * j, 4, 6), pt("#ffdc9a")) for i in range((q - 8) // 10) for j in range(5) if r.random() < (0.5 if tod == "night" else 0.25)]
            x += q + r.randrange(0, 14)
    c.drawRect(skia.Rect(0, 760, W_, H_), pt(M_[2])); s.makeImageSnapshot().save(OUT + "sc_far_%s.png" % tod, skia.kPNG)
[far(t) for t in ("day", "sunset", "night")]


# ------------------------------------------------------------------ 2. tur: odaların yüzeyleri
import math, random, sys
sys.path.insert(0, HERE); import shots as X


def sprig(c, x, y, s, col, rot):
    """Sakin duvar kâğıdı dalı: ince sap, çift sıra yaprak."""
    c.save(); c.translate(x, y); c.rotate(rot); line(c, 0, s, 0, -s * 0.8, s * 0.05, col)
    for k in range(4):
        for d in (-1, 1): c.save(); c.translate(0, s * (0.62 - 0.42 * k)); c.rotate(d * 52); c.drawOval(skia.Rect.MakeXYWH(-s * 0.075, -s * 0.46, s * 0.15, s * 0.44), pt(col)); c.restore()
    c.drawOval(skia.Rect.MakeXYWH(-s * 0.075, -s * 1.16, s * 0.15, s * 0.42), pt(col)); c.restore()
def paper_(c, w, h):
    for i in range(4): rr(c, i * w / 4, 0, w / 8, h, 0, "#3d6070")
    for i, (x, y) in enumerate(((.125, .25), (.625, .25), (.375, .75), (.875, .75))): sprig(c, x * w, y * h, 92, "#557a88", -8 if i % 2 else 8)
card("wallp", 1024, 1024, "#416676", paper_)


def note(c, x, y, w, h, col, rot, t=(), fs=40, fg="#2b3a55", pin="#d8302f"):
    c.save(); c.translate(x, y); c.rotate(rot); rr(c, -w / 2 + 6, -h / 2 + 8, w, h, 4, "#8a6236"); rr(c, -w / 2, -h / 2, w, h, 4, col); [text(c, s, 0, -h / 2 + 54 + i * (fs + 14), fs, fg, fit=w - 30) for i, s in enumerate(t)]; circ(c, 0, -h / 2 + 14, 11, pin) if pin else None; c.restore()
def cork(n):
    """Mantar pano: 0 boş gibi, 1 menü planı, 2 STEVE = KEVIN?, 3 GARY bulundu."""
    def f(c, w, h):
        r = random.Random(2); [circ(c, r.uniform(0, w), r.uniform(0, h), r.uniform(1.5, 4), ("#b98a57", "#d3a873", "#a97c4b")[k % 3]) for k in range(900)]
        note(c, 1010, 170, 220, 230, "#fff3b8", 4, ("milk", "soup", "fish food"), 42); note(c, 1040, 560, 230, 170, "#dcecf5", -5, ("water", "plant!"), 44)
        c.save(); c.translate(1000, 790); c.rotate(3); rr(c, -110, -70, 220, 140, 6, "#f7f4ec"); rr(c, -98, -58, 196, 96, 4, "#8fc3e0"); rr(c, -40, -20, 84, 36, 16, "#e8833a"); circ(c, 0, -62, 10, "#2f6fd6"); c.restore()
        if n >= 1:
            note(c, 330, 470, 560, 760, "#fbf7ea", -1.5); text(c, "THE PLAN", 330, 170, 74, "#d8302f", rot=-1.5)
            for y, t, col in ((270, "HELLO", "#2f6fd6"), (400, "PRESS 1", "#2f6fd6"), (530, "PRESS 2", "#2f6fd6"), (700, "HOLD... FOREVER", "#d8302f")): rr(c, 130, y - 42, 400, 84, 16, col); text(c, t, 330, y, 50, "#ffffff", fit=360)
            for y in (333, 463, 620): line(c, 330, y - 20, 330, y + 14, 9, "#2b3a55"); line(c, 314, y, 330, y + 16, 9, "#2b3a55"); line(c, 346, y, 330, y + 16, 9, "#2b3a55")
        if n >= 2: note(c, 760, 210, 250, 200, "#ffd9a8", -4, ("STEVE",), 62, "#1f4fa8"); note(c, 770, 560, 250, 200, "#ffd9a8", 5, ("KEVIN?",), 62, "#1f4fa8"); line(c, 760, 128, 770, 470, 7, "#d8302f")
        if n >= 3: c.drawOval(skia.Rect.MakeLTRB(560, 60, 960, 720), pt("#d8302f", stroke=14)); note(c, 765, 385, 330, 130, "#ffffff", 0, ("GARY!",), 84, "#d8302f")
    card("cork%d" % n, 1180, 900, "#c79a66", f)
[cork(i) for i in range(4)]


def cal(c, w, h):
    rr(c, 0, 0, w, 190, 0, "#b5483c"); text(c, "MARCH", w / 2, 100, 110, "#ffffff")
    for j in range(4):
        for i in range(5): x, y = 36 + i * 106, 226 + j * 130; rr(c, x, y, 92, 112, 8, "#eee7d8"); d = j * 5 + i + 1; text(c, str(d), x + 46, y + 52, 46, "#6d6457") if d != 12 else None
    x, y = 36 + 106, 226 + 260; rr(c, x - 12, y - 12, 116, 136, 10, "#d8302f"); text(c, "-$400", x + 46, y + 56, 50, "#ffffff", fit=104)
card("cal", 600, 760, "#fbf7ee", cal)
def dial(c, w, h): circ(c, w / 2, h / 2, w / 2, "#fbf7ee"); [line(c, w / 2 + 215 * math.sin(a), h / 2 - 215 * math.cos(a), w / 2 + 240 * math.sin(a), h / 2 - 240 * math.cos(a), 14 if k % 3 == 0 else 6, "#3a3f4a") for k in range(12) for a in [k * math.pi / 6]]
card("dial", 512, 512, "#fbf7ee", dial)
card("photo", 500, 400, "#bcd9ea", lambda c, w, h: (rr(c, 0, 250, w, 150, 0, "#7fae7a"), rr(c, 150, 130, 86, 96, 14, "#f0d2b0"), rr(c, 135, 222, 116, 130, 8, "#7c2436"), rr(c, 300, 190, 130, 70, 34, "#e8833a"), circ(c, 405, 215, 8, "#14151a")))
card("moon", 500, 640, "#e9dfcb", lambda c, w, h: (circ(c, w / 2, 230, 120, "#c98b4a"), rr(c, 60, 400, w - 120, 14, 7, "#8c6a48"), rr(c, 60, 450, w - 200, 14, 7, "#8c6a48")))
card("rent", 900, 295, "#f7f2e4", lambda c, w, h: (rr(c, 14, 14, w - 28, h - 28, 20, "#b5322e", 12), text(c, "FOR RENT", w / 2, h / 2, 170, "#b5322e", fit=800)))
# ofis
card("smile", 700, 900, "#f2d877", lambda c, w, h: (circ(c, w / 2, 330, 200, "#f7f4ec"), circ(c, 280, 280, 24, "#2b2b2b"), circ(c, 420, 280, 24, "#2b2b2b"), c.drawPath((lambda p: (p.addArc(skia.Rect.MakeLTRB(230, 230, 470, 450), 20, 140), p)[1])(skia.Path()), pt("#2b2b2b", stroke=18)), text(c, "SMILE!", w / 2, 640, 130, "#2b2b2b"), text(c, "they can hear it", w / 2, 750, 66, "#6b5a24", fit=600)))
card("stain", 512, 512, "#c3c8c2", lambda c, w, h: [c.drawOval(skia.Rect.MakeLTRB(256 - a, 256 - b, 256 + a, 256 + b), pt(k)) for a, b, k in ((210, 180, "#a89a78"), (196, 166, "#b9ae92"), (120, 96, "#aa9c7c"), (108, 84, "#b3a78a"))])
card("fabric", 256, 256, "#77868f", lambda c, w, h: [line(c, x, 0, x, h, 3, "#6f7e87") for x in range(0, 256, 16)] + [line(c, 0, y, w, y, 3, "#7f8e97") for y in range(0, 256, 16)])
for i, (bg, t) in enumerate((("#fff3a8", ("I AM", "STEVE")), ("#ffc9d6", ("rent", "due!!")), ("#c8ecc4", ("FEED", "GOLDFISH")), ("#fff3a8", ("I AM", "KEVIN")))): card("sticky%d" % i, 300, 300, bg, lambda c, w, h, t=t: [text(c, s, w / 2, 110 + 90 * k, 66, "#2b3a55", fit=260, rot=-3) for k, s in enumerate(t)])
# salon
for n, a, b in (("h3", "3 HOURS", "from this point"), ("h2", "2 HOURS", "from this point")): card(n, 1100, 382, "#2f5f66", lambda c, w, h, a=a, b=b: (text(c, a, w / 2, 140, 170, "#fff3d8"), text(c, b, w / 2, 290, 78, "#bfe0dc", heavy=False)))
card("onecall", 900, 300, "#f7f2e4", lambda c, w, h: (rr(c, 12, 12, w - 24, h - 24, 18, "#33435a", 10), text(c, "1 CALL PER DAY", w / 2, h / 2, 130, "#33435a", fit=780)))
card("nine", 1400, 420, "#dfe9e6", lambda c, w, h: (rr(c, 0, 0, w, 60, 0, "#d8302f"), rr(c, 0, h - 60, w, 60, 0, "#d8302f"), text(c, "900 IN LINE", w / 2, h / 2, 210, "#d8302f", fit=1240)))
card("news", 700, 500, "#f1ede0", lambda c, w, h: (text(c, "THE DAILY WOOL", w / 2, 70, 70, "#2b2b2b", fit=640), line(c, 30, 120, w - 30, 120, 5, "#2b2b2b"), rr(c, 40, 150, 290, 200, 0, "#b9b3a2"), [rr(c, 360, 155 + 34 * k, 300 - (k * 53) % 120, 14, 4, "#8d8878") for k in range(9)], [rr(c, 40, 375 + 34 * k, 290 - 60 * k, 14, 4, "#8d8878") for k in range(3)]))


def timer(n):
    """Görüşme ekranı: sayaç ve saat çekimin gerçek saatinden, her saniye bir resim."""
    m, call, _ = X.clock(n)
    if call is None: return
    for k in range(int(math.ceil(X.SPAN[n][1])) + 1):
        q = call + k; mm = int(m + k / 60); tx = "%d:%02d" % ((mm // 60 - 1) % 12 + 1, mm % 60); tt = "%02d:%02d:%02d" % (q // 3600, q // 60 % 60, q % 60); who = ("STEVE", "") if n.startswith("zz") else ("KEVIN", "(Steve)")
        def f(c, w, h): c.scale(.5, .5); w = 720; status(c, w, tx); text(c, who[0], w / 2, 300, 120, "#ffffff"); text(c, who[1], w / 2, 410, 56, "#9aa3b5", heavy=False); text(c, tt, w / 2, 620, 120, "#7ee0a6"); circ(c, w / 2, 1190, 92, "#e5484d"); handset(c, w / 2, 1180, 42, "#ffffff", 135)
        card("tm_%s_%d" % (n, k), 360, 720, "#16233d", f)
[timer(n) for n in X.PART if n[0] in "ho"]
card("call1", 720, 1440, "#16233d", lambda c, w, h: (status(c, w, "2:04"), text(c, "MY BANK", w / 2, 300, 110, "#ffffff"), text(c, "(not my bank)", w / 2, 410, 50, "#9aa3b5", heavy=False), text(c, "00:04:10", w / 2, 620, 120, "#7ee0a6"), circ(c, w / 2, 1190, 92, "#e5484d"), handset(c, w / 2, 1180, 42, "#ffffff", 135)))
open(OUT + "sc_art_ok", "w").write("ok")
