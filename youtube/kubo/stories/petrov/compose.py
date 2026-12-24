"""1983: Dünyayı Kurtaran Adam (Stanislav Petrov). Motor kareleri + kelime kelime altyazı + LED tarzı katmanlar.

python compose.py CLIP_DIR WORK_DIR OUT.mp4
python compose.py CLIP_DIR WORK_DIR preview 0.6,3.2,13.1
"""
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import edit_lib as E  # noqa: E402

W, H = E.W, E.H
PR = os.path.join(HERE, "..", "pet-rock", "audio")
SFX = os.environ.get("TSE_SFX", "/home/user/cocajolaoffical/town-story-engine/assets/sfx")
POP, BOOM = os.path.join(PR, "pop.mp3"), os.path.join(PR, "boom.mp3")
WH = [os.path.join(SFX, "whoosh_%d.wav" % i) for i in range(3)]
snd = lambda n: os.path.join(SFX, n + ".wav")  # noqa: E731
GOLD, RED, NAVY, CREAM = (250, 190, 40), (235, 60, 50), (18, 38, 84), (250, 243, 226)
WORDS = json.load(open(os.path.join(HERE, "words.json")))


def at(word, n=1):
    """n. kez geçen kelimenin başlangıç saniyesi."""
    key = lambda s: "".join(c for c in s.lower() if c.isalnum())  # noqa: E731
    return [w[1] for w in WORDS if key(w[0]) == word][n - 1]


def _ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def _back(x):
    """0->1, sonda hafif taşma."""
    x = max(0.0, min(1.0, x))
    return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2


def _text(d, xy, s, size, fill, anchor="mm", stroke=0, sf=(0, 0, 0)):
    d.text(xy, s, font=E._font(size), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sf)

AU = lambda n: os.path.join(HERE, "audio", n + ".wav")  # noqa: E731
GREEN = (70, 255, 170)


def _panel(w, h, col, a=225):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((5, 5, w - 6, h - 6), 20, fill=(14, 20, 22, a), outline=col + (255,), width=7)
    return im


def _glow(im, r=9):
    """LED ekran parlaması: yazılar sığınaktaki ekranlarla aynı dilden konuşsun."""
    g = im.filter(ImageFilter.GaussianBlur(r))
    return Image.alpha_composite(g, im)


def place_card(t_date, t_loc):
    a, b = _panel(560, 132, RED), _panel(560, 96, (200, 200, 190))
    _text(ImageDraw.Draw(a), (280, 66), "SEPT 26, 1983", 66, (255, 255, 255))
    _text(ImageDraw.Draw(b), (280, 48), "TRUE STORY", 52, (255, 214, 90))
    a, b = _glow(a), _glow(b)

    def draw(ov, lt, t):
        for im, tt, y in ((a, t_date, 950), (b, t_loc, 1072)):
            if t >= tt:
                E.paste_center(ov, im, 360 - 620 * (1 - _ease((t - tt) / 0.2)), y, 1.0, 0)
    return draw


def name_card(l1, l2, y, col=GOLD):
    im = _panel(620, 176, col)
    d = ImageDraw.Draw(im)
    _text(d, (310, 66), l1, 52, (255, 255, 255))
    _text(d, (310, 128), l2, 42, col)
    im = _glow(im)

    def draw(ov, lt, t):
        E.paste_center(ov, im, 360 - 680 * (1 - _ease(lt / 0.2)), y, 1.0, 0)
    return draw


