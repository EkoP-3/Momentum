"""Forever Ticket karakterleri: güneş gözlüklü ajan ve şapkalı pilot (principal gövdesinden türetilir).
Kullanım (motor kökünde): python make_avatars.py"""
import json
import os
import shutil

import numpy as np
from PIL import Image

A = os.path.join("assets", "avatars_classic")
PAL = ["#0b0f17", "#f5b921", "#16264f", "#ffffff", "#d1d5db"]


def boxes(items):
    """[(center, size, palet no)] -> aksesuar mesh'i (baş merkezine göre; y yukarı)."""
    V, N, U, F = [], [], [], []
    for (cx, cy, cz), (sx, sy, sz), c in items:
        for ax in range(3):
            for s in (-1, 1):
                o = len(V)
                n = [0, 0, 0]; n[ax] = s
                b, d = (ax + 1) % 3, (ax + 2) % 3
                for u, w in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                    p = [0, 0, 0]; p[ax] = s; p[b] = u * s; p[d] = w
                    V.append([cx + p[0] * sx / 2, cy + p[1] * sy / 2, cz + p[2] * sz / 2]); N.append(n)
                    U.append([(c + 0.5) / len(PAL), 0.5])
                F += [[o, o + 1, o + 2], [o, o + 2, o + 3]]
    return dict(verts=V, normals=N, uvs=U, faces=F)


def front():
    """Başın ön yönü (+1/-1, z ekseni): principal'ın bıyığından okunur."""
    d = json.load(open(os.path.join(A, "principal", "avatar.json")))
    zs = [np.mean([v[2] for v in a["verts"]]) for a in d["accessories"]]
    return 1 if max(zs, key=abs) > 0 else -1


def make(name, acc_name, items, recolor=None):
    dst = os.path.join(A, name)
    if os.path.isdir(dst):
        shutil.rmtree(dst)
    shutil.copytree(os.path.join(A, "principal"), dst)
    d = json.load(open(os.path.join(dst, "avatar.json")))
    d["name"] = name
    img = Image.new("RGB", (len(PAL) * 16, 16))
    for i, c in enumerate(PAL):
        img.paste(c, (i * 16, 0, i * 16 + 16, 16))
    img.save(os.path.join(dst, "acc_%s.png" % name))
    d["accessories"] = [dict(id=900100 + len(name), name=acc_name, part="Head", texture="acc_%s.png" % name, tint=[1.0, 1.0, 1.0], **boxes(items))]
    json.dump(d, open(os.path.join(dst, "avatar.json"), "w"))
    p = os.path.join(dst, "body.png")
    im = Image.open(p)
    a = np.asarray(im.convert("RGBA")).astype(float)
    rgb = a[..., :3]
    skin = (rgb[..., 0] - rgb[..., 2]) > 40
    if recolor:
        dark = ~skin & (rgb.max(2) < 90)
        k = np.clip(0.75 + rgb.max(2) / 60.0, 0, 1.5)[..., None]
        rgb[dark] = np.clip(np.array(recolor) * k, 0, 255)[dark]
    Image.fromarray(a.astype("uint8"), "RGBA").save(p)


z = front()
make("agent", "Agent Shades", [((-0.27, 0.12, z * 0.62), (0.46, 0.26, 0.1), 0), ((0.27, 0.12, z * 0.62), (0.46, 0.26, 0.1), 0),
                               ((0, 0.18, z * 0.62), (0.2, 0.08, 0.08), 0), ((-0.6, 0.18, z * 0.25), (0.08, 0.08, 0.76), 0),
                               ((0.6, 0.18, z * 0.25), (0.08, 0.08, 0.76), 0), ((0.64, -0.05, 0), (0.1, 0.2, 0.2), 3)])
make("pilot", "Pilot Cap", [((0, 0.62, 0), (1.3, 0.34, 1.3), 2), ((0, 0.86, 0), (1.52, 0.22, 1.5), 3), ((0, 0.5, 0), (1.34, 0.12, 1.34), 1),
                            ((0, 0.47, z * 0.82), (1.1, 0.08, 0.5), 0), ((0, 0.68, z * 0.68), (0.36, 0.26, 0.08), 1)], recolor=(34, 58, 120))
print("agent, pilot hazır; ön yön z =", z)
