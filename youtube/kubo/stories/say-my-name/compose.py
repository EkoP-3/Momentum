"""Say My Name. Motor kareleri + kelime kelime altyazı + Walter'ın sesi + müzik.

python compose.py CLIP_DIR WORK_DIR OUT.mp4
python compose.py CLIP_DIR WORK_DIR preview 0.6,3.2,13.1
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import edit_lib as E  # noqa: E402

PR = os.path.join(HERE, "..", "pet-rock", "audio")
SFX = os.environ.get("TSE_SFX", os.path.expanduser("~/town-story-engine/assets/sfx"))
POP, BOOM = os.path.join(PR, "pop.mp3"), os.path.join(PR, "boom.mp3")
WH = [os.path.join(SFX, "whoosh_%d.wav" % i) for i in range(3)]
snd = lambda n: os.path.join(SFX, n + ".wav")  # noqa: E731
WORDS = json.load(open(os.path.join(HERE, "words.json")))


def at(word, n=1):
    """n. kez geçen kelimenin başlangıç saniyesi."""
    key = lambda s: "".join(c for c in s.lower() if c.isalnum())  # noqa: E731
    return [w[1] for w in WORDS if key(w[0]) == word][n - 1]


AU = lambda n: os.path.join(HERE, "audio", n + ".wav")  # noqa: E731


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
    END = 46.3
    W0 = s(21)                                                              # "Walter!"
    BUB = [
        (0.42, "say my name?? \U0001f62d", -3, 1110),
        (at("family") - 0.05, "my plus one \U0001f480", 3, 1130),
        (at("slammed") + 0.22, "cuh \U0001f62d", -3, 1120),
    ]
    cuts = [t for t in st if t > 0.5]
    mus = music_env(work, [(0, 1.7), (s(3), 1.5), (s(6), 1.15), (s(10) - 0.05, 1.1), (s(10) + 0.25, 0.55), (at("quiet"), 0.35), (at("quiet") + 0.35, 0.0), (s(11) - 0.05, 0.0),
                           (s(11) + 0.05, 0.75), (s(12), 1.35), (s(13) - 0.05, 1.3), (s(13) + 0.1, 0.6), (s(14), 0.7), (s(14) + 0.6, 1.2), (s(15), 1.2), (s(16) - 0.05, 1.0), (s(17), 0.8), (s(18), 0.65),
                           (s(19) - 0.05, 0.6), (s(19), 1.15), (s(20) - 0.05, 1.1), (at("mail", 2), 0.8), (at("mail", 2) + 0.3, 0.1), (W0, 0.0), (W0 + 2.0, 0.0), (W0 + 2.12, 1.5), (s(22), 1.35), (s(23), 1.1), (s(23) + 1.5, 0.9), (END, 1.0)])
    kn = lambda t0, far, v, g=0.2, n=3: [(AU("knock_far" if far else "knock"), t0 + g * k, v) for k in range(n)]  # noqa: E731
    return {
        "fps": 24, "duration": END, "speed": 1.0,
        "frames": os.path.join(clip, "frames"), "frame_fmt": os.path.join(clip, "frames", "%04d.png"), "shots": [],
        "words": os.path.join(HERE, "words.json"),
        "narration": os.path.join(clip, "audio", "final_audio.wav"),
        "music": mus, "music_start": 0.0, "music_vol": 0.40, "music_fade": 0.6, "duck_ratio": 1.7,
        "caption_y": 205, "caption_y_at": [(s(1) - 0.02, s(2) - 0.03, 1120)], "caption_size": 62, "caption_mode": "word", "caption_case": "lower",
        "titles": [], "cutaways": [], "overlays": [],
        "bubbles": [{"text": x, "start": a, "end": min([a + 1.1] + [c for c in cuts if c - a > 0.3]), "x": 360, "y": y, "tilt": tl} for a, x, tl, y in BUB],
        "hide_captions": [], "grades": [],
        "punch": [at("still"), at("kubo", 1), at("kubo", 2), at("kubo", 3)],
        "flash": [(at("you"), 0.08), (W0 + 0.62, 0.10)],
        "shake": [(s(6) + 0.12, 0.55, 8), (s(6) + 1.02, 0.55, 9), (s(9) + 0.25, 0.35, 11), (W0, 0.5, 9)],
        "sfx": [(POP, a, 0.42) for a, _, _, _ in BUB] + [(WH[i % 3], t - 0.12, 0.2) for i, t in enumerate(cuts) if i + 1 not in (11, 16, 18, 21)]
        + [(AU("vanish"), 0.25, 0.35), (AU("vanish"), at("you") - 0.05, 0.75), (WH[2], at("you"), 0.35)]
        + [(snd("ui_scratch_1"), s(1) + 0.2, 0.3), (snd("ui_error_2"), at("three"), 0.25), (snd("ui_confirm_1"), at("still"), 0.28)]
        + [(snd("cloth_1"), s(3) + 0.25, 0.6), (snd("cloth_3"), at("built"), 0.6), (AU("glint"), at("built") + 0.25, 0.3)]
        + [(snd("ui_question_1"), s(4) + 0.3, 0.28), (snd("ui_error_4"), at("family"), 0.28), (snd("door_open_0"), s(5) - 0.05, 0.55)]
        + kn(s(6) + 0.12, False, 0.75) + kn(s(6) + 1.02, False, 0.8) + [(AU("wall_kubo_a"), s(6) + 0.55, 0.28), (AU("wall_kubo_a"), s(6) + 1.45, 0.28)]
        + [(snd("cloth_2"), s(7) + 0.1, 0.5), (snd("ui_question_0"), at("his", 1), 0.25), (WH[1], s(8) + 0.1, 0.5), (snd("cloth_4"), s(8) + 0.14, 0.7)]
        + [(snd("door_close_1"), s(9) + 0.23, 1.0), (BOOM, s(9) + 0.25, 0.5)]
        + [(AU("heart"), at("quiet") + 0.55, 0.75), (AU("heart"), at("quiet") + 1.1, 0.85)]
        + [(AU("vanish"), s(11) + 0.35, 0.65), (snd("step_wood_1"), s(12) + 0.1, 0.6)] + [(snd("step_carpet_%d" % (k % 5)), s(12) + 0.2 + 0.13 * k, 0.75) for k in range(5)]
        + [(AU("vanish"), s(13) + 0.1, 0.45), (AU("heart"), s(13) + 0.5, 0.7)]
        + [(BOOM, s(14) + 0.55, 0.5), (AU("angel"), s(14) + 0.6, 0.3)] + [(BOOM, at("kubo", k), 0.35) for k in (1, 2, 3)]
        + kn(s(16) + 0.2, False, 0.55) + kn(s(16) + 0.9, False, 0.5, n=1) + [(AU("w_kubo_a"), at("name", 2) + 0.42, 0.5)]
        + [(AU("angel"), s(18), 0.22), (AU("vanish"), at("gone", 2), 0.35), (AU("heart"), s(19) + 0.1, 0.8), (AU("heart"), s(19) + 0.65, 0.9), (AU("vanish"), s(19) + 0.2, 0.4)]
        + [(WH[2], s(20) + 0.95, 0.5), (AU("glint"), s(20) + 1.22, 0.55)]
        + [(BOOM, W0, 0.45), (AU("reform"), W0 + 0.62, 0.95), (AU("w_kubo_q"), W0 + 1.42, 1.0), (AU("reform"), W0 + 2.05, 0.8), (AU("angel"), W0 + 2.1, 0.45)]
        + [(snd("step_wood_%d" % k), s(22) + 0.12 + 0.24 * k, 0.5) for k in range(4)] + kn(s(22) + 1.28, False, 0.8)
        + kn(s(23) + 0.26, True, 0.95) + kn(s(23) + 1.35, False, 0.45, n=2) + [(AU("wall_goodnight"), s(23) + 1.95, 0.95)],
    }


if __name__ == "__main__":
    clip, work, out = sys.argv[1:4]
    cfg = config(clip, work)
    if out == "preview":
        secs = [float(x) for x in sys.argv[4].split(",")]
        E.render(cfg, None, work, only=[int(s * cfg["fps"] / cfg["speed"]) for s in secs])
    else:
        E.render(cfg, out, work)
