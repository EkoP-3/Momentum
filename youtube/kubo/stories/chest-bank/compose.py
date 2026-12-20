"""Chest Bank bölümünün kurgusu (Kokoro am_liam sesi): motor karelerinin üstüne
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
POP, BOOM = os.path.join(PR, "pop.mp3"), os.path.join(PR, "boom.mp3")
BUB = [  # (start, text, tilt)
    (5.6, "even the lunch lady \U0001f480", 3),
    (12.0, "bro is a walking ATM \U0001f62d", -3),
    (20.9, "W friend \U0001f91d", 3),
    (33.6, "lil bro thinks he's a CEO \U0001f480", -3),
    (41.7, "HE HAS A NUMBER \U0001f631", 3),
    (45.6, "not the principal \U0001f62d", -3),
    (48.6, "the GOSSIP \U0001f5e3\ufe0f", 3),
    (58.4, "bro is SCARED to spend \U0001f480", -3),
    (72.8, "HE SPENT MONEY?? \U0001f631", 3),
]


PHRASES = ['In this town,', 'your bank balance is', 'printed on your chest.', 'Everyone can see it.', 'And mine said zero.', 'They called me Zero.', 'Even the lunch lady.', 'Brick had five thousand', 'dollars on his chest.', 'His dad put it', 'there.', 'Kids carried his backpack', 'just to stand next', 'to it.', 'My mom said money', "doesn't grow on trees.", 'Then she looked at', 'my chest and sighed.', 'Milo had twelve dollars.', 'He was my best', 'friend, and my only', 'investor.', "Then I saw Brick's", 'shoes.', 'White sneakers,', 'covered in mud.', 'He walked past like', 'nothing happened.', "That's when I had", 'an idea.', 'I grabbed a bucket,', 'an old toothbrush,', 'and a sign.', 'Shoe shine.', 'Five dollars.', 'First day,', 'nobody came.', 'They laughed.', 'Lil bro opened a', 'business.', 'Then Milo sat down.', 'Five dollars.', 'My chest went from', 'zero to five.', 'The whole school stopped.', 'Zero had a number.', 'The next day,', 'there was a line.', 'Muddy cleats.', 'Dirty skate shoes.', 'Even the principal.', 'Forty.', 'Ninety.', 'One hundred eighty five.', 'The gossip spread fast.', 'Zero is getting rich.', 'But Brick never came.', 'His shoes got dirtier', 'every day.', 'On Friday,', 'I figured it out.', 'Brick never bought anything.', 'Not lunch.', 'Not snacks.', 'Nothing.', 'Because if he spent', 'one dollar,', 'his number would go', 'down.', 'And everyone would see', 'it.', 'That afternoon,', 'when everyone was gone,', 'Brick sat in my', 'chair.', "He didn't say a", 'word.', 'He just held out', 'his shoe.', 'I cleaned it.', 'He paid.', 'And for the first', 'time ever,', 'his chest said four', 'thousand nine hundred ninety', 'five.', 'He looked down at', 'it.', 'Then he smiled.', 'Turns out the richest', 'kid in town had', 'never bought anything.', 'What would your chest', 'say?']


def config(clip):
    return {
        "fps": 24,
        "duration": 81.0,  # anlatım 80.0 sn; son kare 1 sn tutulur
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
        "caption_y": 340,
        "caption_size": 72,
        "caption_mode": "word",  # kelime kelime
        "caption_case": "lower",
        "caption_phrases": PHRASES,
        "titles": [
            {"text": "EVERYONE CAN SEE YOUR MONEY \U0001f4b8", "start": 0.0, "end": 3.0, "y": 200, "size": 46},
            {"text": "What would YOUR chest say? \U0001f447", "start": 78.8, "end": 81.0, "y": 220, "size": 50,
             "color": E.YELLOW},
        ],
        "bubbles": [{"text": t, "start": s, "end": s + 1.3, "x": 360, "y": 790, "tilt": tl} for s, t, tl in BUB],
        "hide_captions": [{"start": 0.0, "end": 3.0}, {"start": 78.8, "end": 81.5}],
        "grades": [],
        "punch": [4.4, 8.2, 27.4, 39.3, 41.7, 47.6, 58.4, 61.1, 65.5, 72.8, 74.8],
        "flash": [(39.3, 0.15), (72.8, 0.15)],
        "shake": [(4.4, 0.3, 4), (41.7, 0.35, 5), (72.8, 0.4, 6)],
        "sfx": [(POP, s, 0.6) for s, _, _ in BUB] + [(BOOM, 4.4, 0.35), (BOOM, 39.3, 0.35), (BOOM, 72.8, 0.4)],
    }


if __name__ == "__main__":
    clip, work, out = sys.argv[1:4]
    cfg = config(clip)
    if out == "preview":
        secs = [float(x) for x in sys.argv[4].split(",")]
        E.render(cfg, None, work, only=[int(s * cfg["fps"] / cfg["speed"]) for s in secs])
    else:
        E.render(cfg, out, work)
