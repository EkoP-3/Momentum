"""Say My Name: duvar yazıları (kubo x ~1000, WALTER). Kullanım: python make_smn_art.py marker.ttf ÇIKTI_KLASÖRÜ"""
import os, random, sys
from PIL import Image, ImageDraw, ImageFont
ttf, out = sys.argv[1:3]
R = random.Random(7)


def paper(w, h, c1, c2, st):
    im = Image.new("RGB", (w, h), c1); d = ImageDraw.Draw(im)
    for x in range(0, w, st):
        d.rectangle((x, 0, x + st // 2, h), fill=c2)
    return im


def word(im, s, x, y, size, ang, col):
    f = ImageFont.truetype(ttf, size); l, t, r, b = f.getbbox(s)
    p = 14; m = Image.new("L", (r - l + 2 * p, b - t + 2 * p), 0); ImageDraw.Draw(m).text((p - l, p - t), s, font=f, fill=235)
    m = m.rotate(ang, expand=True, resample=Image.BICUBIC); im.paste(col, (int(x), int(y)), m)
    return r - l


def scrawl(w, h, name):
    im = paper(w, h, (219, 199, 156), (212, 190, 146), 64); y, n = 14, 0
    while y < h - 40:
        size = R.choice((40, 46, 54, 62, 78)); x = R.randint(6, 40)
        while x < w - size * 2.2:
            s = R.choice(("kubo", "KUBO", "Kubo", "kubo"))
            x += word(im, s, x, y + R.randint(-6, 6), size, R.uniform(-5, 5), R.choice(((38, 36, 52), (30, 44, 92), (52, 34, 34)))) + R.randint(14, 34); n += 1
        y += int(size * 1.02)
    for k in range(5 if w > 1500 else 2):                                      # birkaç kocaman yazı
        word(im, "KUBO", R.randint(60, max(61, w - 700)), R.randint(80, h - 330), R.randint(190, 250), R.uniform(-9, 9), (168, 34, 32)); n += 1
    im.save(os.path.join(out, name), quality=90); print(name, im.size, n)


scrawl(3000, 2100, "smn_wall_a.jpg"); scrawl(1500, 2100, "smn_wall_b.jpg")
im = Image.new("RGB", (900, 520), (251, 246, 232)); d = ImageDraw.Draw(im)
for i, (s, c) in enumerate((("WALTER", (38, 62, 140)),)):
    word(im, s, 60, 120, 190, 3, c)
d.line((70, 400, 820, 380), fill=(200, 50, 46), width=14); im.save(os.path.join(out, "smn_walter.jpg"), quality=92)
