"""Card Game dokuları: fatura, başvuru, hesap özeti, kartlar, halı, slot ekranı, neon şehir, gökyüzleri, uçuş panosu."""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont
R = os.path.expanduser("~/town-story-engine/assets/"); G = R + "generated/cg_"; F = lambda n, f="Montserrat-900.ttf": ImageFont.truetype(R + "fonts/" + f, n)  # noqa: E731
INK, WINE, GOLD = "#23252e", "#74283a", "#c8963a"


def stamp(im, xy, txt, col, size, rot):
    w = Image.new("RGBA", (int(size * .74 * len(txt) + size * .9), int(size * 1.7))); d = ImageDraw.Draw(w); d.rounded_rectangle((6, 6, w.width - 7, w.height - 7), size // 6, outline=col, width=size // 9); d.text((w.width / 2, w.height / 2), txt, font=F(size), fill=col, anchor="mm"); w = w.rotate(rot, expand=True, resample=3); im.paste(w, (xy[0] - w.width // 2, xy[1] - w.height // 2), w)


def bill():
    im = Image.new("RGB", (700, 1500), "#f6efdc"); d = ImageDraw.Draw(im); d.rectangle((0, 0, 700, 170), fill=WINE); d.text((350, 88), "FUEL BILL", font=F(96), fill="#f6efdc", anchor="mm"); r = random.Random(2)
    for i in range(13): y = 240 + 62 * i; d.rounded_rectangle((60, y, 60 + r.randint(220, 380), y + 20), 9, fill="#a79f8b"); d.rounded_rectangle((530, y, 640, y + 20), 9, fill="#a79f8b"); d.line((50, y + 41, 650, y + 41), fill="#ddd3ba", width=3)
    d.rectangle((40, 1080, 660, 1096), fill=INK); d.text((350, 1165), "TOTAL", font=F(80), fill=INK, anchor="mm"); d.text((350, 1320), "$24,000", font=F(150), fill="#c8322f", anchor="mm"); im.save(G + "bill.png"); stamp(im, (350, 760), "PAID", "#2f8a4e", 190, 16); im.save(G + "paid.png")


def loan():
    im = Image.new("RGB", (900, 1150), "#fbf8ee"); d = ImageDraw.Draw(im); d.text((450, 130), "WE NEED", font=F(104), fill=INK, anchor="mm"); d.text((450, 245), "MONEY", font=F(150), fill=WINE, anchor="mm"); r = random.Random(4)
    for i in range(11): y = 390 + 58 * i; d.rounded_rectangle((90, y, r.randint(520, 810), y + 20), 9, fill="#b8b3a6")
    im.save(G + "loan.png"); stamp(im, (450, 660), "NO", "#d2302c", 370, 11); im.save(G + "no.png")


def stmt():
    im = Image.new("RGB", (1000, 1250), "#fbf8ee"); d = ImageDraw.Draw(im); d.rectangle((0, 0, 1000, 190), fill="#2e5a50"); d.text((500, 98), "BANK BALANCE", font=F(100), fill="#fbf8ee", anchor="mm")
    for i, (a, b) in enumerate((("FRIDAY", "$5,000"),)): y = 360; d.text((90, y), a, font=F(70), fill="#8b8678", anchor="lm"); d.text((910, y), b, font=F(70), fill="#8b8678", anchor="rm"); d.line((80, y + 64, 920, y + 64), fill="#ddd6c4", width=4)
    d.text((500, 640), "MONDAY", font=F(96), fill=INK, anchor="mm"); d.text((500, 860), "$32,000", font=F(226), fill="#1f7a45", anchor="mm"); im.save(G + "stmt.png"); d.ellipse((30, 800, 970, 1100), outline="#d2302c", width=14); im.save(G + "stmt2.png")


def pip(d, s, x, y, r, c):
    if s == "h": d.ellipse((x - r, y - r, x + .08 * r, y + .15 * r), fill=c); d.ellipse((x - .08 * r, y - r, x + r, y + .15 * r), fill=c); d.polygon([(x - .96 * r, y - .2 * r), (x + .96 * r, y - .2 * r), (x, y + r)], fill=c)
    elif s == "s": d.ellipse((x - r, y - .2 * r, x + .08 * r, y + .8 * r), fill=c); d.ellipse((x - .08 * r, y - .2 * r, x + r, y + .8 * r), fill=c); d.polygon([(x - .96 * r, y + .2 * r), (x + .96 * r, y + .2 * r), (x, y - r)], fill=c); d.polygon([(x, y), (x - .4 * r, y + 1.25 * r), (x + .4 * r, y + 1.25 * r)], fill=c)
    elif s == "d": d.polygon([(x, y - r), (x + .75 * r, y), (x, y + r), (x - .75 * r, y)], fill=c)
    else: [d.ellipse((x + a * r - .5 * r, y + b * r - .5 * r, x + a * r + .5 * r, y + b * r + .5 * r), fill=c) for a, b in ((0, -.5), (-.5, .2), (.5, .2))]; d.polygon([(x, y), (x - .35 * r, y + 1.2 * r), (x + .35 * r, y + 1.2 * r)], fill=c)


def cards():
    for n, t, s in (("k", "K", "h"), ("6", "6", "c"), ("9", "9", "s"), ("5", "5", "d")):
        im = Image.new("RGB", (500, 700), "#fffdf6"); d = ImageDraw.Draw(im); c = "#cf2b2f" if s in "hd" else "#1d1f26"; d.text((95, 110), t, font=F(150), fill=c, anchor="mm"); pip(d, s, 95, 240, 46, c); pip(d, s, 270, 400, 150, c); im.save(G + "c%s.png" % n)
    im = Image.new("RGB", (500, 700), "#fffdf6"); d = ImageDraw.Draw(im); d.rounded_rectangle((28, 28, 472, 672), 30, fill=WINE); [d.polygon([(x, y - 30), (x + 22, y), (x, y + 30), (x - 22, y)], fill="#a24a5c") for j, y in enumerate(range(80, 650, 54)) for x in range(74 + 29 * (j % 2), 450, 58)]; im.save(G + "back.png")


def carpet():
    im = Image.new("RGB", (512, 512), "#5a1f2e"); d = ImageDraw.Draw(im)
    for cx, cy in ((0, 0), (512, 0), (0, 512), (512, 512), (256, 256)):
        for r, c in ((150, "#6d2838"), (112, "#a9772f"), (98, "#5a1f2e"), (54, "#35586a"), (26, "#c8963a")): d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], fill=c)
    im.save(G + "carpet.png")


