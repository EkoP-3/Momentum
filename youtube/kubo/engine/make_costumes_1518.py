"""1518 Strazburg kostümleri (Dance Plague bölümü). Kullanım (motor kökünde): python make_costumes_1518.py
make_costumes.py'deki boyama ve şapka araçlarını kullanır."""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "make_costumes.py")).read()
exec(src[:src.index('\nK = "#EDBF99"')])                                   # araçlar (çizim yapan son bölüm hariç)
import numpy as np  # noqa: E402

PAL = ["#14161d", "#f5b921", "#1b2f66", "#ffffff", "#c22b2b", "#5a3a22", "#d9b87a", "#8d8f96", "#e9e4d6", "#3a2517", "#7a4a86", "#3f7a55"]
BLACK, GOLD, NAVY, WHITE, RED, BROWN, STRAW, GREY, CREAM, DKBR, PURP, GREEN = range(12)
KEEP = lambda n: tuple(a["name"] for a in json.load(open(os.path.join(A, n, "avatar.json")))["accessories"])  # noqa: E731


def skin_of(name):
    """El rengi: orijinal dokuda kolun alt ucu (parmak yüzü)."""
    d = json.load(open(os.path.join(A, name, "avatar.json")))
    v = d["parts"]["Right Arm"]
    im = np.asarray(Image.open(os.path.join(A, name, v["texture"])).convert("RGB")).astype(int)
    H, W = im.shape[:2]
    V, U, N, out = np.array(v["verts"]), np.array(v["uvs"]), np.array(v["normals"]), []
    for f in v["faces"]:
        if N[f].mean(0)[1] < -0.8 and V[f][:, 1].mean() < V[:, 1].mean():
            c = U[f].mean(0) * [W, H]
            out.append(im[int(np.clip(c[1], 0, H - 1)), int(np.clip(c[0], 0, W - 1))])
    return "#%02x%02x%02x" % tuple(np.median(out, 0).astype(int)) if out else "#e8b98f"


def tunic(main, hose, skin, trim="#f0c24a", belt="#5a3a22", boot="#4a2f1c", lace=True, patch=None, sleeve=None, hood=False):
    """Kemerli tünik: etek bacakların üst üçte birine iner."""
    def fn(part, x, y, z, n):
        front = n[2] < -0.5
        if part == "Torso":
            c = cloth(main, x, y, z)
            put(c, np.abs(y + 0.55) < 0.11, belt)
            if front:
                put(c, (np.abs(x + 0.05) < 0.17) & (np.abs(y + 0.55) < 0.15), "#e0b040"); put(c, (np.abs(x + 0.05) < 0.09) & (np.abs(y + 0.55) < 0.07), belt)
                v = np.abs(x) < 0.26 * np.clip((y - 0.25) / 0.75, 0, 1)
                put(c, np.abs(x) < 0.26 * np.clip((y - 0.18) / 0.75, 0, 1) + 0.06 * (y > 0.2), trim); put(c, v, "#f2ead6")
                if lace:
                    for k in range(4):
                        put(c, (np.abs(np.abs(x) - 0.0) < 0.2) & (np.abs(y - 0.42 - 0.15 * k - 0.25 * x) < 0.022), "#6b4526")
                if hood:
                    put(c, (y > 0.80) & (np.abs(x) > 0.3) & (np.abs(x) < 0.85), hex_mul(main, 0.8))
                if patch:
                    put(c, (np.abs(x - 0.55) < 0.2) & (np.abs(y + 0.05) < 0.18), patch)
                    put(c, (np.abs(np.abs(x - 0.55) - 0.2) < 0.02) & (np.abs(y + 0.05) < 0.18), "#33241a")
            return c
        if "Arm" in part:
            c = cloth(sleeve or main, x, y, z)
            put(c, np.abs(y + 0.50) < 0.06, trim); put(c, y < -0.56, skin)
            return c
        c = cloth(hose, x, y, z)
        put(c, y > 0.42, main); put(c, np.abs(y - 0.44) < 0.05, trim)
        put(c, y < -0.52, boot); put(c, np.abs(y + 0.52) < 0.05, hex_mul(boot, 1.5))
        return c
    return fn


