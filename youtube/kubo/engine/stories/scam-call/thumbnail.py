"""Küçük resim: python thumbnail.py <Kubo karesi> <Gary karesi> <çıktı.jpg>  (iki yarım, eğik ayraç, 3 saatlik sayaç)"""
import sys, skia
sys.path.insert(0, __file__.rsplit("/", 1)[0] + "/../market-tricks")
from paper import font, pt
W, H = 1920, 1080; s = skia.Surface(W, H); c = s.getCanvas(); L = skia.SamplingOptions(skia.CubicResampler.Mitchell())
A = skia.Path(); A.addPoly([(0, 0), (1010, 0), (890, H), (0, H)], True); B = skia.Path(); B.addPoly([(1010, 0), (W, 0), (W, H), (890, H)], True)
def half(f, path, cx, cy, k, tx, ty, warm, g=(1, 1, 1)):
    im = skia.Image.open(f); c.save(); c.clipPath(path, True); w, h = 1920 * k, 1080 * k; c.drawImageRect(im, skia.Rect.MakeXYWH(tx - cx * k, ty - cy * k, w, h), L, skia.Paint(ColorFilter=skia.ColorFilters.Matrix([g[0], 0, 0, 0, 0, 0, g[1], 0, 0, 0, 0, 0, g[2], 0, 0, 0, 0, 0, 1, 0])))
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=warm)); c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 560), (0, H)], [skia.Color(10, 8, 20, 0), skia.Color(10, 8, 20, 215)]))); c.restore()
half(sys.argv[1], A, 958, 400, 1.50, 400, 400, skia.Color(255, 220, 160, 10), (1.10, 1.24, 1.34)); half(sys.argv[2], B, 945, 400, 1.14, 1520, 420, skia.Color(255, 30, 30, 30))
q = skia.Paint(Color=skia.ColorWHITE, AntiAlias=True, StrokeWidth=16, Style=skia.Paint.kStroke_Style); c.drawLine(1010, -10, 890, H + 10, q)
def word(t, x, y, sz, col, e=34):
    f = font(sz); x -= f.measureText(t) / 2; o = pt("#140d1c", stroke=e); o.setStrokeJoin(skia.Paint.kRound_Join); c.drawString(t, x + 6, y + 12, f, o); c.drawString(t, x, y, f, o); c.drawString(t, x, y, f, pt(col))
c.save(); c.translate(958, 395); c.rotate(7)                                                  # ortadaki telefon: süren görüşme
def rr(x, y, w, h, r, col, blur=0): p = skia.Paint(Color=skia.Color(*col), AntiAlias=True); blur and p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur)); c.drawRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r, p)
def ct(t, y, sz, col): f = font(sz); c.drawString(t, -f.measureText(t) / 2, y, f, pt(col))
rr(-186, -318, 400, 690, 56, (0, 0, 0, 150), 26); rr(-196, -344, 392, 690, 56, (255, 255, 255)); rr(-184, -332, 368, 666, 46, (16, 20, 34)); c.drawCircle(0, -186, 78, pt("#d8302f")); ct("?", -146, 116, "#ffffff"); ct("03:00:00", 10, 74, "#37e07a")
c.drawCircle(0, 130, 62, pt("#e5322f")); q = skia.Paint(Color=skia.ColorWHITE, AntiAlias=True, StrokeWidth=20, Style=skia.Paint.kStroke_Style, StrokeCap=skia.Paint.kRound_Cap); h_ = skia.Path(); h_.moveTo(-34, 142); h_.quadTo(0, 106, 34, 142); c.drawPath(h_, q); c.restore()
word("ON HOLD", W / 2, 1030, 290, "#ffffff", 44)
s.makeImageSnapshot().save(sys.argv[3], skia.kJPEG, 93)
