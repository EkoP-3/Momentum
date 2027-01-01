"""Hazır görsele yazı: python thumbnail_text.py <görsel> <çıktı.jpg>"""
import sys, skia
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
sys.path.insert(0, __file__.rsplit("/", 1)[0] + "/../market-tricks")
from paper import font, pt
im = Image.open(sys.argv[1]).convert("RGB"); a = np.asarray(im).astype(float).copy()
x0, x1, y0, y1 = 503, 560, 536, 606; L, R_ = a[y0:y1, x0 - 6:x0].mean(1), a[y0:y1, x0 - 6:x0].mean(1) * .97; u = np.linspace(0, 1, x1 - x0)[None, :, None]; P = L[:, None] * (1 - u) + R_[:, None] * u     # ceketteki fazla çizgi
m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rectangle((x0 + 5, y0 + 5, x1 - 5, y1 - 5), fill=255); m = np.asarray(m.filter(ImageFilter.GaussianBlur(2.5)))[y0:y1, x0:x1, None] / 255.; a[y0:y1, x0:x1] = a[y0:y1, x0:x1] * (1 - m) + P * m
im = Image.fromarray(a.clip(0, 255).astype("uint8")).resize((1920, 1080), 3); s = skia.Surface(1920, 1080); c = s.getCanvas(); c.drawImage(skia.Image.fromarray(np.asarray(im.convert("RGBA")).copy(), colorType=skia.kRGBA_8888_ColorType), 0, 0)
def word(t, x, y, sz, col, e):
    f = font(sz); x -= f.measureText(t) / 2; o = pt("#0d1a1f", stroke=e); o.setStrokeJoin(skia.Paint.kRound_Join); c.drawString(t, x + 5, y + 10, f, o); c.drawString(t, x, y, f, o); c.drawString(t, x, y, f, pt(col))
c.translate(950, 0); c.rotate(-3); word("3", -22, 290, 340, "#ffd21f", 38); c.resetMatrix(); c.translate(903, 0); c.rotate(-3); word("HOURS", 0, 412, 104, "#ffffff", 26)
s.makeImageSnapshot().save(sys.argv[2], skia.kJPEG, 93)
