"""Think Zero bölümünün kurgusu (Kokoro am_liam sesi): motor karelerinin üstüne
altyazı, balonlar, vurgu efektleri; altına kullanıcının müziği.

python compose.py CLIP_DIR WORK_DIR OUT.mp4            # tam video
python compose.py CLIP_DIR WORK_DIR preview 2,13,36    # seçili saniyeler (jpg)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import edit_lib as E  # noqa: E402

PR = os.path.join(HERE, "..", "pet-rock", "audio")


def config(clip):
    return {
        "fps": 24,
        "duration": 80.1,  # anlatım 79.1 sn; son kare 1 sn tutulur
        "speed": 1.0,
        "frames": os.path.join(clip, "frames"),
        "frame_fmt": os.path.join(clip, "frames", "%04d.png"),
        "shots": [],
        "words": os.path.join(HERE, "words.json"),
        "narration": os.path.join(clip, "audio", "final_audio.wav"),
        "music": os.path.join(PR, "music_numbers.m4a"),  # kullanıcının parçası (depoya eklenmez)
        "music_start": 0.0,
        "music_vol": 0.22,
        "duck_ratio": 3,
        "caption_y": 930,
        "caption_size": 52,
        "caption_phrases": [
            "In this town,", "the number above your head", "shows how many people", "are thinking about you.",
            "Right now.", "Most kids sit around", "three or four.", "Moms hit fifty", "on report card day.",
            "And me?", "Zero.", "Every single day.", "They call me Zero.", "Lil bro is", "literally forgettable.",
            "Except my best friend", "Milo.", "He always has a one.", "That one's me.", "I think about Milo", "a lot.",
            "He keeps forgetting", "his lunch.", "Then there's Dex.", "Three hundred.", "Every day.",
            "He has a fan club", "whose only job", "is thinking about him.", "They have shirts.", "And a group chat.",
            "This year,", "Dex ran for", "class president.", "The rule was simple.", "Highest number wins.",
            "Nobody ran against him.", "Nobody ever does.", "Then he walked past Milo", "and laughed.",
            "\"A one?", "That's pathetic, cuh.\"", "Milo's one", "started shaking.", "So I signed up.",
            "The whole school", "lost it.", "\"Zero for president?\"", "Huss huss huss.", "Election day.",
            "Dex went first.", "He waved.", "His fan club screamed.", "Three hundred.", "Three fifty.",
            "Four hundred.", "\"Beat that, Zero.\"", "Then it was my turn.", "I walked up", "to the mic.", "Zero.",
            "Dead silence.", "I leaned in", "and said one sentence.", "\"Whatever you do...", "do not",
            "think about me.\"", "Zero.", "Ten.", "Two hundred.", "Six hundred.", "Nine hundred", "ninety-nine.",
            "Turns out", "you can't not think", "about someone.", "Even his fan club", "was thinking about me.",
            "Dex dropped", "to twelve.", "I won.", "Now I'm the most", "thought-about kid", "in town.",
            "It's exhausting.", "People think about me", "in the shower.", "And Dex?", "He's a one now.",
            "That one's me.", "Lil bro keeps forgetting", "his lunch too.",
        ],
        "titles": [
            {"text": "THOUGHTS = NUMBERS \u2601\ufe0f", "start": 0.0, "end": 3.0, "y": 200, "size": 50},
            {"text": "Who's thinking about YOU? \U0001f447", "start": 78.9, "end": 80.2, "y": 220, "size": 54,
             "color": E.YELLOW},
        ],
        "bubbles": [
            {"text": "lil bro is NOT on anyone's mind \U0001f480", "start": 13.1, "end": 14.4, "x": 360, "y": 790, "tilt": 3},
            {"text": "a group chat?? \U0001f62d", "start": 26.6, "end": 27.6, "x": 360, "y": 250, "tilt": -3},
            {"text": "the GOSSIP in this school \U0001f5e3\ufe0f", "start": 43.0, "end": 44.4, "x": 380, "y": 250, "tilt": -3},
            {"text": "bro used reverse psychology \U0001f62d", "start": 62.0, "end": 63.6, "x": 360, "y": 790},
            {"text": "fam it's a ONE \U0001f480", "start": 75.3, "end": 76.6, "x": 360, "y": 790, "tilt": 3},
        ],
        "hide_captions": [],
        "grades": [],
        "punch": [9.1, 21.0, 36.0, 40.1, 49.0, 53.9, 59.0, 61.9, 68.0, 68.8, 75.1],
        "flash": [(61.9, 0.18)],
        "shake": [(38.2, 0.5, 4), (61.9, 0.4, 7), (68.0, 0.3, 5)],
        "sfx": [
            (os.path.join(PR, "pop.mp3"), 13.1, 0.6),
            (os.path.join(PR, "pop.mp3"), 26.6, 0.6),
            (os.path.join(PR, "pop.mp3"), 43.0, 0.6),
            (os.path.join(PR, "boom.mp3"), 61.9, 0.45),
            (os.path.join(PR, "pop.mp3"), 62.0, 0.5),
            (os.path.join(PR, "boom.mp3"), 68.0, 0.35),
            (os.path.join(PR, "pop.mp3"), 75.3, 0.6),
        ],
    }


if __name__ == "__main__":
    clip, work, out = sys.argv[1:4]
    cfg = config(clip)
    if out == "preview":
        secs = [float(x) for x in sys.argv[4].split(",")]
        E.render(cfg, None, work, only=[int(s * cfg["fps"] / cfg["speed"]) for s in secs])
    else:
        E.render(cfg, out, work)
