"""Kurgu: planları birleştirir, ışık ve sesi ekler (-17 LUFS). Üstte 2-3 kelimelik başlık: kimin kiminle dövüştüğünü söyler, hikâye değiştikçe değişir.
python compose.py ÇIKTI.mp4                       (parts/<plan>.mp4)
python compose.py taslak KARE_KLASÖRÜ ÇIKTI.mp4   (yarım kare hızında ön izleme kareleri)"""
import glob, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.io import wavfile
import mqsound as sound
HERE = os.path.dirname(os.path.abspath(__file__)); W, H, FPS = 720, 1280, 24
LUT = np.arange(256) / 255; LUT = (np.clip(LUT + 0.045 * np.sin((LUT - 0.5) * 2 * np.pi) + 0.012, 0, 1) * 255).astype("u1")

FONT = os.path.expanduser("~/town-story-engine/assets/fonts/Montserrat-900.ttf"); S0 = sound.S0; WH, YE, RE = "#ffffff", "#ffd23a", "#ff4a5c"
TITLES = [(0, [("ME", YE), ("vs", WH), ("MOSQUITO", RE)]), (S0["mom"] + .25, [("MOM", YE), ("vs", WH), ("MOSQUITO", RE)]), (S0["smack"] + 2.95, [("MOM", YE), ("WINS", WH)]), (S0["night"], [("ME", YE), ("vs", WH), ("MOSQUITO", RE)]), (S0["night"] + 2.0, [("ME", YE), ("vs", WH), ("MOSQUITOES", RE)])]


def title(words, y=215, size=86):
    f, g = ImageFont.truetype(FONT, size), ImageFont.truetype(FONT, round(size * .62)); fs = [g if w == "vs" else f for w, _ in words]; ws = [q.getlength(w) for (w, _), q in zip(words, fs)]; gap = 22; x0 = x = (1080 - sum(ws) - gap * (len(ws) - 1)) / 2
    im = Image.new("RGBA", (1080, 260)); sh = Image.new("RGBA", im.size); d, e = ImageDraw.Draw(im), ImageDraw.Draw(sh)
    for (w, c), q, n in zip(words, fs, ws): e.text((x, 172), w, font=q, fill=(0, 0, 0, 170), stroke_width=11, stroke_fill=(0, 0, 0, 170), anchor="ls"); d.text((x, 164), w, font=q, fill=c, stroke_width=9, stroke_fill="#17131f", anchor="ls"); x += n + gap
    return Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7)), im), y - 134


CARDS = [(t, *title(w)) for t, w in TITLES]


def dress(a, t):
    im = Image.fromarray(a).resize((1080, 1920), Image.LANCZOS); t0, c, y = [q for q in CARDS if q[0] <= t + 1e-6][-1]; u = (t - t0) * FPS; k = 1 + (.22 * (1 - u / 5) ** 2 if 0 < t0 and u < 5 else 0)
    if k > 1: c2 = c.resize((round(1080 * k), round(260 * k)), Image.LANCZOS); im.paste(c2, (540 - c2.width // 2, y + 130 - c2.height // 2), c2)
    else: im.paste(c, (0, y), c)
    return im.tobytes()


def draft(root):
    for n, d in sound.ORDER:
        F = {int(re.findall(r"(\d+)\.png$", p)[0]): p for p in glob.glob("%s/%s/frames/*.png" % (root, n))}; last = np.zeros((H, W, 3), "u1")
        for i in range(1, round(d * FPS) + 1):
            last = np.asarray(Image.open(F[i]).convert("RGB").resize((W, H), Image.LANCZOS)) if i in F else last; yield last


def final():
    for n, d in sound.ORDER:
        x = subprocess.run(["ffmpeg", "-v", "error", "-i", "%s/parts/%s.mp4" % (HERE, n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout; a = np.frombuffer(x, "u1").reshape(-1, H, W, 3); assert len(a) == round(d * FPS), (n, len(a)); yield from a


if __name__ == "__main__":
    dr = sys.argv[1] == "taslak"; out = sys.argv[-1]; wav = out + ".wav"; x = sound.build(); wavfile.write(wav, sound.SR, (x / np.abs(x).max() * 32000).astype("int16"))
    I = float(subprocess.run(["ffmpeg", "-hide_banner", "-i", wav, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.rsplit("I:", 1)[1].split("LUFS")[0])
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-i", wav, "-af", "volume=%.2fdB,aresample=176400,alimiter=limit=0.70:level=0:attack=2:release=60,aresample=44100" % (-17 - I), "-vf", "unsharp=5:5:0.3", "-c:v", "libx264", "-crf", "24" if dr else "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-aac_coder", "fast", "-b:a", "256k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    n = 0
    for a in (draft(sys.argv[2]) if dr else final()): p.stdin.write(dress(LUT[a], n / FPS)); n += 1
    p.stdin.close(); p.wait(); os.remove(wav); print(n, "kare", round(n / FPS, 2), "sn, ham ses", I)
