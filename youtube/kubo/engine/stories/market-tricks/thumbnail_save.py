"""Üçüncü küçük resim (iki fiş): python thumbnail_save.py fis            -> fiş dokuları (assets/generated/mk_sv_*.png)
                               python thumbnail_save.py <save karesi.png> <çıktı.jpg>"""
import random, sys, skia
from paper import pt, font, GEN
B1 = [("SPRINKLES", "4.99"), ("GOLDEN FLOUR", "5.49")] + [("PEACHES", "1.25")] * 8 + [("QUACK-O'S", "5.79"), ("MILK", "3.89"), ("SINGING FISH", "9.99"), ("BATTERIES", "4.98"), ("CHOCO BOP", "1.99")]
B2 = [("FLOUR", "2.29"), ("SUGAR", "2.49"), ("EGGS", "3.99"), ("BUTTER", "4.29"), ("MILK", "3.89")]


def rec(name, items, total, col, rep=1, lh=92, w=900):
    items = items * rep; h = 330 + lh * len(items) + 330; s = skia.Surface(w, h); c = s.getCanvas(); c.clear(skia.Color(252, 250, 244)); k = "#23252c"
    def mid(t, y, z, cl=k): f = font(z); c.drawString(t, (w - f.measureText(t)) / 2, y, f, pt(cl))
    def dash(y): p = pt("#8b8d94", stroke=5); p.setPathEffect(skia.DashPathEffect.Make([22, 14], 0)); c.drawLine(50, y, w - 50, y, p)
    mid("SHOP MORE", 150, 110); mid("THANK YOU FOR SHOPPING", 215, 40, "#6b6e78"); dash(265); f = font(54); y = 350
    for n, p in items: c.drawString(n, 55, y, f, pt(k)); c.drawString(p, w - 55 - f.measureText(p), y, f, pt(k)); y += lh
    dash(y - 20); f = font(84); c.drawString("TOTAL", 55, y + 95, f, pt(k)); f = font(118); c.drawString(total, w - 55 - f.measureText(total), y + 105, f, pt(col)); r = random.Random(3); x = 120
    while x < w - 130: q = r.choice((6, 10, 16)); c.drawRect(skia.Rect(x, y + 165, x + q, y + 255), pt(k)); x += q + r.choice((6, 10, 14))
    s.makeImageSnapshot().save(GEN + name + ".png"); print(name, w, h)


if sys.argv[1] == "fis":
    rec("sv_long", B1, "$47.12", "#d8232a"); rec("sv_short", B2, "$16.95", "#0c8f55"); sys.exit()
W, H = 1920, 1080; s = skia.Surface(W, H); c = s.getCanvas(); C = skia.Color; GS = skia.GradientShader
c.drawImageRect(skia.Image.open(sys.argv[1]), skia.Rect(0, 0, W, H), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=GS.MakeRadial((960, 560), 1240, [C(2, 12, 10, 0), C(2, 12, 10, 0), C(2, 12, 10, 170)], [0, 0.6, 1])))


def word(t, x, y, z, cols, glow=None, center=False):
    f = font(z); x = x - f.measureText(t) / 2 if center else x
    for b, a, dy in ((30, 200, 10), (8, 220, 6)): c.drawString(t, x, y + dy, f, skia.Paint(Color=C(0, 8, 6, a), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, b)))
    if glow: c.drawString(t, x, y, f, skia.Paint(Color=C(*glow, 120), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 34)))
    c.drawString(t, x, y, f, skia.Paint(AntiAlias=True, Shader=GS.MakeLinear([(0, y - z * 0.75), (0, y)], cols)))


word("$47", 62, 296, 292, [C(255, 128, 112), C(236, 42, 48)]); f = font(292); w = f.measureText("$17"); word("$17", W - 62 - w, 296, 292, [C(190, 255, 205), C(46, 214, 122)], (40, 220, 130))
a, b = 62 + f.measureText("$47"), W - 62 - w; m = (a + b) / 2; word("SAME LIST", m, 122, 84, [C(255, 255, 255), C(226, 234, 230)], center=True)
q = skia.Path(); x0, x1, y = m - 195, m + 195, 190; q.addPoly([(x0, y - 11), (x1 - 62, y - 11), (x1 - 62, y - 38), (x1, y), (x1 - 62, y + 38), (x1 - 62, y + 11), (x0, y + 11)], True)
c.save(); c.translate(0, 8); c.drawPath(q, skia.Paint(Color=C(0, 8, 6, 200), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))); c.restore()
c.drawPath(q, skia.Paint(AntiAlias=True, Shader=GS.MakeLinear([(x0, 0), (x1, 0)], [C(236, 60, 56), C(250, 196, 84), C(60, 220, 130)])))
s.makeImageSnapshot().save(sys.argv[2], skia.kJPEG, 94)
