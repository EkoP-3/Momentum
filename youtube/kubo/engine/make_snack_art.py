"""3 AM Snack görselleri: cips paketi, koridor resimleri, buzdolabı çizimleri. Kullanım (motor kökünde): python make_snack_art.py"""
import math, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
G = "assets/generated"; F = "assets/fonts/"
f = lambda s, n="Montserrat-900.ttf": ImageFont.truetype(F + n, s)
def grad(w, h, a, b):
    im = Image.new("RGB", (w, h)); d = ImageDraw.Draw(im)
    for y in range(h):
        k = y / h; d.line([(0, y), (w, y)], fill=tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3)))
    return im
def chip(d, x, y, r, rot, c="#f7c247"):
    pts = [(x + r * math.cos(t / 40 * 6.283) * (1 + .06 * math.sin(3 * t)), y + r * .72 * math.sin(t / 40 * 6.283)) for t in range(40)]
    d.polygon(pts, fill=c, outline="#b9761c", width=5)
    for k in (-.4, 0, .4): d.arc((x - r * .7, y + k * r - r * .3, x + r * .7, y + k * r + r * .3), 190, 330, fill="#d9962a", width=5)
# cips paketi
W, H = 720, 1000
im = grad(W, H, (232, 38, 54), (170, 14, 36)); d = ImageDraw.Draw(im)
for k in range(24):
    a = k * math.pi / 12
    if k % 2: d.polygon([(360, 560), (360 + 1200 * math.cos(a), 560 + 1200 * math.sin(a)), (360 + 1200 * math.cos(a + .13), 560 + 1200 * math.sin(a + .13))], fill=(214, 30, 48))
for y in (0, H - 56): d.rectangle((0, y, W, y + 56), fill="#ffd23f")
for x in range(0, W, 16):
    for y in (0, H - 56): d.line((x, y, x, y + 56), fill="#e0ac1f", width=4)
d.ellipse((90, 470, 630, 860), fill="#ffd23f"); d.ellipse((112, 490, 608, 840), fill="#fff3c4")
for x, y, r in ((250, 600, 95), (440, 590, 105), (330, 700, 110), (490, 710, 92), (210, 720, 80)): chip(d, x, y, r, 0)
t = Image.new("RGBA", (W, H), (0, 0, 0, 0)); q = ImageDraw.Draw(t)
q.text((360, 215), "CRONCH", font=f(150), fill="#ffffff", anchor="mm", stroke_width=16, stroke_fill="#7a0a1e")
q.text((360, 345), "EXTRA LOUD", font=f(66), fill="#ffd23f", anchor="mm", stroke_width=8, stroke_fill="#7a0a1e")
t = t.rotate(5, center=(360, 260), resample=Image.BICUBIC); im.paste(t, (0, 0), t)
d.text((360, 900), "POTATO CHIPS", font=f(48), fill="#ffffff", anchor="mm")
im.save(G + "/snack_chips.jpg", quality=93)
# aile resimleri
def head(d, x, y, s, skin, hair=None, hat=None, face="smile", body="#7a2436"):
    d.rounded_rectangle((x - s * .95, y + s * .55, x + s * .95, y + s * 2.4), s * .15, fill=body)
    d.rounded_rectangle((x - s * .6, y - s * .6, x + s * .6, y + s * .6), s * .24, fill=skin)
    if hair: d.pieslice((x - s * .68, y - s * .95, x + s * .68, y + s * .35), 180, 360, fill=hair)
    if hat: d.rounded_rectangle((x - s * .85, y - s * .25, x - s * .6, y + s * .3), 8, fill=hat); d.rounded_rectangle((x + s * .6, y - s * .25, x + s * .85, y + s * .3), 8, fill=hat); d.arc((x - s * .72, y - s * .95, x + s * .72, y + s * .5), 180, 360, fill=hat, width=int(s * .13))
    for q in (-1, 1): d.ellipse((x + q * s * .24 - s * .07, y - s * .12, x + q * s * .24 + s * .07, y + s * .08), fill="#1c1c22")
    if face == "smile": d.arc((x - s * .25, y, x + s * .25, y + s * .36), 20, 160, fill="#1c1c22", width=max(4, int(s * .06)))
    else: d.line((x - s * .2, y + s * .28, x + s * .2, y + s * .28), fill="#1c1c22", width=max(4, int(s * .06)))
