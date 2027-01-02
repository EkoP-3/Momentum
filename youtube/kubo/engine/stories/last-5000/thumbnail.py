"""Kapak: python thumbnail.py <katman klasörü> <çıktı.jpg> [yazı]. Katmanları thumbnail.sh çizer: kubo, maske, eşya, eşya maskesi.
Yazı karakterin arkasında; harflerin içinde beyaz patlama, uzaklaştıkça lacivert."""
import math, random, sys
import cv2, skia
import numpy as np
D, OUT = sys.argv[1], sys.argv[2]; TXT = sys.argv[3] if len(sys.argv) > 3 else "LAST $5,000"; W, H = 1920, 1080; HERE = __file__.rsplit("/", 1)[0] if "/" in __file__ else "."
F = skia.Typeface.MakeFromFile(HERE + "/fonts/Poppins-ExtraBold.ttf")
rd = lambda n: cv2.resize(cv2.imread("%s/%s.png" % (D, n)), (W, H), interpolation=cv2.INTER_AREA).astype(float)  # noqa: E731
im, fm = rd("kubo"), cv2.GaussianBlur(rd("kubo_m"), (0, 0), 1.0)[..., :1] / 255
yy, xx = np.mgrid[0:H, 0:W]; BX, BY = 1010, 190


def layer(draw):
    s = skia.Surface(W, H); c = s.getCanvas(); draw(c); r = s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).astype(float); return r[..., :3], r[..., 3:] / 255


def text(c):
    f = skia.Font(F, 300); f.setSubpixel(True); z = 300 * 1800 / f.measureText(TXT); z = min(z, 430); f.setSize(z); x, y = (W - f.measureText(TXT)) / 2, 64 + z * .72
    def b(s_=0, blur=0, **q):
        p = skia.Paint(AntiAlias=True, **q); blur and p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
        if s_: p.setStyle(skia.Paint.kStrokeAndFill_Style); p.setStrokeWidth(s_); p.setStrokeJoin(skia.Paint.kRound_Join)
        return p
    rg = lambda r, cs, ps: skia.GradientShader.MakeRadial((BX, BY), r, cs, ps)  # noqa: E731
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=rg(1000, [skia.Color(200, 226, 255, 210), skia.Color(120, 170, 240, 95), skia.Color(60, 110, 200, 0)], [0, .33, 1])))
    c.drawString(TXT, x, y, f, b(20, 24, Shader=rg(1050, [0xFFFFFFFF, 0xC896C3FF, 0xA06EA0F5], [0, .5, 1]))); c.drawString(TXT, x + 5, y + 13, f, b(8, 7, Color=skia.Color(2, 8, 30, 180)))
    c.drawString(TXT, x, y, f, b(13, Shader=rg(1050, [0xFFFFFFFF, 0xFFF2F7FF, 0xFFD5E4FF], [0, .45, 1])))
    c.drawString(TXT, x, y, f, b(Shader=rg(900, [0xFFFFFFFF, 0xFFFFFFFF, 0xFFA9CBFF, 0xFF2C55B5, 0xFF0F2260, 0xFF0A1744], [0, .13, .25, .42, .62, 1])))


def flare(c):
    R = random.Random(4); c.translate(BX, BY)
    for i in range(30):
        a = i * 12 + R.uniform(-4, 4); L = R.uniform(180, 640); q = R.uniform(3, 10); p = skia.Path(); p.addPoly([(0, -q), (L, 0), (0, q)], True); c.save(); c.rotate(a); c.drawPath(p, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, 0), (L, 0)], [skia.Color(255, 255, 255, 130), skia.Color(200, 225, 255, 0)]), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 3))); c.restore()
    c.drawCircle(0, 0, 300, skia.Paint(Shader=skia.GradientShader.MakeRadial((0, 0), 300, [skia.Color(255, 255, 255, 170), skia.Color(210, 230, 255, 55), skia.Color(160, 200, 255, 0)], [0, .4, 1])))


bg = cv2.GaussianBlur(im, (0, 0), 5) * .9; v = np.clip(1 - .42 * (np.hypot((xx - W / 2) / W, (yy - H * .55) / H) / .6) ** 2, .4, 1)[..., None]; out = bg * v
t, al = layer(text); out = out * (1 - al) + t * al; t, al = layer(flare); out = 255 - (255 - out.clip(0, 255)) * (1 - t * al / 255)
fg = (im * 1.08 + 4).clip(0, 255); rim = (cv2.GaussianBlur(fm, (0, 0), 9)[..., None] if fm.ndim == 2 else cv2.GaussianBlur(fm[..., 0], (0, 0), 9)[..., None]); edge = fm * (1 - rim) * np.clip(1 - yy / 900, 0, 1)[..., None]; fg = 255 - (255 - fg) * (1 - .75 * edge)   # patlamanın omuzlara vuran ışığı
out = out * (1 - fm) + fg * fm


def put(name, box, x, y, k, rot=0, ex=1.06):
    """Ayrı çizilen eşyayı (uçak, para) gölgesiyle öne koyar; box = kaynaktaki alan, x,y = hedef merkez."""
    global out
    a, m = rd(name), rd(name + "_m")[..., 0]; x0, y0, x1, y1 = box; M = cv2.getRotationMatrix2D(((x0 + x1) / 2, (y0 + y1) / 2), rot, k); M[:, 2] += (x - (x0 + x1) / 2, y - (y0 + y1) / 2)
    z = np.zeros((H, W)); z[y0:y1, x0:x1] = m[y0:y1, x0:x1]; A = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_CUBIC); q = cv2.GaussianBlur(cv2.warpAffine(z, M, (W, H)), (0, 0), .9)[..., None] / 255
    s = np.roll(cv2.GaussianBlur(q[..., 0], (0, 0), 20), 22, 0)[..., None]; out = out * (1 - .55 * s); out = out * (1 - q) + (A * ex + 3).clip(0, 255) * q


put("jet", (0, 0, W, H), 1590, 700, .53, 12); put("cash", (0, 0, W, H), 290, 900, .52, 6, .86)
cv2.imwrite(OUT, out.clip(0, 255).astype("uint8"), [cv2.IMWRITE_JPEG_QUALITY, 94])
