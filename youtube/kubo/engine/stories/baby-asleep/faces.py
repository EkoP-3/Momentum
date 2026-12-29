"""Bebeğin yüzleri: klasik Roblox yüzlerinin parçalarından (joy gözü, neutral ağzı, shock gözü, laugh) birleştirilir -> assets/generated/bf_*.png"""
import os
from PIL import Image, ImageOps, ImageDraw
R = os.path.expanduser("~/town-story-engine/assets/"); F = R + "avatars_classic/kubo_k/faces/"; O = R + "generated/"; os.makedirs(O, exist_ok=True)
L = lambda n: Image.open(F + n + ".png").convert("RGBA")  # noqa: E731
def part(im, y0, y1, x0=0, x1=1024, flip=False): p = im.crop((x0, y0, x1, y1)); return ImageOps.flip(p) if flip else p
joy, cat, sh, la = L("joy"), L("neutral"), L("shock"), L("laugh")
lid = lambda x0=0, x1=1024: part(joy, 300, 425, x0, x1, True)  # noqa: E731
eye = lambda x0=0, x1=1024: part(sh, 380, 585, x0, x1)         # noqa: E731
mouth = part(cat, 560, 760)
def make(n, *ps):
    c = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    for p, x, y in ps: c.alpha_composite(p, (x, y))
    c.save(O + "bf_%s.png" % n)
make("sleep", (lid(), 0, 430), (mouth, 0, 590)); make("peek", (lid(0, 512), 0, 430), (eye(512, 1024), 512, 390), (mouth, 0, 590)); make("awake", (eye(), 0, 390), (mouth, 0, 590)); make("cry", (la, 0, 0))
print("bebek yüzleri hazır")