a = grad(700, 560, (150, 190, 214), (222, 232, 226)); d = ImageDraw.Draw(a)
head(d, 190, 230, 120, "#e8b98f", "#4a2c1a", body="#34568b"); d.rounded_rectangle((125, 262, 255, 296), 14, fill="#4a2c1a"); head(d, 510, 240, 116, "#efc6a2", "#8a4a2a", body="#c65b7c"); head(d, 350, 360, 88, "#edbf99", hat="#ece4d4"); a.save(G + "/snack_pic0.jpg", quality=92)
a = grad(520, 680, (240, 206, 150), (232, 170, 120)); d = ImageDraw.Draw(a); head(d, 260, 330, 170, "#edbf99", hat="#ece4d4"); a.save(G + "/snack_pic1.jpg", quality=92)
a = grad(700, 500, (250, 190, 130), (120, 150, 200)); d = ImageDraw.Draw(a); d.ellipse((430, 90, 560, 220), fill="#fff2c8")
for k, c in enumerate(("#6b7fa8", "#4c6a70", "#2f5148")): d.polygon([(0, 500)] + [(x, 300 + k * 60 + 50 * math.sin(x / 90 + k * 2)) for x in range(0, 720, 20)] + [(720, 500)], fill=c)
a.save(G + "/snack_pic2.jpg", quality=92)
a = grad(520, 520, (120, 170, 150), (90, 140, 128)); d = ImageDraw.Draw(a)                                      # kedi
d.ellipse((130, 170, 390, 420), fill="#e8954a"); d.polygon([(140, 250), (150, 110), (240, 185)], fill="#e8954a"); d.polygon([(380, 250), (370, 110), (280, 185)], fill="#e8954a")
for x in (205, 315): d.ellipse((x - 26, 260, x + 26, 312), fill="#f6f0c8"); d.ellipse((x - 9, 264, x + 9, 308), fill="#1c1c22")
d.polygon([(245, 325), (275, 325), (260, 343)], fill="#c65b5b"); d.line((225, 366, 295, 366), fill="#1c1c22", width=6)
for s in (-1, 1):
    for k in (-1, 0, 1): d.line((260 + s * 60, 340 + k * 10, 260 + s * 170, 335 + k * 26), fill="#fff", width=4)
a.save(G + "/snack_pic3.jpg", quality=92)
# çocuk çizimleri (buzdolabı)
rng = random.Random(4)
for i in range(3):
    a = Image.new("RGB", (420, 520), ("#fffdf4", "#f4fbff", "#fff6f8")[i]); d = ImageDraw.Draw(a)
    if i == 0:
        d.ellipse((290, 20, 390, 120), fill="#ffd23f"); d.rectangle((90, 250, 300, 440), outline="#c8322f", width=12); d.polygon([(70, 250), (195, 130), (320, 250)], outline="#3c7bd0", width=12); d.line((0, 450, 420, 450), fill="#4aa04e", width=16)
    if i == 1:
        d.ellipse((140, 60, 280, 200), outline="#1c1c22", width=10); d.line((210, 200, 210, 380), fill="#1c1c22", width=10); d.line((120, 260, 300, 260), fill="#1c1c22", width=10); d.line((210, 380, 140, 480), fill="#1c1c22", width=10); d.line((210, 380, 280, 480), fill="#1c1c22", width=10); d.arc((170, 100, 250, 175), 20, 160, fill="#c8322f", width=8)
    if i == 2:
        d.text((210, 150), "NO", font=f(130), fill="#c8322f", anchor="mm"); d.text((210, 270), "SNACKS", font=f(84), fill="#c8322f", anchor="mm"); d.text((210, 365), "after 10 PM", font=f(52), fill="#2b2e38", anchor="mm"); d.text((210, 450), "- MOM", font=f(56), fill="#c65b7c", anchor="mm")
    a.save(G + "/snack_draw%d.jpg" % i, quality=92)
print("snack art hazır")

