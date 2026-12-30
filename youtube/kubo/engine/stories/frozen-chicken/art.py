"""Telefon ekranı ve kova notu -> assets/generated/fc_*.png"""
import os
from PIL import Image, ImageDraw, ImageFont
O = os.path.expanduser("~/town-story-engine/assets/generated/"); os.makedirs(O, exist_ok=True)
F = lambda z, w=700: ImageFont.truetype(os.path.expanduser("~/town-story-engine/assets/fonts/Montserrat-900.ttf"), z)  # noqa: E731
def phone(n, two):
    im = Image.new("RGB", (600, 1120), "#eef1f6"); d = ImageDraw.Draw(im); d.rectangle((0, 0, 600, 190), fill="#2f6fd6"); d.ellipse((34, 58, 142, 166), fill="#ffd3e0"); d.text((88, 112), "M", font=F(64), fill="#c9455a", anchor="mm"); d.text((168, 112), "MOM", font=F(66), fill="#ffffff", anchor="lm"); d.text((568, 30), "5:55", font=F(30), fill="#dbe8ff", anchor="rm")
    def bub(y, lines, t, c, k): h = 74 * len(lines) + 56; d.rounded_rectangle((34, y, 520, y + h), 44, fill=c); [d.text((74, y + 64 + 74 * i), s, font=F(56), fill=k, anchor="lm") for i, s in enumerate(lines)]; d.text((60, y + h + 26), t, font=F(28), fill="#8a93a5", anchor="lm")
    bub(240, ["take the", "chicken", "out!!"], "12:55", "#c3cee0", "#20242e")
    if two: bub(640, ["home in", "5 min"], "now", "#ff4d5e", "#ffffff")
    im.save(O + n + ".png")
phone("fc_msg0", False); phone("fc_msg1", True)
im = Image.new("RGB", (640, 1440)); d = ImageDraw.Draw(im)
for y in range(1440): u = y / 900; d.line((0, y, 640, y), fill=tuple(int(a + (b - a) * min(1, u)) for a, b in zip((96, 108, 176), (255, 176, 104))))
d.ellipse((400, 640, 520, 760), fill="#fff0c0"); d.polygon([(0, 700), (120, 560), (250, 700), (250, 900), (0, 900)], fill="#7a4a58"); d.rectangle((60, 740, 130, 820), fill="#ffd27a")
for i in range(9): d.ellipse((i * 80 - 60, 810 + 18 * (i % 2), i * 80 + 70, 960), fill="#4b6b46")
d.rectangle((0, 890, 640, 1000), fill="#4b6b46"); d.rectangle((0, 980, 640, 1440), fill="#8b7a70"); d.polygon([(180, 1440), (270, 980), (390, 980), (560, 1440)], fill="#a5958a"); im.save(O + "fc_yard.png")
im = Image.new("RGB", (512, 512), "#ffe14a"); d = ImageDraw.Draw(im); d.rectangle((0, 0, 512, 90), fill="#f5d231"); d.text((256, 220), "KNEW", font=F(148), fill="#1d2a52", anchor="mm"); d.text((256, 366), "IT", font=F(148), fill="#d8302f", anchor="mm"); im.save(O + "fc_note.png")
