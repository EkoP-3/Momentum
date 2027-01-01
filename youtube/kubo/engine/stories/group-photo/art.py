"""Makine ekranı: MEMORY FULL. gp_shot.png son fotoğraf çizilince compose.py tarafından yenilenir."""
import os
from PIL import Image, ImageDraw, ImageFont
R = os.path.expanduser("~/town-story-engine/"); F = lambda n: ImageFont.truetype(R + "assets/fonts/Montserrat-900.ttf", n) if os.path.exists(R + "assets/fonts/Montserrat-900.ttf") else ImageFont.load_default(n)  # noqa: E731
W, H = 1000, 600; a = Image.new("RGB", (W, H), "#12151c"); d = ImageDraw.Draw(a); d.rounded_rectangle((110, 60, 890, 540), 50, fill="#c9261f")
for t, y, n in (("MEMORY", 205, 150), ("FULL", 365, 150)): d.text((500, y), t, font=F(n), fill="white", anchor="mm")
d.text((500, 485), "PHOTO NOT SAVED", font=F(52), fill="#ffd9d6", anchor="mm"); a.save(R + "assets/generated/gp_full.png")
if not os.path.exists(R + "assets/generated/gp_shot.png"): Image.new("RGB", (W, H), "#7fa39b").save(R + "assets/generated/gp_shot.png")