# ---------------------------------------------------------------- abartılı yüzler (assets/generated/faces/snk_*.png, saydam 1024)
K, WH, BL = (14, 14, 18, 255), (255, 255, 255, 255), (92, 176, 240, 255)
def face(name, fn):
    im = Image.new("RGBA", (2048, 2048), (0, 0, 0, 0)); d = ImageDraw.Draw(im); fn(d); im = im.transform((2048, 2048), Image.AFFINE, (1 / 1.24, 0, 1024 - 1024 / 1.24, 0, 1 / 1.24, 1080 - 1080 / 1.24), Image.BICUBIC); im.resize((1024, 1024), Image.LANCZOS).save(G + "/faces/snk_%s.png" % name)
def eye(d, x, y, rx, ry, px=0, py=0, p=50, lid=0.0, w=26):
    d.ellipse((x - rx, y - ry, x + rx, y + ry), fill=WH, outline=K, width=w)
    X, Y = x + px * (rx - p - w), y + py * (ry - p - w); d.ellipse((X - p, Y - p, X + p, Y + p), fill=K)
    if p > 34: d.ellipse((X - p * .55, Y - p * .6, X - p * .05, Y - p * .1), fill=WH)
    if lid:                                                                    # düz göz kapağı: üst kısım silinir
        cut = y - ry + 2 * ry * lid; d.rectangle((x - rx - w, y - ry - w, x + rx + w, cut), fill=(0, 0, 0, 0)); d.line((x - rx * 1.05, cut, x + rx * 1.05, cut), fill=K, width=w + 6)
def brow(d, x, y, l, a, w=34):
    dx, dy = l * math.cos(math.radians(a)), l * math.sin(math.radians(a)); d.line((x - dx, y - dy, x + dx, y + dy), fill=K, width=w)
    for s in (-1, 1): d.ellipse((x + s * dx - w / 2, y + s * dy - w / 2, x + s * dx + w / 2, y + s * dy + w / 2), fill=K)
def curve(d, pts, w=30):
    P = []
    for i in range(41):
        t = i / 40; n = len(pts) - 1; P.append(tuple(sum(math.comb(n, k) * (1 - t) ** (n - k) * t ** k * pts[k][j] for k in range(n + 1)) for j in (0, 1)))
    d.line(P, fill=K, width=w, joint="curve")
    for q in (P[0], P[-1]): d.ellipse((q[0] - w / 2, q[1] - w / 2, q[0] + w / 2, q[1] + w / 2), fill=K)
def drop(d, x, y, s):
    d.polygon([(x, y - s * 1.5), (x - s * .72, y), (x + s * .72, y)], fill=BL); d.ellipse((x - s * .8, y - s * .5, x + s * .8, y + s), fill=BL); d.ellipse((x - s * .45, y, x - s * .1, y + s * .5), fill=WH)
def teeth(d, x0, y0, x1, y1, n=7):
    d.rounded_rectangle((x0, y0, x1, y1), 60, fill=WH, outline=K, width=26); d.line((x0, (y0 + y1) / 2, x1, (y0 + y1) / 2), fill=K, width=14)
    for i in range(1, n): X = x0 + (x1 - x0) * i / n; d.line((X, y0, X, y1), fill=K, width=14)
E1, E2, EY = 720, 1328, 880
def two(d, **k): eye(d, E1, EY, k.pop("rx", 175), k.pop("ry", 205), **k) if False else None
def eyes(d, rx=175, ry=205, y=EY, **k):
    for x in (E1, E2): eye(d, x, y, rx, ry, **k)
def panic(d, px=0, py=0):
    eyes(d, 205, 245, px=px, py=py, p=34); brow(d, E1, 540, 130, -20); brow(d, E2, 540, 130, 20); teeth(d, 690, 1250, 1358, 1460); drop(d, 1690, 760, 80)
face("panic", panic); face("panic_l", lambda d: panic(d, -.95)); face("panic_r", lambda d: panic(d, .95)); face("panic_d", lambda d: panic(d, 0, .9))
def ouch(d):
    for s, x in ((1, E1), (-1, E2)): d.line([(x - s * 150, EY - 130), (x + s * 130, EY), (x - s * 150, EY + 130)], fill=K, width=46, joint="curve")
    brow(d, E1, 640, 130, 24); brow(d, E2, 640, 130, -24); d.ellipse((690, 1120, 1358, 1760), fill=(120, 16, 44, 255), outline=K, width=30); d.chord((770, 1430, 1278, 1900), 180, 360, fill=(244, 120, 150, 255)); d.rounded_rectangle((820, 1150, 1228, 1240), 30, fill=WH)
    for x, y in ((420, 1010), (1628, 1010)): drop(d, x, y, 74)
