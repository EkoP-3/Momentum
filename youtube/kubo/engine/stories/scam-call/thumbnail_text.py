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
def text(c):
    f = font(372); t = "3 HOURS"; x, y = (W - f.measureText(t)) / 2, 318; b = lambda s_, blur=0, **q: (lambda p: (blur and p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur)), s_ and (p.setStyle(skia.Paint.kStrokeAndFill_Style), p.setStrokeWidth(s_), p.setStrokeJoin(skia.Paint.kRound_Join)), p)[-1])(skia.Paint(AntiAlias=True, **q))  # noqa: E731
    g = lambda cs: skia.GradientShader.MakeLinear([(0, 40), (0, 325)], cs)  # noqa: E731
    c.drawString(t, x, y, f, b(30, 46, Color=skia.Color(255, 222, 150, 150))); c.drawString(t, x + 6, y + 14, f, b(20, 8, Color=skia.Color(0, 0, 0, 150)))
    c.drawString(t, x, y, f, b(20, Shader=g([0xFFFFF1C4, 0xFFE2B04A, 0xFFFFE9AE]))); c.drawString(t, x, y, f, b(0, Shader=g([0xFF2A4C9C, 0xFF13275F, 0xFF0A1638])))
t, al = layer(text); out = im * (1 - al) + t * al; out = out * (1 - fm) + im * fm
cv2.imwrite(sys.argv[2], out.clip(0, 255).astype("uint8"), [cv2.IMWRITE_JPEG_QUALITY, 94])