def slot():
    im = Image.new("RGB", (600, 900), "#2a1620"); d = ImageDraw.Draw(im); d.rounded_rectangle((20, 20, 580, 250), 30, fill="#b8433f"); d.text((300, 138), "LUCKY", font=F(130), fill="#ffe7a8", anchor="mm"); d.rounded_rectangle((30, 300, 570, 620), 24, fill="#f6ead0")
    for i, (t, c) in enumerate((("7", "#c8322f"), ("", ""), ("7", "#c8322f"))):
        x = 125 + 175 * i; d.rectangle((x - 76, 322, x + 76, 598), fill="#fffaf0"); d.text((x, 460), t, font=F(190), fill=c, anchor="mm") if t else (d.ellipse((x - 52, 440, x - 2, 490), fill="#c8322f"), d.ellipse((x + 6, 455, x + 56, 505), fill="#c8322f"), d.line((x - 26, 440, x + 14, 380), fill="#3f8a52", width=9), d.line((x + 32, 455, x + 14, 380), fill="#3f8a52", width=9))
    [d.ellipse((90 + 105 * i, 690, 165 + 105 * i, 765), fill=c) for i, c in enumerate(("#f2b53a", "#4f8fd6", "#57a365", "#e0524d"))]; im.save(G + "slot.png")


def grad(w, h, st):
    im = Image.new("RGB", (1, h)); p = lambda c: [int(c[i:i + 2], 16) for i in (1, 3, 5)]  # noqa: E731
    for y in range(h):
        u = y / (h - 1)
        for (a, c), (b, e) in zip(st, st[1:]):
            if a <= u <= b: v = (u - a) / (b - a); im.putpixel((0, y), tuple(int(q + (z - q) * v) for q, z in zip(p(c), p(e)))); break
    return im.resize((w, h))