face("ouch", ouch)
def hold(d):                                                                   # çığlığı yutuyor: yanaklar şiş, göz sulu
    eyes(d, 200, 235, p=40); brow(d, E1, 560, 130, -24); brow(d, E2, 560, 130, 24)
    for x in (560, 1488): d.ellipse((x - 190, 1200, x + 190, 1540), fill=(240, 96, 84, 120))
    curve(d, [(880, 1400), (960, 1330), (1024, 1470), (1090, 1330), (1168, 1400)], 34); d.ellipse((600, 1040, 700, 1130), fill=BL); d.ellipse((1348, 1040, 1448, 1130), fill=BL)
face("hold", hold)
def full(d, px=0, py=0, lid=0):                                                # ağzı dolu, yakalanmış
    eyes(d, 180, 212, px=px, py=py, p=46, lid=lid)
    for x in (600, 1448): d.ellipse((x - 215, 1170, x + 215, 1560), fill=(255, 214, 180, 90), outline=K, width=24)
    curve(d, [(905, 1370), (1024, 1300), (1143, 1370)], 34)
    for x, y in ((860, 1470), (1010, 1500), (1180, 1460), (1100, 1550)): d.polygon([(x - 26, y), (x, y - 24), (x + 28, y + 6), (x + 4, y + 26)], fill=(242, 185, 59, 255), outline=K)
face("full", full); face("full_r", lambda d: full(d, .95)); face("full_l", lambda d: full(d, -.95)); face("full_lid", lambda d: full(d, 0, .2, .42))
def cool(d, px=0, lid=.40):
    eyes(d, 165, 185, px=px, py=.25, p=66, lid=lid); brow(d, E1, 700, 150, 8, 44); brow(d, E2, 640, 150, -14, 44); curve(d, [(860, 1390), (1060, 1480), (1290, 1270)], 36); curve(d, [(1270, 1220), (1330, 1260), (1320, 1330)], 24)
face("cool", cool); face("cool_l", lambda d: cool(d, -.95)); face("cool_r", lambda d: cool(d, .95))
def wink(d):
    eye(d, E1, EY, 165, 185, 0, .2, 66, .34); curve(d, [(E2 - 170, EY + 10), (E2, EY + 130), (E2 + 170, EY - 10)], 40); brow(d, E1, 660, 150, -10, 44); brow(d, E2, 700, 150, -14, 44); curve(d, [(850, 1370), (1080, 1540), (1300, 1260)], 40)
face("wink", wink)
def awake(d, px=0):
    eyes(d, 185, 215, px=px, p=62); brow(d, E1, 580, 120, -8); brow(d, E2, 580, 120, 8); curve(d, [(930, 1380), (1024, 1350), (1118, 1380)], 34)
face("awake", awake); face("awake_l", lambda d: awake(d, -.95)); face("awake_r", lambda d: awake(d, .95))
def closed(d):
    for x in (E1, E2): curve(d, [(x - 165, EY), (x, EY + 150), (x + 165, EY)], 38)
    curve(d, [(930, 1370), (1024, 1420), (1118, 1370)], 34)
face("closed", closed)
def relief(d):
    for x in (E1, E2): curve(d, [(x - 165, EY + 60), (x, EY - 130), (x + 165, EY + 60)], 40)
    d.ellipse((930, 1290, 1118, 1460), fill=(120, 16, 44, 255), outline=K, width=26); drop(d, 1640, 720, 74)
face("relief", relief)
def crunch(d):                                                                 # koca ısırık, göz kenara
    eyes(d, 190, 222, px=.95, p=40); brow(d, E1, 580, 130, -16); brow(d, E2, 580, 130, 16); teeth(d, 780, 1260, 1268, 1480, 5)
face("crunch", crunch)
def dead(d):                                                                   # boş bakış
    eyes(d, 170, 200, p=28); d.line((900, 1390, 1148, 1390), fill=K, width=36)
face("dead", dead); face("dead_l", lambda d: (eyes(d, 170, 200, px=-.95, p=28), d.line((900, 1390, 1148, 1390), fill=K, width=36)))
print("yüzler hazır")
