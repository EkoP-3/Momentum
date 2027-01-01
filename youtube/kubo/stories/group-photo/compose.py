"""Kurgu: çekimler + flaş + fotoğraf kartları + üst yazı, sayaç ve kalan haklar. python compose.py <kare klasörü> ÇIKTI.mp4 [G] ; python compose.py shot <kare klasörü>: son fotoğrafı makine ekranına yazar."""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.io import wavfile
import sound
FPS = 24; TTF = os.path.expanduser("~/town-story-engine/assets/fonts/Montserrat-900.ttf"); GEN = os.path.expanduser("~/town-story-engine/assets/generated/")
LUT = np.arange(256) / 255; LUT = (np.clip(LUT + 0.045 * np.sin((LUT - 0.5) * 2 * np.pi) + 0.012, 0, 1) * 255).astype("u1")
CROP = {1: (.5, .62, .96), 2: (.50, .52, .80), 3: (.5, .52, .96), 4: (.5, .52, .86)}     # fotoğrafın ortası (x, y) ve genişliği, kareye oranla
OUT = 5                                                                                    # kartın sonraki çekimin üstünden kayıp çıktığı kare


def prev(i):
    n = sound.TL[i - 1][0]; return n, sound.TL[i - 1][1]


class Cut:
    def __init__(s, root, W):
        s.r, s.W, s.H, s.k = root, W, W * 16 // 9, W / 1080; F = lambda n: ImageFont.truetype(TTF, int(n * s.k)); s.ft, s.fn = F(54), F(74); s.hud = {}; s.c = {}  # noqa: E731

    def frame(s, n, i): return Image.fromarray(LUT[np.asarray(Image.open("%s/%s_%04d.png" % (s.r, n, i)).convert("RGB").resize((s.W, s.H), 3))])

    def photo(s, j):
        if j not in s.c:
            i = [q[0] for q in sound.TL].index("#%d" % j); im = s.frame(*prev(i)); cx, cy, w = CROP[j]; w = int(w * s.W); h = int(w * 1.16); x = min(max(0, int(cx * s.W - w / 2)), s.W - w); y = min(max(0, int(cy * s.H - h / 2)), s.H - h)
            pw = int(.80 * s.W); ph = int(pw * 1.16); b = int(30 * s.k); card = Image.new("RGBA", (pw + 2 * b, ph + 5 * b), "#fbf9f3"); card.paste(im.crop((x, y, x + w, y + h)).resize((pw, ph), 3), (b, b)); bg = Image.eval(im.filter(ImageFilter.GaussianBlur(22 * s.k)), lambda v: int(v * .55)); s.c[j] = (im, card, bg)
        return s.c[j]

    def put(s, im, j, u, out=0.0):
        """u 0→1: tam kareden karta küçülür; out 0→1: aşağı kayıp çıkar."""
        card = s.photo(j)[1]; e = 1 - (1 - u) ** 3; z = 1.22 - .22 * e; a = (-4, 4, -3, 3)[j - 1] * e; c = card.resize((int(card.width * z), int(card.height * z)), 3).rotate(a, expand=True, resample=3); im.paste(c, ((s.W - c.width) // 2, int(s.H * .545 - c.height / 2 + s.H * 1.1 * out ** 2)), c); return im

    def over(s, im, t, f):
        """Üst yazı, kırmızı sayaç, dört hak."""
        c = sound.count(t); left = 4 - sum(t >= q for q in sound.SHOT); key = (c, left)
        if key not in s.hud:
            o = Image.new("RGBA", (s.W, s.H)); d = ImageDraw.Draw(o); k = s.k; X = s.W / 2; d.text((X, 190 * k), "POV: trying to take a photo", font=s.ft, fill="white", anchor="mm", stroke_width=int(7 * k), stroke_fill="#0b0b12"); y = 276 * k; k *= .66
            d.rounded_rectangle((X - 210 * k, y - 68 * k, X + 210 * k, y + 68 * k), int(26 * k), fill="#14161d", outline="#3a3f4b", width=max(1, int(5 * k))); d.text((X - 110 * k, y - 2 * k), str(c) if c else "0" if any(0 <= t - q < 1 for q in sound.SHOT) else "10", font=s.fn, fill="#ff3b30" if c else "#7a2a28", anchor="mm")
            for i in range(4): x = X + (12 + 46 * i) * k; on = i < left; d.rounded_rectangle((x, y - 27 * k, x + 37 * k, y + 27 * k), int(5 * k), fill="#f6f3ea" if on else None, outline="#f6f3ea" if on else "#565c69", width=max(1, int(4 * k))); on and d.rectangle((x + 6 * k, y - 20 * k, x + 31 * k, y + 10 * k), fill="#7fb3d8")
            s.hud[key] = o
        o = s.hud[key]; im.paste(o, (0, 0), o); return im

    def run(s):
        g = 0; names = [n for n, _ in sound.TL]
        for i, (n, d) in enumerate(sound.TL):
            for f in range(d):
                if n[0] == "#":
                    j = int(n[1]); im, _, bg = s.photo(j); x = s.put(bg.copy(), j, min(1, f / 6)); w = max(0, 1 - f / 5)
                    if w: x = Image.blend(x, Image.new("RGB", x.size, "white"), w)
                else:
                    x = s.frame(n, f + 1)
                    if i and names[i - 1][0] == "#" and f < OUT: x = s.put(x, int(names[i - 1][1]), 1, (f + 1) / (OUT + 1))
                yield s.over(x, g / FPS, g); g += 1


if __name__ == "__main__":
    if sys.argv[1] == "shot":
        im = Image.open("%s/sit_%04d.png" % (sys.argv[2], dict(sound.TL)["sit"])).convert("RGB"); w, h = im.size; ch = int(w * .6); y = int(h * .53 - ch / 2); im.crop((0, y, w, y + ch)).resize((1000, 600), 3).save(GEN + "gp_shot.png"); sys.exit()
    root, out = sys.argv[1:3]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 1080; C = Cut(root, W); wav = out + ".wav"; x = sound.build(); wavfile.write(wav, sound.SR, (x / np.abs(x).max() * 32000).astype("int16"))
    I = float(subprocess.run(["ffmpeg", "-hide_banner", "-i", wav, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.rsplit("I:", 1)[1].split("LUFS")[0])
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, C.H), "-r", str(FPS), "-i", "-", "-i", wav, "-af", "volume=%.2fdB,aresample=176400,alimiter=limit=0.70:level=0:attack=2:release=60,aresample=44100" % (-15 - I), "-c:v", "libx264", "-crf", "17" if W > 800 else "22", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-aac_coder", "fast", "-b:a", "256k", "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE); n = 0
    for im in C.run(): p.stdin.write(im.tobytes()); n += 1
    p.stdin.close(); p.wait(); os.remove(wav); print(n, "kare", round(n / FPS, 2), "sn, ham ses", I)
