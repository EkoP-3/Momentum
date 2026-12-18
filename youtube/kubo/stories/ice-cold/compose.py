"""Ice Cold bölümünün kurgusu (Kokoro am_liam sesi): motor karelerinin üstüne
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
        "duration": 92.4,  # anlatım 91.4 sn; son kare 1 sn tutulur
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
            "In this town,", "nobody gives you money.", "Not even your mom.", "My headphones broke.",
            "Only the left side works.", "New ones cost", "a hundred and twenty dollars.", "My wallet?", "Two dollars.",
            "Mom said,", "\"Want them?", "Earn them.\"", "So I tried", "mowing lawns.", "Dex already had",
            "every lawn on the street.", "He has a crew.", "Lil bro is twelve", "and has employees.", "I tried",
            "selling cookies.", "Mom said the oven", "is not a business.", "Then on Saturday,", "at the park,",
            "I saw it.", "Soccer practice.", "Thirty kids.", "Ninety degrees.", "And the water fountain?", "Broken.",
            "Again.", "Everyone was", "dying of thirst.", "Nobody was", "selling anything.", "So I called Milo.",
            "We took my mom's", "old kiddie pool,", "filled it with ice,", "and dumped in", "every water bottle",
            "in the house.", "One dollar each.", "We sold out", "in twenty minutes.", "Forty dollars.", "Fifty-fifty.",
            "Because Milo", "carried the ice.", "Next Saturday,", "we brought", "three times more.", "Then Dex",
            "showed up.", "He set up", "right next to us.", "Bigger table.", "Fancy sign.", "Fifty cents", "a bottle.",
            "Bro undercut us.", "Huss huss huss.", "Half our customers", "walked over.", "Milo was panicking.",
            "\"Should we", "drop the price?\"", "I said no.", "I looked at", "Dex's table.", "No ice.", "His water",
            "had been sitting", "in the sun", "for two hours.", "Bro was selling", "hot water, cuh.", "Ours was",
            "ice cold.", "Kids were holding", "our bottles", "against their faces.", "By halftime,",
            "everybody came back.", "Even his crew.", "We made", "a hundred and ninety", "dollars that day.",
            "That's when", "I learned something.", "People don't pay", "for water.", "They pay", "for cold.",
            "One week later,", "I had my", "new headphones.", "Both sides work.", "Milo bought", "his mom flowers.",
            "And Dex?", "He came to our stand", "at the end.", "He bought", "a bag of ice.", "Two dollars.",
        ],
        "titles": [
            {"text": "HOW I MADE $190 \U0001f4b8", "start": 0.0, "end": 3.0, "y": 200, "size": 50},
            {"text": "What would YOU sell? \U0001f447", "start": 90.6, "end": 92.4, "y": 220, "size": 54,
             "color": E.YELLOW},
        ],
        "bubbles": [
            {"text": "lil bro is BROKE \U0001f480", "start": 8.7, "end": 9.8, "x": 360, "y": 790, "tilt": 3},
            {"text": "a CEO at 12?? \U0001f62d", "start": 17.2, "end": 18.4, "x": 360, "y": 790, "tilt": -3},
            {"text": "W business idea \U0001f9ca", "start": 36.5, "end": 37.8, "x": 360, "y": 790, "tilt": 3},
            {"text": "bro is a SNAKE \U0001f40d", "start": 54.6, "end": 55.9, "x": 360, "y": 790, "tilt": -3},
            {"text": "bro sold TEA without the tea \U0001f480", "start": 67.6, "end": 69.0, "x": 360, "y": 790},
            {"text": "the comeback is real \U0001f525", "start": 73.5, "end": 74.9, "x": 360, "y": 790, "tilt": 3},
            {"text": "fam he paid US \U0001f62d", "start": 89.0, "end": 90.4, "x": 360, "y": 790, "tilt": -3},
        ],
        "hide_captions": [],
        "grades": [],
        "punch": [8.7, 13.4, 24.5, 28.2, 39.1, 42.4, 48.3, 52.9, 61.4, 63.3, 67.7, 73.5, 75.9, 81.0, 90.4],
        "flash": [(63.3, 0.15), (90.4, 0.15)],
        "shake": [(28.2, 0.3, 4), (63.3, 0.4, 6), (75.9, 0.4, 5)],
        "sfx": [
            (os.path.join(PR, "pop.mp3"), 8.7, 0.6),
            (os.path.join(PR, "pop.mp3"), 17.2, 0.6),
            (os.path.join(PR, "pop.mp3"), 36.5, 0.6),
            (os.path.join(PR, "pop.mp3"), 54.6, 0.6),
            (os.path.join(PR, "boom.mp3"), 63.3, 0.4),
            (os.path.join(PR, "pop.mp3"), 67.6, 0.6),
            (os.path.join(PR, "pop.mp3"), 73.5, 0.6),
            (os.path.join(PR, "boom.mp3"), 75.9, 0.35),
            (os.path.join(PR, "pop.mp3"), 89.0, 0.6),
            (os.path.join(PR, "boom.mp3"), 90.4, 0.35),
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