def skies():
    im = grad(2048, 1024, [(0, "#0b1030"), (.55, "#232a62"), (.85, "#6a4a86"), (1, "#c97a86")]); d = ImageDraw.Draw(im); r = random.Random(3)
    for _ in range(420): x, y, q = r.randrange(2048), int(r.random() ** 1.5 * 760), r.choice((1, 1, 2)); d.ellipse((x, y, x + q, y + q), fill=(200, 210, 245))
    im.save(G + "night.png"); im = grad(2048, 1024, [(0, "#5f8fc4"), (.45, "#a9c6dc"), (.75, "#f6d3a2"), (1, "#f8a869")]); d = Image.new("RGBA", im.size); e = ImageDraw.Draw(d); r = random.Random(8)
    for _ in range(11):
        x, y, w = r.randrange(2048), r.randint(330, 860), r.randint(160, 420)
        for k in range(9): a = x + r.randint(-w // 2, w // 2); b = r.randint(50, 110); e.ellipse((a - b, y - b * .22 + r.randint(-10, 10), a + b, y + b * .22), fill=(255, 238, 214, 150))
    a_ = d.getchannel("A").filter(ImageFilter.GaussianBlur(9)); im.paste(Image.new("RGB", d.size, "#fff8ec"), (0, 0), a_); im.save(G + "dawn.png")


def strip():
    """Işıklı otel cepheleri: dokuz farklı pencere deseni."""
    r = random.Random(6)
    for k, (w, c) in enumerate((("#2b2748", "#ffd98a"), ("#3a2340", "#ffb36b"), ("#22304f", "#9fd8ff"))):
        im = Image.new("RGB", (512, 1024), w); d = ImageDraw.Draw(im)
        for y in range(20, 1010, 46):
            for x in range(18, 500, 44):
                on = r.random() < .62; d.rectangle((x, y, x + 24, y + 26), fill=c if on else "#171a33")
        im.save(G + "win%d.png" % k)


def board():
    im = Image.new("RGB", (1400, 620), "#14161d"); d = ImageDraw.Draw(im); d.text((700, 70), "DEPARTURES", font=F(76), fill="#f2b53a", anchor="mm")
    for i, (a, b) in enumerate((("HOME", "21:40"), ("LAS VEGAS", "21:45"), ("DENVER", "22:10"))):
        y = 200 + 140 * i
        for j, ch in enumerate((a + " " * 10)[:10] + " " + b): x = 70 + 80 * j; d.rounded_rectangle((x, y - 52, x + 72, y + 52), 9, fill="#2a2e38"); d.text((x + 36, y), ch, font=F(66), fill="#f6f3ea", anchor="mm"); d.line((x, y, x + 72, y), fill="#14161d", width=3)
    im.save(G + "board.png")


def street():
    im = Image.open(R + "generated/sc_view_home_morning.png").convert("RGB"); w, h = im.size; im.crop((0, 0, w, int(h * .735))).save(G + "street.png")


def rmap():
    im = Image.new("RGB", (1380, 780), "#a9c6cf"); d = ImageDraw.Draw(im); d.polygon([(90, 190), (420, 130), (760, 150), (1010, 190), (1180, 110), (1290, 170), (1200, 300), (1130, 420), (1150, 640), (1060, 560), (900, 590), (760, 690), (640, 600), (430, 560), (200, 500), (110, 360)], fill="#e6d8b0"); hub = (850, 430)
    for x, y in ((180, 300), (260, 470), (420, 260), (560, 200), (620, 560), (700, 330), (960, 260), (1120, 240), (1010, 400), (1110, 560)): d.line((x, y, *hub), fill="#b8433f", width=6); d.ellipse((x - 13, y - 13, x + 13, y + 13), fill="#35586a")
    d.ellipse((hub[0] - 26, hub[1] - 26, hub[0] + 26, hub[1] + 26), fill="#b8433f"); im.save(G + "map.png")


def bank():
    im = Image.new("RGB", (900, 270), "#fbf8ee"); d = ImageDraw.Draw(im); d.text((450, 135), "BANK", font=F(210), fill="#2e5a50", anchor="mm"); im.save(G + "bank.png")


if __name__ == "__main__": bank(); street(); rmap(); bill(); loan(); stmt(); cards(); carpet(); slot(); skies(); strip(); board(); open(G + "ok", "w").write("1"); print("dokular hazır")
