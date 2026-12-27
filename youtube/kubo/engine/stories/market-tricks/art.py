"""Uydurma markaların etiketleri ve market tabelaları -> assets/generated/mk_*.png"""
import math, os, random
import skia
R = os.path.expanduser("~/town-story-engine/assets"); OUT = R + "/generated/"
_F = {}


def font(sz, heavy=True):
    k = "Montserrat-900.ttf" if heavy else "Montserrat-800.ttf"
    if k not in _F: _F[k] = skia.Typeface.MakeFromFile(R + "/fonts/" + k)
    return skia.Font(_F[k], sz)


def hx(c, a=255):
    c = c.lstrip("#"); return skia.Color(int(c[:2], 16), int(c[2:4], 16), int(c[4:6], 16), a)


def pt(c, a=255, stroke=0):
    p = skia.Paint(AntiAlias=True, Color=hx(c, a))
    if stroke: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeJoin(skia.Paint.kRound_Join); p.setStrokeCap(skia.Paint.kRound_Cap)
    return p


def text(c, s, x, y, sz, col, out=None, ow=0, fit=None, heavy=True, rot=0):
    """Centred on x, y; shrinks to fit."""
    if not s: return sz
    f = font(sz, heavy)
    if fit and f.measureText(s) > fit: sz *= fit / f.measureText(s); f = font(sz, heavy)
    c.save(); c.translate(x, y); c.rotate(rot); w = f.measureText(s); b = skia.TextBlob(s, f); yy = sz * 0.36
    if out: c.drawTextBlob(b, -w / 2, yy, pt(out, stroke=ow))
    c.drawTextBlob(b, -w / 2, yy, pt(col)); c.restore(); return sz


def img(name, w, h, fn, bg="#ffffff"):
    s = skia.Surface(w, h); c = s.getCanvas(); c.clear(hx(bg)); fn(c, w, h); s.makeImageSnapshot().save(OUT + "mk_" + name + ".png", skia.kPNG)


def burst(c, x, y, r, n, col, k=0.72):
    p = skia.Path()
    for i in range(2 * n):
        a = math.pi * i / n; q = r if i % 2 == 0 else r * k; (p.lineTo if i else p.moveTo)(x + q * math.cos(a), y + q * math.sin(a))
    p.close(); c.drawPath(p, pt(col))


def cloud(c, x, y, s, col):
    for dx, dy, r in ((-0.9, 0.1, 0.55), (-0.35, -0.3, 0.7), (0.4, -0.2, 0.62), (0.95, 0.15, 0.48), (0, 0.25, 0.75)): c.drawCircle(x + dx * s, y + dy * s, r * s, pt(col))


def duck(c, x, y, s, hat=False):
    """Yellow duck head and body, faces right."""
    c.save(); c.translate(x, y); c.scale(s, s); Y, Y2, O, K = pt("#ffd12e"), pt("#f2b713"), pt("#f5852a"), pt("#23262e")
    p = skia.Path(); p.moveTo(-1.15, 0.35); p.cubicTo(-1.5, -0.35, -1.25, -0.5, -0.85, -0.1); p.cubicTo(-0.4, 0.1, 0.0, -0.1, 0.15, -0.3); p.lineTo(0.9, -0.2); p.cubicTo(1.15, 0.6, 0.7, 1.15, -0.1, 1.15); p.cubicTo(-0.8, 1.15, -1.1, 0.8, -1.15, 0.35); c.drawPath(p, Y)
    c.drawOval(skia.Rect(-0.65, 0.2, 0.25, 0.8), Y2); c.drawCircle(0.45, -0.7, 0.62, Y)
    b = skia.Path(); b.moveTo(0.92, -0.82); b.cubicTo(1.3, -0.95, 1.6, -0.72, 1.62, -0.6); b.cubicTo(1.4, -0.38, 1.1, -0.38, 0.9, -0.48); b.close(); c.drawPath(b, O)
    c.drawCircle(0.62, -0.85, 0.17, pt("#ffffff")); c.drawCircle(0.67, -0.84, 0.09, K); c.restore()