def clock(t0, t1, t_end):
    """Bekleyiş: 23 dakika birkaç saniyede akar, sonda durur."""
    def draw(ov, lt, t):
        u = max(0.0, min(1.0, (t - t0) / (t1 - t0)))
        s = int(23 * 60 * (u * u * (3 - 2 * u)))
        done = t >= t1
        col = GREEN if t >= t_end else RED
        im = _panel(430, 176, col)
        _text(ImageDraw.Draw(im), (215, 88), "%02d:%02d" % (s // 60, s % 60), 128, col)
        z = 1.0 + (0.12 * max(0.0, 1 - (t - t1) / 0.25) if done else 0)
        E.paste_center(ov, _glow(im, 12), 360, 985 + 300 * (1 - _back(lt / 0.22)), z, 0)
    return draw


def verdict(t_sun):
    """Uydunun gördüğü: MISSILE -> üstü çizilir -> SUNLIGHT."""
    a, b = _panel(470, 128, RED), _panel(520, 140, GOLD)
    _text(ImageDraw.Draw(a), (235, 64), "MISSILE", 80, (255, 90, 80))
    _text(ImageDraw.Draw(b), (260, 70), "SUNLIGHT", 78, (255, 226, 120))
    a, b = _glow(a), _glow(b)

    def draw(ov, lt, t):
        im = a.copy()
        u = _ease((t - t_sun + 0.2) / 0.18)
        if u > 0:
            ImageDraw.Draw(im).line((30, 64, 30 + 410 * u, 64), fill=(255, 255, 255), width=14)
        E.paste_center(ov, im, 360, 930, 0.6 + 0.4 * _back(lt / 0.18), -3)
        if t >= t_sun:
            E.paste_center(ov, b, 360, 1068, 0.6 + 0.4 * _back((t - t_sun) / 0.18), 2)
    return draw


def _beat_starts():
    p = json.load(open(os.path.join(sys.argv[1], "plan.json")))
    out, k = [], 0
    for b in p["beats"]:
        out.append(WORDS[k][1])
        k += len(b["text"].split())
    return out


def music_env(work, points):
    """Kullanıcının müziği, bölümün duygusuna göre kısılıp açılır. Çıktı çalışma klasörüne yazılır, depoya girmez."""
    os.makedirs(work, exist_ok=True)
    out = os.path.join(work, "music_env.wav")
    ex = "%.3f" % points[-1][1]
    for (t0, g0), (t1, g1) in reversed(list(zip(points, points[1:]))):
        ex = "if(lt(t,%.3f),%.3f+(%.3f)*(t-%.3f)/%.3f,%s)" % (t1, g0, g1 - g0, t0, max(0.01, t1 - t0), ex)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-t", "60", "-i", os.path.join(PR, "music_numbers.m4a"),
                    "-af", "volume='%s':eval=frame" % ex, out], check=True)
    return out


