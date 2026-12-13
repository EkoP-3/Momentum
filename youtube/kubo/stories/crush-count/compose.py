"""Crush Count bölümünün kurgusu: town-story-engine karelerinin üstüne 3D altyazı,
balonlar, efektler; motorun ses+efekt miksinin altına kullanıcının müziği.

python compose.py CLIP_DIR WORK_DIR OUT.mp4            # tam video
python compose.py CLIP_DIR WORK_DIR preview 2,13,36    # sadece seçili saniyeler (jpg)

CLIP_DIR = town-story-engine/bounce/clips/crush_count (story_render --no-captions --music-db 200 ile
render edilmiş: frames/0001.png..., audio/final_audio.wav = ses + efektler, müziksiz).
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
        "duration": 57.012,  # anlatım 1.33x hızlandırıldı (saniyede ~3.7 kelime): ek hızlandırma yok
        "speed": 1.0,
        "frames": os.path.join(clip, "frames"),
        "frame_fmt": os.path.join(clip, "frames", "%04d.png"),
        "shots": [],
        "words": os.path.join(HERE, "words.json"),
        "narration": os.path.join(clip, "audio", "final_audio.wav"),
        "music": os.path.join(PR, "music_numbers.m4a"),  # kullanıcının parçası (depoya eklenmez)
        "music_start": 0.0,
        "music_vol": 0.23,
        "duck_ratio": 3,
        "caption_y": 930,
        "caption_size": 52,
        "caption_phrases": [
            "In this town,", "a number above your head", "shows how many people", "have a crush on you.",
            "Mine says zero.", "Dex has ninety-nine.", "When he walks in,", "the whole hallway sighs.",
            "Our teacher has a one.", "It's the janitor.", "They both pretend", "they don't know.",
            "Milo has three.", "All lunch ladies.", "Brick has a zero too,", "but he wears", "a hat over it.",
            "And me?", "Zero.", "Every.", "Single.", "Day.", "Brick laughed,", "\"Even the class hamster",
            "has a two, lil bro.\"", "But my grandma", "told me something.", "The number doesn't care",
            "how you look.", "It only moves", "when someone sees", "who you really are.", "Then came Friday.",
            "At lunch,", "the new kid tripped.", "His tray flew everywhere.", "Dex laughed.",
            "His number flickered.", "Ninety-eight.", "Ninety-seven.", "Everyone laughed with him.",
            "Except me.", "I knelt down", "and helped him pick up", "every single fry.", "And then",
            "I heard it.", "Ding.", "The whole cafeteria", "went quiet.", "Above my head...", "a one.",
            "Huss huss huss.", "Who was it?", "Everyone looked around.", "Then I saw Mia.",
            "She was staring", "at her tray.", "Bright red.", "And above her head,", "her number",
            "went up by one too.", "Turns out", "I wasn't the only one", "keeping a secret.",
            "Now Dex is at eighty.", "And me?", "Still a one.", "Best number in town.",
        ],
        "titles": [
            {"text": "♥ = HOW MANY HAVE A CRUSH ON YOU", "start": 0.0, "end": 3.4, "y": 200, "size": 44},
            {"text": "What would YOUR number be? 👇", "start": 55.2, "end": 57.1, "y": 220, "size": 56,
             "color": E.YELLOW},
        ],
        "bubbles": [
            # Dex koridora girerken (b02)
            {"text": "the AURA on this man 😭", "start": 6.3, "end": 8.0, "x": 360, "y": 290},
            # öğretmen + hademe (b03)
            {"text": "they think we don't know 👀", "start": 10.0, "end": 11.4, "x": 360, "y": 280, "tilt": 3},
            # Brick şapkasıyla (b05)
            {"text": "bro's hiding his number 💀", "start": 14.5, "end": 15.8, "x": 360, "y": 200},
            # Dex'in rakamı düşerken (b12)
            {"text": "fam is LOSING it 💀", "start": 32.6, "end": 34.2, "x": 360, "y": 260, "tilt": -3},
            # ding (b15)
            {"text": "WAIT WHAT 😳", "start": 40.3, "end": 41.7, "x": 380, "y": 270, "tilt": 3},
            # dedikodu (b17)
            {"text": "huss huss huss 🤫", "start": 43.4, "end": 44.7, "x": 300, "y": 260, "tilt": 4},
            {"text": "the GOSSIP in this town 🗣️", "start": 44.8, "end": 46.0, "x": 400, "y": 215, "tilt": -3},
            # ikisi birbirine bakarken (b20)
            {"text": "lil bro went from 0 to 1 💀", "start": 51.6, "end": 53.3, "x": 360, "y": 280},
        ],
        "punch": [0.2, 3.9, 15.5, 16.2, 16.6, 33.2, 39.8, 42.8, 50.4],
        "flash": [(39.8, 0.25)],
        "shake": [(29.4, 0.4, 7)],
        "sfx": [
            (os.path.join(PR, "pop.mp3"), 6.3, 0.6),
            (os.path.join(PR, "pop.mp3"), 14.5, 0.6),
            (os.path.join(PR, "boom.mp3"), 29.4, 0.45),
            (os.path.join(PR, "pop.mp3"), 32.6, 0.6),
            (os.path.join(PR, "whisper.mp3"), 43.4, 0.8),
            (os.path.join(PR, "pop.mp3"), 51.6, 0.6),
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