def peach(c, x, y, r):
    c.drawCircle(x, y, r, pt("#f79a4b")); c.drawCircle(x - r * 0.28, y - r * 0.2, r * 0.6, pt("#fbb46c", 150)); p = skia.Path(); p.moveTo(x, y - r); p.cubicTo(x + r * 0.5, y - r * 0.4, x + r * 0.3, y + r * 0.5, x, y + r * 0.9); c.drawPath(p, pt("#d9702a", stroke=r * 0.08))
    l = skia.Path(); l.moveTo(x, y - r); l.cubicTo(x + r * 0.3, y - r * 1.7, x + r * 1.0, y - r * 1.5, x + r * 1.1, y - r * 1.2); l.cubicTo(x + r * 0.7, y - r * 0.9, x + r * 0.3, y - r * 0.9, x, y - r); c.drawPath(l, pt("#5da84c"))


def sprinkles(c, w, h, n, seed=1, y0=0, y1=1.0, L=26, W=11):
    r = random.Random(seed)
    for _ in range(n):
        x, y, a = r.uniform(0, w), r.uniform(y0 * h, y1 * h), r.uniform(0, math.pi); c.drawLine(x - L * math.cos(a), y - L * math.sin(a), x + L * math.cos(a), y + L * math.sin(a), pt(r.choice(["#ff4d6d", "#ffd23f", "#35c2f0", "#6fdc6f", "#b06cf5", "#ff9142"]), stroke=W * 2))


def cereal(c, w, h):
    c.drawRect(skia.Rect(0, 0, w, h), pt("#1f7fd6")); burst(c, w / 2, h * 0.60, w * 0.75, 18, "#3a98ea", 0.6); text(c, "QUACK-O'S", w / 2, h * 0.17, 120, "#ffffff", "#123f78", 26, w * 0.9)
    c.drawOval(skia.Rect(w * 0.08, h * 0.80, w * 0.92, h * 1.12), pt("#ffffff")); duck(c, w * 0.44, h * 0.56, w * 0.24)
    for i in range(9): c.drawCircle(w * (0.18 + 0.08 * i), h * (0.86 + 0.03 * (i % 2)), w * 0.045, pt("#e0a24a", stroke=w * 0.03))
    text(c, "CRUNCHY CORN RINGS", w / 2, h * 0.27, 34, "#ffe27a", fit=w * 0.8)


def flour_gold(c, w, h):
    c.drawRect(skia.Rect(0, 0, w, h), pt("#fff6e0")); c.drawRect(skia.Rect(0, h * 0.62, w, h), pt("#e0a63a")); cloud(c, w / 2, h * 0.60, w * 0.22, "#ffffff"); text(c, "GOLDEN", w / 2, h * 0.20, 92, "#b8801f", fit=w * 0.86); text(c, "CLOUD", w / 2, h * 0.36, 110, "#b8801f", fit=w * 0.86); text(c, "PREMIUM FLOUR", w / 2, h * 0.88, 44, "#ffffff", fit=w * 0.8)


def flour_plain(c, w, h):
    c.drawRect(skia.Rect(0, 0, w, h), pt("#efece4")); c.drawRect(skia.Rect(0, h * 0.36, w, h * 0.66), pt("#5b7a9a")); text(c, "FLOUR", w / 2, h * 0.51, 118, "#ffffff", fit=w * 0.82); text(c, "ALL PURPOSE", w / 2, h * 0.76, 40, "#5b7a9a", fit=w * 0.7)


def can(c, w, h):
    c.drawRect(skia.Rect(0, 0, w, h), pt("#ffd98a")); c.drawRect(skia.Rect(0, h * 0.80, w, h), pt("#e8642f"))
    for k in range(2): x = w * (0.25 + 0.5 * k); peach(c, x, h * 0.55, h * 0.18); text(c, "SUNNY PEACHES", x, h * 0.18, 62, "#c8431c", fit=w * 0.44)


