"""Kanal profil resmi: profile.py <kare klasörü> <çıktı klasörü>. Kareler: SHOT=pp_kubo, market-tricks/story.py, 1600x1600."""
import sys, numpy as np
from PIL import Image, ImageFilter, ImageEnhance
src, out = sys.argv[1:3]; N = 1600
y, x = np.mgrid[0:N, 0:N] / N; r = np.hypot(x - .5, y - .45) / .72; a = np.arctan2(y - .47, x - .5); ray = ((a * 14 / (2 * np.pi)) % 1 < .5) * np.clip(r * 1.6, 0, 1) * .10
u = np.clip(r, 0, 1)[..., None]; bg = (1 - u) * np.array([92, 232, 224]) + u * np.array([8, 128, 168]); bg = np.clip(bg + 255 * ray[..., None], 0, 255)
for i, n in enumerate(("epic", "grin")):
    k = Image.open("%s/%04d.png" % (src, i + 1)).convert("RGBA").resize((N, N), Image.LANCZOS); al = k.getchannel("A"); c = Image.fromarray(bg.astype("uint8")).convert("RGBA")
    sh = al.filter(ImageFilter.GaussianBlur(34)).point(lambda v: int(v * .42)); d = Image.new("RGBA", (N, N), (0, 30, 60, 0)); d.putalpha(sh); c.alpha_composite(d, (0, 18))
    s = al.resize((400, 400)).filter(ImageFilter.MaxFilter(5)).resize((N, N), Image.BICUBIC).filter(ImageFilter.GaussianBlur(3)).point(lambda v: max(0, min(255, (v - 100) * 5))); w = Image.new("RGBA", (N, N), (255, 255, 255, 0)); w.putalpha(s); c.alpha_composite(w)
    rgb = ImageEnhance.Contrast(ImageEnhance.Color(ImageEnhance.Brightness(k.convert("RGB")).enhance(1.10)).enhance(1.14)).enhance(1.06); rgb.putalpha(al); c.alpha_composite(rgb)
    c.convert("RGB").resize((800, 800), Image.LANCZOS).save("%s/profil_%s.png" % (out, n))
