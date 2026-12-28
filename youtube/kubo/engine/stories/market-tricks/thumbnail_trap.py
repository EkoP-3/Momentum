"""İkinci küçük resim (fare kapanı): python thumbnail_trap.py <trap karesi.png, saydam> <çıktı.jpg>"""
import sys, skia
from paper import pt, font
W, H = 1920, 1080; s = skia.Surface(W, H); c = s.getCanvas(); L = skia.SamplingOptions(skia.CubicResampler.Mitchell()); C = skia.Color; R = skia.Rect(0, 0, W, H); GS = skia.GradientShader
c.drawRect(R, skia.Paint(Shader=GS.MakeRadial((1120, 420), 1250, [C(92, 48, 150), C(44, 22, 84), C(14, 8, 32)], [0, 0.45, 1])))
p = skia.Path(); p.addPoly([(1180, -60), (1420, -60), (1960, 1100), (560, 1100)], True)                       # ışık huzmesi
c.drawPath(p, skia.Paint(AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 38), Shader=GS.MakeLinear([(0, 0), (0, 950)], [C(255, 226, 160, 120), C(255, 200, 120, 14)])))
c.drawImageRect(skia.Image.open(sys.argv[1]), R, L)
c.drawRect(R, skia.Paint(Shader=GS.MakeRadial((1000, 560), 1250, [C(8, 4, 20, 0), C(8, 4, 20, 0), C(8, 4, 20, 150)], [0, 0.62, 1])))
c.save(); c.translate(62, 218); c.rotate(-5)
for w, col, sz, y in (("IT'S A", "#ffffff", 178, 0), ("TRAP", "#ff2a2a", 190, 172)):
    f = font(sz); q = pt("#120a1e", stroke=42); q.setStrokeJoin(skia.Paint.kRound_Join); c.drawString(w, 8, y + 12, f, q); c.drawString(w, 0, y, f, q); c.drawString(w, 0, y, f, pt(col))
c.restore(); s.makeImageSnapshot().save(sys.argv[2], skia.kJPEG, 93)
