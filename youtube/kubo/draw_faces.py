"""Draw extra expressions (shock, worried) in a clean Roblox-decal style, on white."""
import sys, os
from PIL import Image, ImageDraw

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
SS = 4
W = 1024 * SS
K = (0, 0, 0)


def canvas():
    im = Image.new("RGB", (W, W), (255, 255, 255))
    return im, ImageDraw.Draw(im)


def s(v):
    return int(v * SS)


def arc(d, box, a0, a1, w):
    d.arc([s(v) for v in box], a0, a1, fill=K, width=s(w))


def done(im, name):
    im.resize((1024, 1024), Image.LANCZOS).save(os.path.join(out, name))


# --- shock: raised brows, big oval eyes with highlight, open O mouth ---
im, d = canvas()
arc(d, (250, 200, 450, 330), 200, 330, 26)
arc(d, (574, 200, 774, 330), 210, 340, 26)
for cx in (350, 674):
    d.ellipse([s(cx - 62), s(330), s(cx + 62), s(500)], fill=K)
    d.ellipse([s(cx - 30), s(350), s(cx + 2), s(390)], fill=(255, 255, 255))
d.ellipse([s(432), s(600), s(592), s(800)], fill=K)
d.ellipse([s(462), s(700), s(562), s(790)], fill=(240, 110, 130))
done(im, "shock.png")

# --- worried: slanted brows, eyes looking aside, wavy mouth, sweat drop ---
im, d = canvas()
d.line([s(250), s(300), s(430), s(250)], fill=K, width=s(26))
d.line([s(594), s(250), s(774), s(300)], fill=K, width=s(26))
for cx in (350, 674):
    d.ellipse([s(cx - 50), s(340), s(cx + 50), s(470)], fill=K)
    d.ellipse([s(cx - 2), s(360), s(cx + 26), s(395)], fill=(255, 255, 255))
pts = []
import math
for i in range(41):
    x = 400 + i * 6
    y = 680 + 22 * math.sin(i / 40 * 3 * math.pi)
    pts.append((s(x), s(y)))
d.line(pts, fill=K, width=s(22), joint="curve")
# sweat drop
drop = [(s(840), s(180)), (s(800), s(290)), (s(880), s(290))]
d.polygon(drop, fill=(90, 170, 255))
d.ellipse([s(797), s(250), s(883), s(336)], fill=(90, 170, 255))
d.ellipse([s(815), s(275), s(835), s(300)], fill=(220, 240, 255))
done(im, "worried.png")
print("ok")
