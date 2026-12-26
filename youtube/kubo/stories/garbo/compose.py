"""The Spy Who Didn't Exist (Agent Garbo). Motor kareleri + kelime kelime altyazı + daktilo notları + müzik.

python compose.py CLIP_DIR WORK_DIR OUT.mp4
python compose.py CLIP_DIR WORK_DIR preview 0.6,3.2,13.1
"""
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import edit_lib as E  # noqa: E402

W, H = E.W, E.H
PR = os.path.join(HERE, "..", "pet-rock", "audio")
SFX = os.environ.get("TSE_SFX", os.path.expanduser("~/town-story-engine/assets/sfx"))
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


TYPE = os.path.join(HERE, "fonts", "SpecialElite-Regular.ttf")
PAPER, INK = (252, 244, 224), (206, 34, 30)
CPS = 17                                                                    # daktilo hızı (harf/sn)


def _tf(size):
    return ImageFont.truetype(TYPE, size)


def typed(lines, x=56, y=1010, size=54, col=PAPER, cps=CPS):
    """Kutusuz daktilo notu: soldan harf harf yazılır, yumuşak gölgeyle sahnenin içinde durur. lines: [(yazı, boy çarpanı)]"""
    fonts = [_tf(int(size * k)) for _, k in lines]
    total = sum(len(l) for l, _ in lines)

    def draw(ov, lt, t):
        n = int(lt * cps) + 1
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        yy, k = y, n
        for (l, m), f in zip(lines, fonts):
            part = l[:max(0, k)]
            if part or k == 0:
                d.text((x, yy), part, font=f, fill=col + (255,), anchor="ls", stroke_width=1, stroke_fill=col + (255,))
            if 0 <= k <= len(l) and (n <= total or int(t * 3) % 2 == 0):    # imleç
                cx = x + d.textlength(part, font=f) + 5
                d.rectangle((cx, yy + 3, cx + size * 0.42, yy + 7), fill=col + (230,))
            k -= len(l)
            yy += int(size * m * 0.35 + size * 1.0)
        a = lay.getchannel("A")
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for r, g in ((9, 1.5), (2, 0.9)):
            m2 = a.filter(ImageFilter.GaussianBlur(r)).point(lambda v, g=g: min(215, int(v * g)))
            sh.alpha_composite(Image.merge("RGBA", (*[Image.new("L", (W, H), c) for c in (12, 10, 14)], m2)))
        sh.alpha_composite(lay, (0, 0))
        ov.alpha_composite(sh)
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
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-t", "50", "-i", os.path.join(PR, "music_numbers.m4a"),
                    "-af", "volume='%s':eval=frame" % ex, out], check=True)
    return out


