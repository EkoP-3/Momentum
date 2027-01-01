"""Çizilen sokak karelerinden altı saatlik pencere levhaları: python view_post.py <v_ klasörü>  (sakin: hafif puslu, az doygun, yumuşak)"""
import os, sys
import numpy as np
from PIL import Image, ImageFilter
OUT = os.path.expanduser("~/town-story-engine/assets/generated/"); D = sys.argv[1]
def rd(n): return np.asarray(Image.open("%s/%s_0001.png" % (D, n)).convert("RGB").filter(ImageFilter.GaussianBlur(1.6))).astype(float) / 255
def calm(a, sat, haze, k): g = a.mean(2, keepdims=True); a = g + (a - g) * sat; return a * (1 - k) + np.array(haze) * k
def sv(a, n): Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype("uint8")).save(OUT + n)
for side in ("home", "office"):
    d, s, n = calm(rd("v_%s_day" % side), .80, (.86, .92, .96), .14), calm(rd("v_%s_sunset" % side), .85, (.93, .70, .56), .12), calm(rd("v_%s_night" % side), .85, (.10, .12, .24), .16)
    for k, a in dict(day=d, gold=(d * .55 + s * .45) * np.array((1.03, .99, .92)), sunset=s, eve=s * .30 + n * .74, night=n, morning=calm(d, .92, (.97, .95, .88), .10)).items(): sv(a, "sc_view_%s_%s.png" % (side, k))
    for i in range(24): u = i / 23; sv(d * max(0, 1 - 2 * u) + s * (1 - abs(2 * u - 1)) + n * 0 if u < .5 else s * (1 - (2 * u - 1) * .25) + n * (2 * u - 1) * .25, "sc_lapse_%s_%02d.png" % (side, i)) if side == "home" else None
from PIL import Image as I_
def small(n, src): I_.open(OUT + src).resize((1400, 700), 3).save(OUT + n)
for i in range(24): q = "sc_lapse_home_%02d.png" % i; I_.open(OUT + q).resize((1024, 512), 3).save(OUT + q)
if os.path.exists(D + "/hi/v_home_night_0001.png"): a = np.asarray(I_.open(D + "/hi/v_home_night_0001.png").convert("RGB").filter(ImageFilter.GaussianBlur(0.9))).astype(float) / 255; sv(calm(a, .9, (.10, .12, .24), .08), "sc_view_home_night_hi.png")
n = np.asarray(I_.open(OUT + "sc_view_home_night.png").resize((1400, 700), 3)).astype(float) / 255; yy, xx = np.mgrid[0:700, 0:1400] / 700.0; g = np.exp(-(((xx - 1.0) / .34) ** 2 + ((yy - .76) / .30) ** 2))[..., None]
for i in range(8): u = .5 + .5 * np.cos(2 * np.pi * i / 8); sv(n + g * (n * 1.5 + .10) * (u * np.array((.25, .45, 1.25)) + (1 - u) * np.array((1.25, .28, .25))), "sc_police_%d.png" % i)
print("levhalar hazır")
