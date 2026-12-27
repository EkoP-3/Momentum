"""3 AM Snack kurgusu: planları sırayla birleştirir, renk + üst yazı ekler, sesi (-14 LUFS) bağlar.
python compose.py ÇIKTI.mp4            (parts/<plan>.mp4 gerekir)
python compose.py sheet ÇIKTI.jpg 0.5,1.2,...   (yalnız kareler)"""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import sound
HERE = os.path.dirname(os.path.abspath(__file__)); W, H, FPS = 720, 1280, 24
FONT = os.path.expanduser("~/town-story-engine/assets/fonts/Montserrat-900.ttf")
S0, TOTAL = sound.S0, sound.TOTAL
B0 = S0["bed_b"]
TITLES = [(0.0, B0, "How I think I look"), (B0, S0["finale"] + 0.92, "How I actually sound")]
BOOMS = [S0[s] + t for s, ts in dict(bed_b=(.8,), hall_b1=(.22, .66, 1.06), hall_brick=(1.3, 1.56, 1.82, 2.08), hall_plank=(.42, 1.78), kitchen_b1=(.34, .62, .92), kitchen_b2=(.98,), chip_close=(.66,), street=(.1, .62, 1.1)).items() for t in ts]
yy, xx = np.mgrid[0:H, 0:W]; VIG = (1 - 0.20 * np.clip(((xx / W - .5) ** 2 * 2.2 + (yy / H - .5) ** 2 * 1.5) * 1.6, 0, 1) ** 1.2)[..., None].astype("f4")
LUT = np.arange(256) / 255; LUT = np.clip(LUT + 0.045 * np.sin((LUT - 0.5) * 2 * np.pi) * 1.0 + 0.012, 0, 1).astype("f4")


def frames():
    for n, d in sound.ORDER:
        c = round(d * FPS); x = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(os.environ.get("PARTS", os.path.join(HERE, "parts")), n + ".mp4"), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        a = np.frombuffer(x, "u1").reshape(-1, H, W, 3); assert len(a) == c, (n, len(a), c); yield from a


def card(text):
    f = ImageFont.truetype(FONT, 54); im = Image.new("RGBA", (W * 2, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((W, 158), text, font=f, fill=(0, 0, 0, 120), anchor="mm", stroke_width=9, stroke_fill=(0, 0, 0, 120)); d.text((W, 150), text, font=f, fill="#ffffff", anchor="mm", stroke_width=8, stroke_fill="#0b0b12"); return im


CARDS = [card(t[2]) for t in TITLES]


def finish(a, n):
    t = n / FPS; x = LUT[a]; g = x.mean(-1, keepdims=True); x = np.clip((g + (x - g) * 1.10) * VIG, 0, 1); im = Image.fromarray((x * 255 + 0.5).astype("u1"))
    for (t0, t1, _), c in zip(TITLES, CARDS):
        if t0 <= t < t1:
            u = t - t0; k = 1.0 if t0 == 0 else 1 + 0.55 * np.exp(-u * 13) * np.cos(u * 26); dx = dy = 0.0                    # ilk yazı ilk karede hazırdır
            for b in BOOMS:
                v = t - b
                if t0 > 0 and 0 <= v < 0.30:
                    dx += 13 * (1 - v / .3) * np.sin(v * 95); dy += 11 * (1 - v / .3) * np.cos(v * 80)
            q = c.resize((int(c.width * k), int(c.height * k)), Image.LANCZOS) if abs(k - 1) > 0.004 else c
            im.paste(q, (int(W / 2 - q.width / 2 + dx), int(172 - q.height / 2 + dy)), q)
    return im


if __name__ == "__main__":
    if sys.argv[1] == "sheet":
        want = {round(float(s) * FPS) for s in sys.argv[3].split(",")}; got = [finish(a, n) for n, a in enumerate(frames()) if n in want]
        S = Image.new("RGB", (360 * min(7, len(got)), 640 * -(-len(got) // 7)))
        for i, g in enumerate(got):
            S.paste(g.resize((360, 640)), (i % 7 * 360, i // 7 * 640))
        S.save(sys.argv[2], quality=90); sys.exit()
    from scipy.io import wavfile
    out = sys.argv[1]; wav = out + ".wav"; x = sound.build(); wavfile.write(wav, sound.SR, (x / max(1, np.abs(x).max()) * 32000).astype("int16"))
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", wav, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr; I = float(m.rsplit("I:", 1)[1].split("LUFS")[0])
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-i", wav, "-af", "volume=%.2fdB,aresample=176400,alimiter=limit=0.70:level=0:attack=2:release=60,aresample=44100" % (-14 - I + 0.2),
                          "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-aac_coder", "fast", "-b:a", "256k", "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
    n = 0
    for n, a in enumerate(frames()):
        p.stdin.write(finish(a, n).tobytes())
    p.stdin.close(); p.wait(); os.remove(wav); print(n + 1, "kare", round(TOTAL, 2), "sn, ham ses", I, "LUFS")
