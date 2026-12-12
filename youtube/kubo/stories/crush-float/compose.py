"""Crush-float bölümünün kurgusu: town-story-engine karelerinin üstüne 3D altyazı,
balonlar, efektler; motorun ses+efekt miksinin altına kullanıcının müziği.

python compose.py CLIP_DIR WORK_DIR OUT.mp4            # tam video
python compose.py CLIP_DIR WORK_DIR preview 2,13,36    # sadece seçili saniyeler (jpg)

CLIP_DIR = town-story-engine/bounce/clips/crush_float (story_render --no-captions --music-db 200 ile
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
        "duration": 43.333,  # anlatım zaten hızlı (saniyede ~4 kelime): ek hızlandırma yok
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
            "In this town,", "when your crush says your name,", "you float.", "I've never left the floor.",
            "Dex floats to class", "every morning.", "Our teacher got stuck", "on the ceiling", "for a week.",
            "And me?", "Feet on the ground.", "Every.", "Single.", "Day.",
            "My best friend Milo says", "it's because Mia", "doesn't know my name.", "She calls me",
            "\"hoodie kid.\"", "But there's one rule", "nobody talks about.", "If she says it twice,",
            "you come back down.", "Then came the fire drill.", "Everyone lined up outside.",
            "Dex was showing off,", "floating above the flagpole.", "Then the wind took him.", "Higher.",
            "And higher.", "His crush was home sick.", "Nobody could bring him down.", "So I ran to Mia",
            "and told her my name.", "\"Kubo,\" she said.", "And for the first time...",
            "my feet left the ground.", "I flew up,", "grabbed Dex by the hoodie,", "and Mia yelled it again.",
            "\"KUBO!\"", "We dropped right", "into the bushes.", "Now Dex calls me", "\"lil bro.\"",
            "And Mia?", "She hasn't stopped", "saying my name.", "I haven't touched", "the floor since.",
        ],
        "titles": [
            {"text": "CRUSH SAYS YOUR NAME = YOU FLOAT 🎈", "start": 0.0, "end": 2.8, "y": 200, "size": 46},
            {"text": "Who makes YOU float? 👇", "start": 40.0, "end": 43.4, "y": 220, "size": 58,
             "color": E.YELLOW},
        ],
        "bubbles": [
            # Milo, Mia'yı gösterirken (b05)
            {"text": "the GOSSIP in this town 🗣️", "start": 11.5, "end": 13.2, "x": 360, "y": 300},
            # gizli kural (b06)
            {"text": "huss huss huss 🤫", "start": 14.6, "end": 16.2, "x": 300, "y": 260, "tilt": 4},
            # rüzgâr Dex'i götürüyor (b10)
            {"text": "fam he's GONE 🎈", "start": 24.3, "end": 25.5, "x": 380, "y": 300, "tilt": -3},
            # Mia "Kubo" deyince, Kubo havalanırken (b13-b14)
            {"text": "bro got the crush stare 💀", "start": 30.3, "end": 32.4, "x": 360, "y": 290},
        ],
        "punch": [1.95, 32.0, 36.26, 37.9],
        "flash": [(36.26, 0.3)],
        "shake": [(37.9, 0.5, 8)],
        "sfx": [
            (os.path.join(PR, "pop.mp3"), 11.5, 0.6),
            (os.path.join(PR, "whisper.mp3"), 14.6, 0.8),
            (os.path.join(PR, "pop.mp3"), 24.3, 0.6),
            (os.path.join(PR, "pop.mp3"), 30.3, 0.6),
            (os.path.join(PR, "boom.mp3"), 36.26, 0.5),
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