def config(clip, work):
    st = _beat_starts()
    s = lambda i: st[i]  # noqa: E731
    END = 46.6
    HIT = s(17) + 0.52                                                      # damga
    SHUT = s(28) + 1.98                                                     # kitap kapanır
    dom = s(12) + 0.12                                                      # domino
    BUB = [
        (at("guide") - 0.1, "W research \U0001f62d", 3, 1100),
        (at("report") + 0.12, "cuh I'm COOKED \U0001f480", -3, 1110),
        (at("widow", 2) + 0.05, "who is she \U0001f480", 3, 1110),
    ]
    cuts = [t for t in st if t > 0.5]
    cut = lambda i: round(s(i) * 24) / 24 - 0.02  # noqa: E731
    mus = music_env(work, [(0, 1.7), (s(3), 1.5), (s(5), 1.0), (s(16) - 0.1, 1.0), (at("know"), 0.45), (s(17) + 0.1, 0.25), (HIT - 0.05, 0.2), (HIT, 0.0), (s(18) - 0.05, 0.0),
                           (s(18) + 0.04, 1.15), (s(20) - 0.05, 1.0), (at("have"), 0.7), (s(21) - 0.05, 0.7), (s(21), 1.4), (s(22), 1.0), (s(25), 1.15), (s(27) - 0.05, 1.1), (s(27) + 0.2, 0.6), (s(28), 1.0), (SHUT, 1.2), (END, 1.2)])
    tick = lambda t0, m, v: [(AU("key"), t0 + k / v, 0.3 if k % 3 else 0.38) for k in range(m)]  # noqa: E731
    return {
        "fps": 24, "duration": END, "speed": 1.0,
        "frames": os.path.join(clip, "frames"), "frame_fmt": os.path.join(clip, "frames", "%04d.png"), "shots": [],
        "words": os.path.join(HERE, "words.json"),
        "narration": os.path.join(clip, "audio", "final_audio.wav"),
        "music": mus, "music_start": 0.0, "music_vol": 0.40, "music_fade": 0.02, "duck_ratio": 1.7,
        "caption_y": 205, "caption_y_at": [(at("newspaper") - 0.02, cut(19) + 0.03, 1185)], "caption_size": 62, "caption_mode": "word", "caption_case": "lower",
        "titles": [], "cutaways": [],
        "overlays": [
            {"start": s(3) + 0.1, "end": cut(4), "draw": typed([("a true story", 1)], y=1150, cps=26)},
            {"start": at("lisbon") - 0.05, "end": cut(10), "draw": typed([("Lisbon, 1941", 1)], y=1150, cps=30)},
            {"start": s(21) + 0.04, "end": cut(22), "draw": typed([("June 1944", 1)], y=1150, cps=26)},
        ],
        "bubbles": [{"text": x, "start": a, "end": min([a + 1.1] + [c for c in cuts if c - a > 0.3]), "x": 360, "y": y, "tilt": tl} for a, x, tl, y in BUB],
        "hide_captions": [], "grades": [],
        "punch": [at("dont", 1), at("fake"), at("dday"), at("medal", 1), at("medal", 2)],
        "flash": [(at("dont", 1), 0.10), (HIT, 0.08)],
        "shake": [(0.1, 0.5, 5), (HIT, 0.5, 13), (s(21), 0.9, 5), (SHUT, 0.3, 8)],
        "sfx": [(POP, a, 0.42) for a, _, _, _ in BUB] + tick(s(3) + 0.1, 12, 26) + tick(at("lisbon") - 0.05, 12, 30) + tick(s(21) + 0.04, 9, 26)
        + [(WH[i % 3], t - 0.12, 0.22) for i, t in enumerate(cuts) if i + 1 not in (17, 18)]
        + [(snd("step_concrete_%d" % (k % 5)), 0.08 + 0.17 * k, 0.6) for k in range(5)] + [(snd("ui_scratch_2"), 0.95, 0.3)]
        + [(snd("ui_question_1"), s(1), 0.3), (snd("ui_glitch_1"), at("dont", 1), 0.35), (AU("page"), at("dont", 1), 0.7), (BOOM, at("dont", 1), 0.35)]
        + [(WH[1], s(3) + 0.25, 0.35), (snd("wood_knock_1"), s(4) + 0.05, 0.6), (AU("page"), s(4) + 0.2, 0.6)]
        + [(snd("ui_confirm_1"), at("wanted", 1), 0.25), (snd("ui_error_2"), at("ignored"), 0.35), (snd("cloth_1"), s(7) + 0.25, 0.7), (AU("glint"), at("instead"), 0.3)]
        + [(WH[2], s(9) + 0.1, 0.5), (snd("bird_1"), at("lisbon"), 0.3), (AU("page"), at("tourist"), 0.6)]
        + [(snd("ui_pop_%d" % (k % 6)), s(11) + 0.40 + 0.07 * k, 0.32) for k in range(13)]
        + [(AU("card"), dom + 0.045 * k, 0.55 - 0.015 * k) for k in range(12)] + [(AU("heart"), at("wanted", 2), 0.7), (AU("heart"), at("alive"), 0.7)]
        + [(AU("horn"), at("huge") - 0.1, 0.42), (AU("horn"), s(15) + 0.2, 0.22), (snd("ui_error_4"), at("report"), 0.3)]
        + [(AU("heart"), at("stayed"), 0.8), (AU("heart"), at("theyd"), 0.9), (AU("heart"), at("know") + 0.35, 0.95)]
        + [(AU("fall"), HIT - 0.70, 0.6), (AU("stamp"), HIT, 1.0), (BOOM, HIT, 0.6), (WH[0], HIT + 0.36, 0.3)]
        + [(WH[2], s(18), 0.45), (snd("wood_knock_2"), s(18) + 0.45, 0.6), (AU("page"), s(18) + 0.45, 0.7), (WH[0], at("in", 3), 0.3)]
        + [(snd("cloth_3"), s(19) + 0.2, 0.6), (AU("glint"), at("pension"), 0.3), (AU("angel"), s(20), 0.35), (snd("ui_question_0"), at("have"), 0.3)]
        + [(AU("horn"), s(21), 0.35), (AU("plane"), s(21), 0.55), (AU("plane"), s(21) + 0.5, 0.4), (BOOM, at("dday"), 0.5), (AU("morse"), s(22), 0.32)]
        + [(snd("wood_knock_1"), s(23) + 0.3, 0.5), (snd("ui_error_3"), at("trick"), 0.35), (AU("stamp"), at("trick"), 0.45), (BOOM, at("somewhere"), 0.4), (snd("wood_knock_3"), at("somewhere"), 0.6)]
        + [(snd("metal_%d" % k), s(24) + 0.15 + 0.25 * k, 0.25) for k in range(4)]
        + [(snd("metal_heavy_1"), s(25) + 0.71, 0.45), (AU("glint"), s(25) + 0.71, 0.5), (snd("metal_heavy_2"), s(26) + 0.71, 0.45), (AU("glint"), s(26) + 0.71, 0.55)]
        + [(AU("angel"), s(27), 0.28), (snd("bird_2"), at("funeral"), 0.25), (WH[2], SHUT - 0.3, 0.45), (AU("stamp"), SHUT, 0.8), (snd("wood_knock_2"), SHUT, 0.7), (AU("page"), SHUT - 0.05, 0.6)],
    }


if __name__ == "__main__":
    clip, work, out = sys.argv[1:4]
    cfg = config(clip, work)
    if out == "preview":
        secs = [float(x) for x in sys.argv[4].split(",")]
        E.render(cfg, None, work, only=[int(s * cfg["fps"] / cfg["speed"]) for s in secs])
    else:
        E.render(cfg, out, work)