def config(clip, work):
    st = _beat_starts()
    s = lambda i: st[i]  # noqa: E731
    END = 53.10
    t_launch, t_wait, t_23, t_nothing = at("launch"), at("wait"), at("twentythree"), at("nothing")
    t_phone, t_false = at("phone"), at("false")
    BUB = [
        (at("new") + 0.15, "first day btw \U0001f600", -3, 1040),
        (t_launch + 0.1, "I TOUCHED NOTHING \U0001f480", 3, 1090),
        (at("five") + 0.05, "we're so cooked", -3, 1090),
        (at("alarm") + 0.02, "says WHO?? \U0001f62d", 3, 1090),
        (at("medal"), "W Petrov \U0001f3c5", -3, 1090),
        (at("logbook"), "bro WHAT \U0001f480", 3, 1090),
    ]
    cuts = [t for t in st if t > 0.5]
    quiet = {st[i] for i in (17, 23, 24, 25, 32, 34)}
    ticks = [t_wait + 0.45 + 0.5 * k for k in range(9) if t_wait + 0.45 + 0.5 * k < t_nothing - 0.1]
    mus = music_env(work, [(0, 1.0), (s(17) - 0.05, 1.0), (s(17) + 0.15, 0.45), (s(18), 0.55), (s(20), 0.9), (t_wait, 0.9),
                           (t_wait + 0.35, 0.0), (s(26) - 0.1, 0.0), (s(26) + 0.1, 1.0), (s(32), 1.0), (s(32) + 0.4, 0.7), (s(33), 0.7), (s(33) + 0.3, 1.0)])
    return {
        "fps": 24, "duration": END, "speed": 1.0,
        "frames": os.path.join(clip, "frames"), "frame_fmt": os.path.join(clip, "frames", "%04d.png"), "shots": [],
        "words": os.path.join(HERE, "words.json"),
        "narration": os.path.join(clip, "audio", "final_audio.wav"),
        "music": mus, "music_start": 0.0, "music_vol": 0.22,
        "caption_y": 205, "caption_size": 62, "caption_mode": "word", "caption_case": "lower",
        "titles": [], "cutaways": [],
        "overlays": [
            {"start": s(1), "end": s(3), "draw": place_card(s(1) + 0.1, s(2) + 0.1)},
            {"start": at("stanislav"), "end": s(5), "draw": name_card("STANISLAV PETROV", "age 44", 1000)},
            {"start": t_23 - 0.05, "end": s(26), "draw": clock(t_23, t_nothing - 0.45, t_nothing)},
            {"start": s(27), "end": s(28), "draw": verdict(at("sunlight"))},
            {"start": at("name") - 0.1, "end": s(33), "draw": name_card("STANISLAV PETROV", "1939 - 2017", 1000)},
        ],
        "bubbles": [{"text": x, "start": a, "end": min([a + 1.1] + [c for c in cuts if c - a > 0.3]), "x": 360, "y": y, "tilt": tl} for a, x, tl, y in BUB],
        "hide_captions": [], "grades": [],
        "punch": [0.17, t_launch, at("two"), at("three"), at("four"), at("five"), at("real"), at("everything"), t_false, t_nothing, s(29)],
        "flash": [(0.17, 0.06), (t_launch, 0.08), (at("everything"), 0.06)],
        "shake": [(0.17, 0.35, 6), (t_launch, 0.5, 8), (at("five"), 0.4, 7), (at("fire"), 0.8, 5), (at("everything"), 0.8, 9), (at("yelled"), 0.4, 5)],
        "sfx": [(POP, a, 0.42) for a, _, _, _ in BUB]
        + [(WH[i % 3], t - 0.12, 0.24) for i, t in enumerate(cuts) if t not in quiet]
        + [(AU("siren"), 0.12, 0.13), (BOOM, 0.17, 0.4), (snd("ui_error_4"), 0.17, 0.3)]
        + [(snd("ui_drop_0"), s(1) + 0.1, 0.4), (snd("ui_drop_1"), s(2) + 0.1, 0.4), (snd("metal_heavy_1"), at("bunker"), 0.4)]
        + [(snd("ui_drop_2"), at("stanislav"), 0.4)]
        + [(AU("siren"), at("siren"), 0.24), (AU("siren_far"), s(9), 0.07), (AU("siren_far"), s(9) + 5.6, 0.06), (AU("siren_far"), s(9) + 11.2, 0.04)]
        + [(BOOM, t_launch, 0.6), (snd("ui_error_4"), t_launch, 0.4)]
        + [(snd("ui_error_%d" % k), at(w), 0.38) for k, w in enumerate(("one", "two", "three", "four", "five"))] + [(BOOM, at("five"), 0.5), (BOOM, at("real"), 0.35)]
        + [(BOOM, at("fire"), 0.55), (BOOM, at("everything"), 0.75), (WH[2], at("everything") + 0.2, 0.5)]
        + [(AU("heart"), s(15) + 0.62 * k, 0.6) for k in range(2)]
        + [(snd("ui_question_1"), at("wrong"), 0.3), (BOOM, at("five", 2), 0.35)]
        + [(AU("ring"), s(20) + 0.05, 0.16), (snd("metal_1"), at("grabs") + 0.1, 0.6), (snd("ui_scratch_1"), t_false, 0.25)]
        + [(WH[1], at("guessing"), 0.35), (snd("metal_3"), at("fiftyfifty"), 0.45)]
        + [(AU("tick"), t, 0.30) for t in ticks] + [(AU("heart"), t + 0.25, 0.75) for t in ticks[1::2]]
        + [(snd("ui_confirm_1"), t_nothing, 0.5)] + [(AU("glint"), at("sunlight"), 0.35), (AU("glint"), at("bouncing"), 0.2)]
        + [(snd("ui_confirm_2"), at("medal"), 0.4), (snd("ui_error_2"), s(29), 0.45), (snd("ui_scratch_3"), s(29), 0.35)]
        + [(snd("punch_light_1"), at("yelled"), 0.4), (snd("cloth_3"), s(31), 0.5), (snd("ui_drop_2"), at("name") - 0.1, 0.35)]
        + [(AU("siren_far"), s(33), 0.04), (snd("bird_1"), s(34), 0.35)],
    }


if __name__ == "__main__":
    clip, work, out = sys.argv[1:4]
    cfg = config(clip, work)
    if out == "preview":
        secs = [float(x) for x in sys.argv[4].split(",")]
        E.render(cfg, None, work, only=[int(s * cfg["fps"] / cfg["speed"]) for s in secs])
    else:
        E.render(cfg, out, work)