def box_art(title, sub, bg, fg, band, shape):
    def fn(c, w, h):
        c.drawRect(skia.Rect(0, 0, w, h), pt(bg)); c.drawRect(skia.Rect(0, h * 0.74, w, h), pt(band)); shape(c, w, h); text(c, title, w / 2, h * 0.18, 100, fg, fit=w * 0.86); text(c, sub, w / 2, h * 0.87, 44, "#ffffff", fit=w * 0.78)
    return fn


def dots(col, n=5, r=0.09, ring=False): return lambda c, w, h: [c.drawCircle(w * (0.26 + 0.24 * (i % 3)), h * (0.40 + 0.18 * (i // 3)), w * r, pt(col, stroke=w * 0.05 if ring else 0)) for i in range(n + 1)]
def bars(col, n=6): return lambda c, w, h: [c.drawLine(w * (0.2 + 0.1 * i), h * 0.34, w * (0.26 + 0.1 * i), h * 0.66, pt(col, stroke=w * 0.045)) for i in range(n)]
def leaf(col): return lambda c, w, h: [c.drawOval(skia.Rect.MakeXYWH(w * (0.22 + 0.2 * i), h * (0.36 + 0.06 * (i % 2)), w * 0.17, h * 0.26), pt(col)) for i in range(3)]


def sign(txt, bg, fg, sub=None):
    def fn(c, w, h):
        c.drawRoundRect(skia.Rect(0, 0, w, h), 30, 30, pt(bg)); text(c, txt, w / 2, h * (0.42 if sub else 0.5), h * 0.52, fg, fit=w * 0.86)
        if sub: text(c, sub, w / 2, h * 0.80, h * 0.2, fg, fit=w * 0.8, heavy=False)
    return fn


def tag(d, c_, unit="", name="", bg="#fff3a8"):
    """Shelf price tag: big dollars, small cents, tiny unit price in the corner."""
    def fn(c, w, h):
        c.drawRect(skia.Rect(0, 0, w, h), pt(bg)); c.drawRect(skia.Rect(0, 0, w, h * 0.2), pt("#d8302f")); text(c, name, w / 2, h * 0.105, h * 0.13, "#ffffff", fit=w * 0.92)
        f1, f2 = font(h * 0.66), font(h * 0.34); a = f1.measureText(d); b = f2.measureText(c_); s = f2.measureText("$"); x = (w - a - b - s) / 2; K = pt("#1b1c22"); c.drawString("$", x, h * 0.52, f2, K); c.drawString(d, x + s, h * 0.80, f1, K); c.drawString(c_, x + s + a, h * 0.52, f2, K)
        if unit: f3 = font(h * 0.095, False); c.drawString(unit, w - f3.measureText(unit) - w * 0.03, h * 0.955, f3, K)
    return fn


def receipt(items, total, w=600, lh=64):
    def fn(c, W, H):
        c.drawRect(skia.Rect(0, 0, W, H), pt("#fbfaf5")); text(c, "SHOP MORE!", W / 2, 70, 72, "#26272d"); text(c, "THANK YOU, COME AGAIN", W / 2, 130, 28, "#6b6c74", heavy=False); y = 200
        for a, b in items:
            f = font(38, False); c.drawString(a, 40, y, f, pt("#26272d")); c.drawString(b, W - 40 - f.measureText(b), y, f, pt("#26272d")); y += lh
        c.drawLine(40, y - 20, W - 40, y - 20, pt("#26272d", stroke=5)); f = font(76); c.drawString("TOTAL", 40, y + 70, font(56), pt("#26272d")); c.drawString(total, W - 40 - f.measureText(total), y + 74, f, pt("#c8322f")); r = random.Random(4); x = 60
        while x < W - 60: q = r.choice([4, 7, 11]); c.drawRect(skia.Rect(x, y + 130, x + q, y + 230), pt("#26272d")); x += q + r.choice([5, 8, 12])
    return fn


BUY1 = [("SPRINKLES", "4.99"), ("GOLDEN CLOUD", "5.49"), ("PEACHES x8", "10.00"), ("QUACK-O'S", "5.79"), ("MILK", "3.89"), ("SINGING FISH", "9.99"), ("BATTERIES", "4.98"), ("CHOCO BOP", "1.99")]
BUY2 = [("FLOUR", "2.29"), ("SUGAR", "2.49"), ("EGGS", "3.99"), ("BUTTER", "4.29"), ("MILK", "3.89")]


def main():
    img("cereal", 512, 744, cereal); img("flour_gold", 512, 690, flour_gold); img("flour_plain", 512, 690, flour_plain); img("can", 1024, 440, can)
    def spr(c, w, h):
        c.drawRect(skia.Rect(0, 0, w, h), pt("#fff7fb")); sprinkles(c, w, h, 90, 3, 0.42, 1.0); c.drawRect(skia.Rect(0, h * 0.10, w, h * 0.42), pt("#e8407a")); text(c, "PARTY RAIN", w / 2, h * 0.21, 80, "#ffffff", fit=w * 0.86); text(c, "SPRINKLES", w / 2, h * 0.34, 44, "#ffe27a", fit=w * 0.7)
    img("sprinkles", 512, 640, spr)
    img("sugar", 512, 640, box_art("SUGAR", "PURE & SWEET", "#fdfdfb", "#d8407a", "#d8407a", dots("#f3b9cf", 5, 0.075))); img("butter", 640, 330, box_art("BUTTER", "SALTED", "#ffe38a", "#c07a12", "#e8a72f", lambda c, w, h: None)); img("eggs", 640, 360, box_art("EGGS", "ONE DOZEN", "#dfe7d2", "#5d7a45", "#7c9a5e", lambda c, w, h: [c.drawOval(skia.Rect.MakeXYWH(w * (0.24 + 0.18 * i), h * 0.36, w * 0.14, h * 0.34), pt("#f6e6cf")) for i in range(3)]))
    img("milk", 512, 660, box_art("MILK", "WHOLE", "#ffffff", "#2a6fc4", "#2a6fc4", lambda c, w, h: cloud(c, w / 2, h * 0.52, w * 0.17, "#cfe2f7")))
    F = [("pasta", "NOODLE NOOK", "SPAGHETTI", "#245b8f", "#ffe27a", "#17406a", bars("#ffd98a")), ("cookies", "CRUMBS", "CHOCO COOKIES", "#f3d9b0", "#6b3a1c", "#8a4f2a", dots("#8a4f2a", 5, 0.10)), ("tea", "HUSH TEA", "MINT", "#d6ead2", "#2f6b45", "#3f8a5b", leaf("#6fb37a")), ("rice", "RIVER RICE", "LONG GRAIN", "#f7f2e4", "#c8322f", "#c8322f", bars("#d9cfae", 6)), ("crackers", "SNAPPY", "CRACKERS", "#e8502f", "#fff3d6", "#b93a1e", dots("#ffd98a", 5, 0.085)), ("oats", "MORNING OATS", "ROLLED", "#c98b4a", "#fff6e0", "#8a5a2a", dots("#f1ddb5", 5, 0.08)), ("tissue", "SOFTIES", "TISSUES", "#cfe0f7", "#3d5fa8", "#6f8fd0", lambda c, w, h: cloud(c, w / 2, h * 0.52, w * 0.15, "#ffffff")), ("mix", "FLUFFY MIX", "PANCAKES", "#ffcf4a", "#a8321e", "#d8502f", dots("#f3a13a", 2, 0.12)), ("bars", "TRAIL BARS", "OAT & HONEY", "#4f7a4a", "#fff3d6", "#35562f", bars("#d9a53c", 5)), ("soap", "BUBBLO", "DISH SOAP", "#35b5c8", "#ffffff", "#1f8797", dots("#bfeef5", 5, 0.085, True))]
    for n, t, s, bg, fg, bd, sh in F: img(n, 512, 720, box_art(t, s, bg, fg, bd, sh))
    for n, bg, col, t in (("soup", "#c8322f", "#fff3d6", "TOMATO SOUP"), ("beans", "#3f7a55", "#fff3d6", "BIG BEANS"), ("corn", "#f2c12e", "#2f6b45", "SWEET CORN")): img(n, 1024, 440, lambda c, w, h, bg=bg, col=col, t=t: (c.drawRect(skia.Rect(0, 0, w, h), pt(bg)), c.drawRect(skia.Rect(0, h * 0.30, w, h * 0.70), pt(col)), [text(c, t, w * (0.25 + 0.5 * k), h * 0.5, 80, bg, fit=w * 0.40) for k in range(2)]))
    img("choc", 512, 256, lambda c, w, h: (c.drawRect(skia.Rect(0, 0, w, h), pt("#5a2f8f")), c.drawRect(skia.Rect(0, h * 0.74, w, h), pt("#ffc93c")), text(c, "CHOCO BOP", w / 2, h * 0.40, 110, "#ffc93c", fit=w * 0.88))); img("gum", 400, 256, lambda c, w, h: (c.drawRect(skia.Rect(0, 0, w, h), pt("#ff6fa5")), text(c, "BLUB", w / 2, h * 0.45, 120, "#ffffff", fit=w * 0.8)))
    img("sign_big", 1600, 400, sign("SHOP MORE!", "#d8302f", "#ffffff")); img("sign_1", 700, 300, sign("AISLE 1", "#1f5fae", "#ffffff", "BAKING")); img("sign_3", 700, 300, sign("AISLE 3", "#1f5fae", "#ffffff", "BREAKFAST")); img("sign_dairy", 1400, 260, sign("DAIRY", "#2a6fc4", "#ffffff"))
    img("sign_limit", 900, 640, lambda c, w, h: (c.drawRect(skia.Rect(0, 0, w, h), pt("#ffd23f")), c.drawRect(skia.Rect(24, 24, w - 24, h - 24), pt("#d8302f", stroke=16)), text(c, "PEACHES", w / 2, h * 0.17, 100, "#1b1c22", fit=w * 0.8), text(c, "$1.25", w / 2, h * 0.43, 220, "#d8302f", fit=w * 0.8), c.drawRect(skia.Rect(40, h * 0.66, w - 40, h - 40), pt("#d8302f")), text(c, "LIMIT 8", w / 2, h * 0.75, 110, "#ffffff", fit=w * 0.8), text(c, "PER CUSTOMER", w / 2, h * 0.88, 50, "#ffffff", fit=w * 0.7)))
    img("sign_sub", 1120, 700, lambda c, w, h: (c.drawRect(skia.Rect(0, 0, w, h), pt("#ffd23f")), c.drawRect(skia.Rect(24, 24, w - 24, h - 24), pt("#d8302f", stroke=16)), text(c, "LIKE + SUBSCRIBE", w / 2, h * 0.17, 110, "#1b1c22", fit=w * 0.84), text(c, "$0.00", w / 2, h * 0.43, 240, "#d8302f", fit=w * 0.8), c.drawRect(skia.Rect(40, h * 0.66, w - 40, h - 40), pt("#d8302f")), text(c, "LIMIT 1", w / 2, h * 0.75, 118, "#ffffff", fit=w * 0.8), text(c, "PER CUSTOMER", w / 2, h * 0.88, 54, "#ffffff", fit=w * 0.8)))
    img("sub_on", 900, 300, lambda c, w, h: text(c, "SUBSCRIBE", w / 2, h / 2, 150, "#ffffff", fit=w * 0.86), "#e0211f"); img("sub_off", 900, 300, lambda c, w, h: text(c, "SUBSCRIBED", w / 2, h / 2, 150, "#2b2d33", fit=w * 0.86), "#d6d8dc"); img("tag_zero", 640, 400, tag("0", "00", "", "NO TRICKS"))
    img("sign_eggs", 900, 640, lambda c, w, h: (c.drawRect(skia.Rect(0, 0, w, h), pt("#ffd23f")), text(c, "EGGS", w / 2, h * 0.25, 190, "#1b1c22"), c.drawRect(skia.Rect(40, h * 0.5, w - 40, h - 40), pt("#d8302f")), text(c, "LIMIT 3", w / 2, h * 0.65, 130, "#ffffff"), text(c, "PER CUSTOMER", w / 2, h * 0.83, 56, "#ffffff")))
    T = dict(sprinkles=("4", "99", "", "PARTY RAIN SPRINKLES"), gold=("5", "49", "11.4¢ PER OZ", "GOLDEN CLOUD FLOUR"), plain=("2", "29", "4.8¢ PER OZ", "FLOUR"), cereal=("5", "79", "48¢ PER OZ", "QUACK-O'S"), sugar=("2", "49", "3.9¢ PER OZ", "SUGAR"), milk=("3", "89", "", "MILK"), fish=("9", "99", "", "SINGING FISH"), eggs=("3", "99", "", "EGGS"), butter=("4", "29", "", "BUTTER"))
    for n, (d, c_, u, t) in T.items(): img("tag_" + n, 640, 400, tag(d, c_, u, t))
    r = random.Random(9)
    for k in range(4): img("tag_x%d" % k, 320, 200, tag(str(r.randint(1, 6)), r.choice(["99", "49", "79"]), "", "", "#ffffff"))
    def lst(done=(), cross=()):
        def fn(c, w, h):
            c.drawRect(skia.Rect(0, 0, w, h), pt("#fdf8e6")); [c.drawLine(0, 190 + 118 * i, w, 190 + 118 * i, pt("#c9d8ea", stroke=4)) for i in range(7)]; c.drawLine(92, 0, 92, h, pt("#f0a8a8", stroke=4)); text(c, "MOM'S CAKE", w / 2 + 40, 100, 84, "#c8322f", fit=w * 0.7)
            for i, t in enumerate(("Flour", "Sugar", "Eggs", "Butter", "Milk")):
                y = 256 + 118 * i; c.drawRoundRect(skia.Rect(120, y - 34, 188, y + 34), 10, 10, pt("#2c2e35", stroke=7)); c.drawString(t, 226, y + 28, font(80, False), pt("#2c2e35"))
        return fn
    img("list0", 640, 928, lst())
    def rules(c, w, h):
        c.drawRect(skia.Rect(0, 0, w, h), pt("#fdf8e6")); [c.drawLine(0, 190 + 130 * i, w, 190 + 130 * i, pt("#c9d8ea", stroke=4)) for i in range(6)]; text(c, "5 RULES", w / 2, 100, 100, "#c8322f")
        for i, t in enumerate(("Round up", "Look down", "MY number", "Price per oz", "Touch nothing")): text(c, "%d" % (i + 1), 66, 262 + 130 * i, 74, "#1f5fae"); c.drawString(t, 116, 286 + 130 * i, font(64, False), pt("#2c2e35"))
    def mlist(c, w, h):
        c.drawRect(skia.Rect(0, 0, w, h), pt("#e9f3ff")); text(c, "MORRIS", w / 2, 100, 96, "#1f5fae")
        for i, t in enumerate(("Soup", "Socks", "ONE cookie", "love, Mother")): c.drawString(t, 90, 280 + 150 * i, font(80, False), pt("#2c2e35" if i < 3 else "#c8322f"))
    img("rules", 640, 928, rules); img("list_m", 640, 928, mlist); img("receipt1", 600, 1000, receipt(BUY1, "$47.12")); L1 = BUY1[:2] + [("PEACHES", "1.25")] * 8 + BUY1[3:]; img("receipt1_long", 600, 1600, receipt(L1, "$47.12", lh=72)); img("receipt2", 600, 800, receipt(BUY2, "$16.95")); print("etiketler hazır")


if __name__ == "__main__":
    main()
