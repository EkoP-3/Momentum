"""Küçük resim: python thumbnail.py <cover karesi.png> <çıktı.jpg>"""
import sys, skia
import pages as G
from paper import pt, RED, YEL, font
W, H = 1920, 1080; s = skia.Surface(W, H); c = s.getCanvas(); im = skia.Image.open(sys.argv[1]); L = skia.SamplingOptions(skia.CubicResampler.Mitchell()); c.drawImageRect(im, skia.Rect(0, 0, W, H), L)
c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (900, 0)], [skia.Color(20, 10, 30, 150), skia.Color(20, 10, 30, 0)])))
class P: pass
P.c = c; c.save(); c.scale(1.5, 1.5); G._mark(P, 9, 0, 749, 181, 330, 96, -2, edge=False); c.restore()
c.save(); c.translate(60, 340); c.rotate(-4)
for i, (w, col) in enumerate((("SO", "#ffffff"), ("SNEAKY", "#ff2a2a"))):
    sz = 250 if i == 0 else 176; f = font(sz); x, y = 0, i * 190
    q = pt("#1b1024", stroke=40); q.setStrokeJoin(skia.Paint.kRound_Join); c.drawString(w, x + 8, y + 12, f, q); c.drawString(w, x, y, f, q); c.drawString(w, x, y, f, pt(col))
c.restore(); s.makeImageSnapshot().save(sys.argv[2], skia.kJPEG, 93)
