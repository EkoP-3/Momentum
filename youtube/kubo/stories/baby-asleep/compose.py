"""Kurgu: planları birleştirir, tek üst yazıyı ve sesi ekler (-14 LUFS).
python compose.py ÇIKTI.mp4                       (parts/<plan>.mp4)
python compose.py taslak KARE_KLASÖRÜ ÇIKTI.mp4   (animatic.sh kareleri)"""
import glob, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.io import wavfile
import sound
HERE = os.path.dirname(os.path.abspath(__file__)); W, H, FPS = 720, 1280, 24; TITLE = ("the baby finally", "fell asleep"); FONT = os.path.expanduser("~/town-story-engine/assets/fonts/Montserrat-900.ttf")
LUT = np.arange(256) / 255; LUT = (np.clip(LUT + 0.045 * np.sin((LUT - 0.5) * 2 * np.pi) + 0.012, 0, 1) * 255).astype("u1")
card = Image.new("RGBA", (W, H), (0, 0, 0, 0)); _d = ImageDraw.Draw(card); _f = ImageFont.truetype(FONT, 50)
for i, s in enumerate(TITLE):
    _d.text((W / 2, 150 + 60 * i), s, font=_f, fill="#ffffff", anchor="mm", stroke_width=7, stroke_fill="#0b0b12")


def draft(root):
    for n, d in sound.ORDER:
        F = {int(re.findall(r"(\d+)\.png$", p)[0]): p for p in glob.glob("%s/%s/frames/*.png" % (root, n))}; last = None
        for i in range(1, round(d * FPS) + 1):
            last = np.asarray(Image.open(F[i]).convert("RGB").resize((W, H), Image.LANCZOS)) if i in F else last; yield last


def final():
    for n, d in sound.ORDER:
        x = subprocess.run(["ffmpeg", "-v", "error", "-i", "%s/parts/%s.mp4" % (HERE, n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout; a = np.frombuffer(x, "u1").reshape(-1, H, W, 3); assert len(a) == round(d * FPS), n; yield from a


if __name__ == "__main__":
    dr = sys.argv[1] == "taslak"; out = sys.argv[-1]; wav = out + ".wav"; x = sound.build(); wavfile.write(wav, sound.SR, (x / np.abs(x).max() * 32000).astype("int16"))
    I = float(subprocess.run(["ffmpeg", "-hide_banner", "-i", wav, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.rsplit("I:", 1)[1].split("LUFS")[0])
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-i", wav, "-af", "volume=%.2fdB,aresample=176400,alimiter=limit=0.70:level=0:attack=2:release=60,aresample=44100" % (-14 - I), "-c:v", "libx264", "-crf", "22" if dr else "16", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-aac_coder", "fast", "-b:a", "256k", "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE); n = 0
    hide = (sound.S0["phone"] + 2.1, sound.S0["dance"])                             # akvaryum yakın çekiminde üst yazı yok
    for a in (draft(sys.argv[2]) if dr else final()):
        im = Image.fromarray(LUT[a]); im.paste(card, (0, 0), card) if not hide[0] <= n / FPS < hide[1] else None; p.stdin.write(im.tobytes()); n += 1
    p.stdin.close(); p.wait(); os.remove(wav); print(n, "kare", round(n / FPS, 2), "sn, ham ses", I)
