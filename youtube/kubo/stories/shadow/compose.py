"""Gölge bölümünün kurgusu: town-story-engine karelerinin üstüne 3D altyazı,
balonlar, efektler; motorun ses+efekt miksinin altına kullanıcının müziği.

python compose.py CLIP_DIR WORK_DIR OUT.mp4            # tam video
python compose.py CLIP_DIR WORK_DIR preview 2,13,36    # sadece seçili saniyeler (jpg)

CLIP_DIR = town-story-engine/bounce/clips/shadow (story_render --no-captions --music-db 200 ile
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
        "duration": 59.516,  # anlatım 1.38x hızlandırıldı (saniyede ~3.7 kelime): ek hızlandırma yok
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
        # 46-48.3 sn: gölgeler yerde boğuşuyor, altyazı onları kapatmasın diye yukarıda
        "caption_y_at": [(46.0, 48.4, 470)],
        "caption_size": 52,
        "caption_phrases": [
            "In this town,", "your shadow does", "whatever you secretly want.", "Mine has never moved.",
            "Our teacher's shadow", "sleeps through every class.", "Milo's shadow runs", "to the cafeteria",
            "at nine A.M.", "Mia's shadow keeps", "drawing hearts around Dex.", "The lunch lady's shadow",
            "eats everyone's fries.", "And Brick?", "His shadow shoves people.", "Every.", "Single.", "Day.",
            "Me?", "My shadow just stands there.", "Milo says", "it means I'm boring.", "Brick says",
            "it means I'm scared.", "\"Even your shadow's", "scared of me, lil bro.\"", "But my grandma told me",
            "a shadow that never moves", "is saving itself", "for something it really wants.",
            "Then came Friday.", "Brick's shadow got bored", "of shoving kids.", "So it started",
            "shoving everything.", "Lockers.", "Lunch trays.", "The principal.", "Teachers tried to grab it,",
            "but you can't", "grab a shadow.", "Brick yelled,", "\"Stop!\"", "But you can't stop",
            "what you secretly want.", "Then it went for Milo.", "Huge.", "Dark.", "Right over him.",
            "And for the first time", "in my life...", "my shadow moved.", "It ran faster than me.",
            "It jumped on Brick's shadow", "and pinned it", "to the floor.", "Brick's shadow kicked.",
            "It twisted.", "Mine didn't let go.", "The whole school", "went quiet.", "Turns out",
            "I did want something.", "I wanted my", "best friend safe.", "Now Brick's shadow",
            "follows mine around", "like a lil bro.", "And Milo's shadow?", "Still at the cafeteria.",
        ],
        "titles": [
            {"text": "YOUR SHADOW = YOUR SECRET WISH 🌑", "start": 0.0, "end": 2.8, "y": 200, "size": 46},
            {"text": "What would YOUR shadow do? 👇", "start": 57.7, "end": 59.6, "y": 220, "size": 56,
             "color": E.YELLOW},
        ],
        "bubbles": [
            # Milo'nun gölgesi kantine koşarken (b03)
            {"text": "the shadow is NOT shadowing 😭", "start": 7.0, "end": 8.8, "x": 360, "y": 300},
            # Mia'nın gölgesi Dex'e kalp çizerken (b04)
            {"text": "huss huss huss 🤫", "start": 9.2, "end": 10.9, "x": 300, "y": 260, "tilt": 4},
            # Brick'in gölgesi itip kakarken (b06)
            {"text": "bro's shadow got more aura than him 💀", "start": 13.4, "end": 15.0, "x": 360, "y": 290},
            # Kubo'nun gölgesi ilk kez ayağa kalkınca (b19)
            {"text": "+1000 AURA 🔥", "start": 44.1, "end": 45.8, "x": 380, "y": 300, "tilt": -3},
        ],
        "punch": [0.2, 15.1, 15.6, 16.2, 40.4, 44.0, 47.2],
        "flash": [(44.0, 0.3)],
        "shake": [(40.4, 0.5, 8), (47.2, 0.5, 8)],
        "sfx": [
            (os.path.join(PR, "pop.mp3"), 7.0, 0.6),
            (os.path.join(PR, "whisper.mp3"), 9.2, 0.8),
            (os.path.join(PR, "pop.mp3"), 13.4, 0.6),
            (os.path.join(PR, "boom.mp3"), 40.4, 0.5),
            (os.path.join(PR, "pop.mp3"), 44.1, 0.6),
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
