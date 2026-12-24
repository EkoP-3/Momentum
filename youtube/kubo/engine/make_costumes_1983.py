"""1983 sığınak üniformaları (Petrov bölümü). Kullanım (motor kökünde): python make_costumes_1983.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "make_costumes_1518.py")).read()
exec(src[:src.index("\ndef tunic(")])                                       # boyama, şapka ve ten rengi araçları

PAL = ["#14161d", "#f5b921", "#1b2f66", "#ffffff", "#c22b2b", "#5a3a22", "#66734a", "#8d8f96", "#e9e4d6", "#3a2517", "#4c5836", "#7d8a5a"]
BLACK, GOLD, NAVY, WHITE, RED, BROWN, OLIVE, GREY, CREAM, DKBR, OLIVE2, OLIVE3 = range(12)


def uniform(main, skin, trouser=None, board="#c22b2b", medals=0, belt=True, collar="#c22b2b", orange=False):
    trouser = trouser or main

    def fn(part, x, y, z, n):
        front = n[2] < -0.5
        if part == "Torso":
            c = cloth(main, x, y, z)
            if front:
                v = np.abs(x) < 0.30 * np.clip((y - 0.35) / 0.65, 0, 1)
                put(c, np.abs(x) < 0.30 * np.clip((y - 0.35) / 0.65, 0, 1) + 0.10 * (y > 0.35), collar)
                put(c, v, "#f07a1c" if orange else "#e8e2c8")
                if not orange:
                    put(c, v & (np.abs(x) < 0.08), "#23262f")
                put(c, (np.abs(x) < 0.012) & (y < 0.35), "#2a3020")
                for by in (0.2, -0.1, -0.4, -0.8):
                    put(c, (x - 0.1) ** 2 + (y - by) ** 2 < 0.06 ** 2, "#f0c24a")
                for s in (-1, 1):
                    put(c, (np.abs(x - s * 0.58) < 0.22) & (np.abs(y - 0.18) < 0.025), "#2f3722")
                for k in range(medals):                                      # göğüste nişanlar
                    mx, my = 0.36 + 0.2 * (k % 3), 0.62 - 0.3 * (k // 3)
                    put(c, (np.abs(x - mx) < 0.075) & (np.abs(y - my) < 0.07), ("#c22b2b", "#f0c24a", "#3c6eb4")[k % 3])
                    put(c, (x - mx) ** 2 + (y - my + 0.13) ** 2 < 0.07 ** 2, "#f5c542")
            if belt:
                put(c, np.abs(y + 0.6) < 0.08, "#4a2f1c")
                if front:
                    put(c, (np.abs(x) < 0.15) & (np.abs(y + 0.6) < 0.1), "#f0c24a")
            return c
        if "Arm" in part:
            c = cloth(main, x, y, z)
            put(c, y > 0.86, board); put(c, np.abs(y - 0.86) < 0.03, "#f0c24a"); put(c, np.abs(y + 0.5) < 0.04, collar); put(c, y < -0.6, skin)
            return c
        c = cloth(trouser, x, y, z)
        put(c, (np.abs(z) < 0.07) & (np.abs(n[0]) > 0.5), collar); put(c, y < -0.35, "#1a1c22")
        return c
    return fn


def coat(main, skin, scarf):
    def fn(part, x, y, z, n):
        c = cloth(main, x, y, z)
        if part == "Torso":
            put(c, y > 0.72, scarf)
            if n[2] < -0.5:
                put(c, (np.abs(x - 0.2) < 0.13) & (y > 0.1), scarf); put(c, (np.abs(x) < 0.015) & (y < 0.7), "#22252b")
                for by in (0.3, -0.1, -0.5):
                    put(c, (x + 0.14) ** 2 + (y - by) ** 2 < 0.06 ** 2, "#22252b")
        elif "Arm" in part:
            put(c, y < -0.62, skin)
        else:
            put(c, y < 0.1, "#3b3f49"); put(c, y < -0.7, "#1a1c22")
        return c
    return fn


def peaked(top, band, badge=GOLD):
    """Geniş tepeli subay şapkası."""
    a = Acc().cyl(0.44, 0.80, 0.80, 0.2, band).cyl(0.62, 0.82, 1.06, 0.2, top).cyl(0.82, 1.06, 0.95, 0.1, top)
    return a.box((0, 0.47, -0.84), (1.0, 0.07, 0.46), BLACK).box((0, 0.6, -0.82), (0.24, 0.22, 0.08), badge)


side = lambda c, b: Acc().box((0, 0.68, 0), (1.05, 0.3, 1.45), c).box((0, 0.56, 0), (1.12, 0.12, 1.52), b).box((0, 0.68, -0.76), (0.16, 0.16, 0.06), RED)  # noqa: E731

make("petrov", "dad", uniform("#66734a", skin_of("dad"), "#4c5836", medals=3), peaked(OLIVE, RED), keep=())
make("petrov_civ", "dad", coat("#5b6472", skin_of("dad"), "#a8473c"), None, keep=("Pal Hair",))
make("general", "mayor", uniform("#3f4c66", skin_of("mayor"), "#2c3650", board="#f0c24a", medals=9), mustache(peaked(NAVY, RED), WHITE, 0.36, curl=False), keep=())
make("kubo_83", "kubo", uniform("#66734a", "#EDBF99", "#22325f", board="#f07a1c", collar="#f07a1c", orange=True), None, keep=("Kubo Headphones",))
for n, b in (("op_a", "ben"), ("op_b", "theo"), ("op_c", "gary")):
    make(n, b, uniform("#74815a", skin_of(b), "#4c5836"), side(OLIVE2, RED), keep=())
print("1983 kostümleri hazır")
