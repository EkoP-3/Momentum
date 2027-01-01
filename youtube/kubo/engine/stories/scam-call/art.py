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
        text(c, "SMILE! THEY CAN HEAR IT", w / 2, 575, 48, "#1f9a63", rot=1)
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
