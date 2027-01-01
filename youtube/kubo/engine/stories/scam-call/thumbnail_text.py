"""Hazır görselde yazıyı karakterlerin arkasına koyar: python thumbnail_text.py <görsel> <çıktı.jpg>"""
import sys, cv2, skia
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0] + "/../market-tricks")
from paper import font
W, H = 1920, 1080; a = cv2.imread(sys.argv[1]); h, w = a.shape[:2]
a[536:606, 503:560] = (a[536:606, 497:503].mean(1)[:, None] * .97).astype("uint8")                       # ceketteki fazla çizgi
# karakter maskesi: önce kaba alan, sonra GrabCut
m = np.full((h, w), cv2.GC_PR_BGD, "uint8"); hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV)
grad = cv2.dilate((cv2.Laplacian(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.CV_32F, ksize=3).__abs__() > 14).astype("uint8"), np.ones((9, 9))); fill = cv2.morphologyEx(grad, cv2.MORPH_CLOSE, np.ones((41, 41))); m[fill > 0] = cv2.GC_PR_FGD; m[:66] = cv2.GC_BGD; m[:160, 530:800] = cv2.GC_BGD; m[:90, :] = np.where(m[:90, :] == cv2.GC_PR_FGD, cv2.GC_PR_FGD, cv2.GC_BGD)
for x0, y0, x1, y1 in ((235, 120, 450, 340), (215, 380, 560, 700), (960, 160, 1100, 350), (860, 400, 1180, 640)): m[y0:y1, x0:x1] = cv2.GC_FGD
cv2.grabCut(a, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK); fg = ((m == 1) | (m == 3)).astype("uint8")
n, lb, st, _ = cv2.connectedComponentsWithStats(fg); fg = np.isin(lb, [i for i in range(1, n) if st[i, 4] > 900]).astype("uint8"); cv2.imwrite(sys.argv[2] + ".mask.png", fg * 255)
# tuval: görsel aşağı kayar, üstte yazıya yer açılır
k, dy = W / w, 150; A = np.float32([[k, 0, 0], [0, k, dy]]); im = cv2.warpAffine(a, A, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); fm = cv2.GaussianBlur(cv2.warpAffine(fg * 255, A, (W, H), flags=cv2.INTER_LINEAR), (0, 0), 1.6).astype(float)[..., None] / 255
def layer(draw):
    s = skia.Surface(W, H); c = s.getCanvas(); draw(c); r = s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).astype(float); return r[..., :3], r[..., 3:] / 255
BX, BY = 1000, 120                                                                              # patlamanın merkezi
def text(c):
    """Harflerin içinde beyaz ışık patlaması, uzaklaştıkça laciverte döner."""
    f = font(372); t = "3 HOURS"; x, y = (W - f.measureText(t)) / 2, 318
    def b(s_=0, blur=0, **q):
        p = skia.Paint(AntiAlias=True, **q); blur and p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
        if s_: p.setStyle(skia.Paint.kStrokeAndFill_Style); p.setStrokeWidth(s_); p.setStrokeJoin(skia.Paint.kRound_Join)
        return p
    rg = lambda r, cs, ps: skia.GradientShader.MakeRadial((BX, BY), r, cs, ps)  # noqa: E731
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=rg(900, [skia.Color(190, 220, 255, 200), skia.Color(120, 170, 240, 90), skia.Color(60, 110, 200, 0)], [0, .35, 1])))      # arkadaki ışık
    c.drawString(t, x, y, f, b(18, 26, Shader=rg(980, [skia.Color(255, 255, 255, 255), skia.Color(150, 195, 255, 170), skia.Color(110, 160, 245, 120)], [0, .5, 1])))
    c.drawString(t, x + 5, y + 12, f, b(8, 7, Color=skia.Color(2, 8, 30, 170)))
    c.drawString(t, x, y, f, b(7, Shader=rg(980, [0xFFFFFFFF, 0xFFE4F0FF, 0xFF8FB4F2], [0, .45, 1])))
    c.drawString(t, x, y, f, b(Shader=rg(800, [0xFFFFFFFF, 0xFFFFFFFF, 0xFFA9CBFF, 0xFF2C55B5, 0xFF0F2260, 0xFF0A1744], [0, .20, .34, .52, .74, 1])))
def flare(c):
    """Patlamanın ışınları ve çekirdeği: harflerin üstüne ışık olarak eklenir."""
    import math, random
    R = random.Random(4); c.translate(BX, BY)
    for i in range(30):
        a = i * 12 + R.uniform(-4, 4); L = R.uniform(180, 620); q = R.uniform(3, 10); p = skia.Path(); p.addPoly([(0, -q), (L, 0), (0, q)], True); c.save(); c.rotate(a)
        c.drawPath(p, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, 0), (L, 0)], [skia.Color(255, 255, 255, 120), skia.Color(200, 225, 255, 0)]), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 3))); c.restore()
    c.drawCircle(0, 0, 330, skia.Paint(Shader=skia.GradientShader.MakeRadial((0, 0), 330, [skia.Color(255, 255, 255, 190), skia.Color(210, 230, 255, 60), skia.Color(160, 200, 255, 0)], [0, .4, 1])))
t, al = layer(text); out = im * (1 - al) + t * al; t, al = layer(flare); out = 255 - (255 - out.clip(0, 255)) * (1 - t * al / 255); out = out * (1 - fm) + im * fm
cv2.imwrite(sys.argv[2], out.clip(0, 255).astype("uint8"), [cv2.IMWRITE_JPEG_QUALITY, 94])
