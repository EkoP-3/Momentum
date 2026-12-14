"""Lie Shrink bölümünün kurgusu: town-story-engine karelerinin üstüne 3D altyazı,
balonlar, efektler; motorun ses+efekt miksinin altına kullanıcının müziği.

python compose.py CLIP_DIR WORK_DIR OUT.mp4            # tam video
python compose.py CLIP_DIR WORK_DIR preview 2,13,36    # sadece seçili saniyeler (jpg)

CLIP_DIR = town-story-engine/bounce/clips/lie_shrink (story_render --no-captions --music-db 200 ile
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
        "duration": 56.013,  # anlatım 1.31x hızlandırıldı (saniyede ~3.5 kelime): ek hızlandırma yok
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
            "In this town,", "every lie you tell", "makes you shrink.", "My best friend Milo",
            "is the size of a pencil.", "\"I did my homework.\"", "Shrink.", "\"I'm not scared of the dark.\"",
            "Shrink.", "\"Nice haircut, Mom.\"", "Shrink.", "Our teacher", "has never told a lie.",
            "She ducks", "under every door.", "And Dex?", "Most popular kid", "in school.", "Lies all day.",
            "Never shrinks.", "Kinda sus.", "My grandma says", "the truth gives back", "what lies take.",
            "Nobody believes her.", "Then the principal's", "golden trophy", "went missing.", "Dex pointed",
            "straight at me.", "\"Kubo took it.", "I saw him.\"", "He didn't shrink.", "Not even a little.",
            "The whole school", "turned around.", "\"Tell the truth, Kubo.\"", "\"I didn't take it.\"",
            "I stayed the same size.", "Nobody cared.", "Then a tiny voice", "yelled from the desk.",
            "\"Dex took it!", "It's in his locker!\"", "Milo.", "The kid who lies", "about everything.",
            "And he started growing.", "An inch.", "Then a foot.", "Dex laughed.", "\"That's a lie.\"",
            "And he dropped.", "Right out of his shoes.", "Giant platform sneakers.", "He'd been hiding it",
            "for a year.", "The trophy was", "in his locker.", "Now Milo's", "taller than me.", "And Dex?",
            "He needs a ladder", "to reach his locker.",
        ],
        "titles": [
            {"text": "EVERY LIE = YOU SHRINK", "start": 0.0, "end": 2.8, "y": 200, "size": 50},
            {"text": "Which kid would YOU be? 👇", "start": 54.2, "end": 56.1, "y": 220, "size": 56,
             "color": E.YELLOW},
        ],
        "bubbles": [
            # kalem boyundaki Milo (b01)
            {"text": "lil bro is LITERALLY lil 💀", "start": 3.6, "end": 5.0, "x": 360, "y": 260},
            # yalanlar dizisi (b03-b04)
            {"text": "cuh is shrinking in real time 😭", "start": 7.9, "end": 9.4, "x": 360, "y": 250, "tilt": 3},
            # Dex suçluyor (b11)
            {"text": "no way bro just lied 🤥", "start": 27.0, "end": 28.4, "x": 360, "y": 260, "tilt": -3},
            # herkes döndü (b12)
            {"text": "the GOSSIP in this town 🗣️", "start": 29.4, "end": 30.7, "x": 380, "y": 230, "tilt": 3},
            # ayakkabılardan düştü (b20)
            {"text": "bro was on STILTS 💀", "start": 47.7, "end": 49.3, "x": 360, "y": 260},
        ],
        "punch": [2.2, 5.9, 7.8, 9.5, 18.0, 25.7, 37.1, 43.3, 45.8],
        "flash": [(45.8, 0.2)],
        "shake": [(45.9, 0.4, 7)],
        "sfx": [
            (os.path.join(PR, "pop.mp3"), 3.6, 0.6),
            (os.path.join(PR, "pop.mp3"), 7.9, 0.6),
            (os.path.join(PR, "pop.mp3"), 27.0, 0.6),
            (os.path.join(PR, "pop.mp3"), 29.4, 0.6),
            (os.path.join(PR, "boom.mp3"), 45.8, 0.45),
            (os.path.join(PR, "pop.mp3"), 47.7, 0.6),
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