def hex_mul(h, k):
    return "#%02x%02x%02x" % tuple(int(min(255, v * k)) for v in rgb(h))


def dress(main, apron, skin, trim="#ffffff", bodice=None, hem=None, boot="#4a2f1c"):
    """Uzun etek (bacaklar etek rengi), korse bağcıkları, önlük."""
    def fn(part, x, y, z, n):
        front = n[2] < -0.5
        if part == "Torso":
            c = cloth(bodice or main, x, y, z)
            put(c, y < -0.55, main)
            if front:
                put(c, (y > 0.62) & (np.abs(x) < 0.55), "#fbf4e4")
                for k in range(4):
                    for q in (-1, 1):
                        put(c, (np.abs(x) < 0.26) & (np.abs(y - 0.38 + 0.22 * k + 0.36 * q * x) < 0.026), "#fbf4e4")
                if apron:
                    put(c, (np.abs(x) < 0.62) & (y < -0.5), apron)
            put(c, np.abs(y + 0.5) < 0.05, trim)
            return c
        if "Arm" in part:
            c = cloth("#fbf4e4", x, y, z)
            put(c, y > 0.45, bodice or main); put(c, np.abs(y - 0.45) < 0.04, trim); put(c, y < -0.56, skin)
            return c
        c = cloth(main, x, y, z, 0.10)
        c[np.abs((x * 3.2) % 1 - 0.5) < 0.09] *= 0.86                      # kıvrımlar
        if front and apron:
            inner = x < 0.24 if "Right" in part else x > -0.24
            put(c, inner & (y > -0.55), apron)
        put(c, np.abs(y + 0.74) < 0.05, hem or trim); put(c, y < -0.84, boot)
        return c
    return fn


def robe(main, skin, trim=None, chain=False, rope=False, cross=False):
    def fn(part, x, y, z, n):
        front = n[2] < -0.5
        c = cloth(main, x, y, z, 0.09)
        c[np.abs((x * 2.6 + 0.2) % 1 - 0.5) < 0.07] *= 0.82
        if part == "Torso" and front:
            if trim:
                put(c, np.abs(np.abs(x) - 0.3) < 0.09, trim)
            if chain:
                r = np.hypot(x * 0.95, y - 0.75)
                put(c, (np.abs(r - 0.62) < 0.06) & (y < 0.75), "#f3c33f"); put(c, np.hypot(x, y - 0.02) < 0.15, "#f3c33f")
            if cross:
                put(c, (np.abs(x) < 0.05) & (np.abs(y - 0.15) < 0.24), "#e0b040"); put(c, (np.abs(x) < 0.16) & (np.abs(y - 0.22) < 0.05), "#e0b040")
        if part == "Torso" and rope:
            put(c, np.abs(y + 0.55) < 0.06, "#efe0b8")
        if "Arm" in part:
            put(c, np.abs(y + 0.55) < 0.08, trim or hex_mul(main, 0.7)); put(c, y < -0.63, skin)
        if "Leg" in part:
            if rope and front and "Right" in part:
                put(c, (np.abs(x) < 0.07) & (y > -0.1), "#efe0b8")
            put(c, y < -0.88, "#2a1b12")
        return c
    return fn


def reds(fn):
    """Aynı kostüm, kırmızı ayakkabı."""
    def g(part, x, y, z, n):
        c = fn(part, x, y, z, n)
        if "Leg" in part:
            put(c, y < -0.52, "#e02222"); put(c, np.abs(y + 0.52) < 0.05, "#ffd24a")
        return c
    return g


