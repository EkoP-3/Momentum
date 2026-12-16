"""Secret Count bölümünün kurgusu (Kokoro am_liam sesi): motor karelerinin üstüne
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
        "duration": 43.6,  # anlatım 42.6 sn; son kare 1 sn tutulur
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
            "In this town,", "a number above your head", "shows how many secrets", "you're keeping.",
            "Most kids", "have two or three.", "Dex has forty-seven.", "Nobody asks.", "And me?", "Zero.",
            "They call me", "Mr. Zero.", "The most boring", "kid alive.", "Principal Moore", "has had a one",
            "for ten years.", "It never changes.", "Then on Monday,", "the championship trophy", "vanished.",
            "Everyone looked", "at Dex.", "Forty-seven secrets?", "Case closed.", "But I've been",
            "staring at numbers", "my whole life.", "And the principal's", "one...", "was a two.",
            "I raised my hand.", "\"Sir?", "What's your", "second secret?\"", "The whole cafeteria",
            "went silent.", "He sighed,", "and pulled the trophy", "out of his bag.", "In three pieces.",
            "He dropped it", "while polishing it", "for picture day.", "Dex got an apology.", "And free pizza",
            "for a week.", "And me?", "The principal told me", "his first secret.", "So now", "I'm Mr. One.",
            "And no.", "I'm not telling.",
        ],
        "titles": [
            {"text": "SECRETS = NUMBERS 🤫", "start": 0.0, "end": 3.0, "y": 200, "size": 50},
            {"text": "What would YOUR number be? 👇", "start": 41.9, "end": 43.7, "y": 220, "size": 54,
             "color": E.YELLOW},
        ],
        "bubbles": [
            {"text": "47?? lil bro is a VAULT 💀", "start": 6.4, "end": 7.6, "x": 360, "y": 790, "tilt": 3},
            {"text": "case closed fr 🗣️", "start": 19.2, "end": 20.2, "x": 380, "y": 230, "tilt": -3},
            {"text": "WAIT. it was a two 😭", "start": 23.7, "end": 24.9, "x": 360, "y": 790},
            {"text": "not principal Moore 😭", "start": 31.4, "end": 32.6, "x": 360, "y": 250, "tilt": 3},
        ],
        "hide_captions": [],
        "grades": [],
        "punch": [5.8, 7.8, 16.0, 23.6, 26.2, 31.2, 40.6, 41.9],
        "flash": [(23.6, 0.15)],
        "shake": [(16.0, 0.3, 5), (31.2, 0.4, 6)],
        "sfx": [
            (os.path.join(PR, "pop.mp3"), 6.4, 0.6),
            (os.path.join(PR, "boom.mp3"), 23.6, 0.4),
            (os.path.join(PR, "pop.mp3"), 23.7, 0.5),
            (os.path.join(PR, "boom.mp3"), 31.2, 0.35),
            (os.path.join(PR, "pop.mp3"), 40.6, 0.6),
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
