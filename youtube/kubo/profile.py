"""Kanal profil resmi: profile.py <kare klasörü> <çıktı klasörü>. Kareler: SHOT=pp_kubo, market-tricks/story.py, 1200x1200."""
import sys, numpy as np
from PIL import Image, ImageChops, ImageFilter, ImageEnhance
src, out = sys.argv[1:3]; N = 1600
y, x = np.mgrid[0:N, 0:N] / N; r = np.clip(np.hypot(x - .5, y - .42) / .66, 0, 1); C = np.array([[120, 214, 255], [38, 128, 235], [18, 44, 130]])
bg = np.stack([np.interp(r, [0, .5, 1], C[:, i]) for i in range(3)], -1) + np.random.default_rng(1).normal(0, 1.2, (N, N, 1))      # hafif gren: geçişte bant olmasın
B = Image.fromarray(np.clip(bg, 0, 255).astype("uint8")).convert("RGBA")
for i, n in enumerate(("epic", "grin")):
    k = Image.open("%s/%04d.png" % (src, i + 1)).convert("RGBA").resize((N, N), Image.LANCZOS); al = k.getchannel("A"); c = B.copy()
    d = Image.new("RGBA", (N, N), (6, 16, 60, 0)); d.putalpha(al.filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * .45))); c.alpha_composite(d, (0, 16))
    rgb = ImageEnhance.Contrast(ImageEnhance.Color(ImageEnhance.Brightness(k.convert("RGB")).enhance(1.12)).enhance(1.14)).enhance(1.06)
    rim = ImageChops.multiply(al, ImageChops.invert(ImageChops.offset(al, 0, 14).filter(ImageFilter.GaussianBlur(9)))).point(lambda v: int(v * .75)); rgb.paste((205, 238, 255), (0, 0), rim); rgb.putalpha(al); c.alpha_composite(rgb)   # üst kenarda ışık
    c.convert("RGB").resize((800, 800), Image.LANCZOS).save("%s/profil_%s.png" % (out, n))
