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
print("levhalar hazır")