cap = lambda c, c2: Acc().cyl(0.46, 0.80, 0.84, 0.26, c).cyl(0.72, 0.84, 0.5, 0.2, c).cyl(0.46, 0.83, 0.83, 0.12, c2)  # noqa: E731
feather = lambda a, c: a.box((0.72, 0.95, 0.1), (0.08, 0.7, 0.2), c).box((0.74, 1.3, 0.22), (0.07, 0.3, 0.16), c)  # noqa: E731
kerch = lambda c: Acc().cyl(0.30, 0.76, 0.74, 0.36, c).cyl(0.66, 0.74, 0.36, 0.2, c).box((0, -0.1, 0.52), (1.12, 1.0, 0.3), c)  # noqa: E731
straw = lambda b: Acc().cyl(0.50, 1.12, 1.08, 0.08, STRAW).cyl(0.58, 0.68, 0.56, 0.36, STRAW).cyl(0.58, 0.695, 0.68, 0.12, b)  # noqa: E731


def doctor_hat(a, hair):
    a.cyl(0.46, 0.80, 0.78, 0.3, BLACK).box((0, 0.84, 0), (1.7, 0.12, 1.7), BLACK).cyl(0.90, 0.12, 0.12, 0.1, GOLD).box((0.8, 0.6, -0.8), (0.1, 0.46, 0.1), GOLD)
    a.box((0, -0.55, -0.52), (0.9, 0.8, 0.34), hair).box((0, -1.0, -0.5), (0.56, 0.3, 0.28), hair).box((0, -0.16, -0.65), (0.7, 0.13, 0.1), hair)
    return a


SK = "#EDBF99"
kt = tunic("#f07a1c", "#22325f", SK, hood=True)
make("kubo_1518", "kubo", kt, None, keep=("Kubo Headphones",))
ks = skin_of("kai")
kt2 = tunic("#d9a21f", "#5a6b7d", ks, trim="#fff0c0")
make("kai_1518", "kai", kt2, None, keep=KEEP("kai"))
make("kai_red", "kai", reds(kt2), None, keep=KEEP("kai"))
make("troffea", "mom", dress("#2f6fae", "#fbf4e4", skin_of("mom"), bodice="#24507f", hem="#ffd24a"), kerch(WHITE))
make("p_ben", "ben", tunic("#4f8a4a", "#7a5a3c", skin_of("ben"), patch="#c9a24a"), straw(RED))
make("p_theo", "theo", tunic("#7c3f52", "#4b4a55", skin_of("theo")), cap(GREEN, GOLD))
make("p_dad", "dad", tunic("#8a6a45", "#53422f", skin_of("dad"), trim="#d8c39a", patch="#5f7f9a"), None, keep=KEEP("dad"))
make("p_gary", "gary", tunic("#4a6f93", "#5b4630", skin_of("gary"), sleeve="#e8dcc0"), None, keep=KEEP("gary"))
make("p_zoe", "zoe", dress("#c0504a", "#fbf4e4", skin_of("zoe"), bodice="#7f2d33"), None, keep=KEEP("zoe"))
make("p_lily", "lily", dress("#5f9a58", None, skin_of("lily"), bodice="#3e6e3c", hem="#f7d154"), None, keep=KEEP("lily"))
make("p_nora", "nora", dress("#8a5fa8", "#f3e3c8", skin_of("nora"), bodice="#5f3f7c"), None, keep=KEEP("nora"))
make("p_grandma", "grandma", dress("#6f6257", "#dccdb0", skin_of("grandma"), bodice="#54483f"), kerch(RED), keep=())
make("doc_a", "principal", robe("#23242e", skin_of("principal"), trim="#8c2f2a"), doctor_hat(Acc(), CREAM))
make("doc_b", "dad", robe("#3b2b52", skin_of("dad"), trim="#d9a53c"), doctor_hat(Acc(), GREY))
make("council", "mayor", robe("#a02828", skin_of("mayor"), trim="#f4ead2", chain=True), feather(cap(BLACK, GOLD), WHITE))
make("priest", "gary", robe("#7a5230", skin_of("gary"), rope=True, cross=True), Acc().cyl(0.36, 0.77, 0.73, 0.2, DKBR))
print("1518 kostümleri hazır", [skin_of(n) for n in ("kai", "mom", "ben", "theo", "gary", "zoe", "mayor", "principal")])
