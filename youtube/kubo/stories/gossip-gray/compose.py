"""Gossip Gray bölümünün kurgusu: town-story-engine karelerinin üstüne 3D altyazı,
balonlar, sepya geri dönüş, yağmur; motorun ses+efekt miksinin altına kullanıcının müziği.

python compose.py CLIP_DIR WORK_DIR OUT.mp4            # tam video
python compose.py CLIP_DIR WORK_DIR preview 2,13,36    # sadece seçili saniyeler (jpg)

CLIP_DIR = town-story-engine/bounce/clips/gossip_gray (story_render --no-captions --music-db 200 ile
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
        "duration": 93.4,  # anlatım 92.0 sn; son kare ("my eyebrow was gray") 1.4 sn tutulur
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
            "In this town,", "every time someone", "talks behind your back,", "a piece of your hair",
            "turns gray.", "And I'm the only kid", "who's bald.", "So nobody knows", "what people say about me.",
            "Not even me.", "Everyone else?", "Walking receipts.", "Ben forgot", "his mom's birthday.",
            "One gray strip.", "By lunch.", "Holly cheated", "at dodgeball.", "Half gray.", "The whole team knew.",
            "Teachers check your hair", "before they trust you.", "Parents check it", "before you date their kid.",
            "And then there's Dex.", "Most popular kid", "in school.", "Perfect black hair.", "Not one gray strand.",
            "Ever.", "Everybody said", "he was the nicest", "kid alive.", "My best friend Milo", "didn't buy it.",
            "\"Nobody's that clean,", "cuh. Nobody.\"", "Then a new girl", "showed up.", "Nora.", "Her hair was",
            "completely gray.", "Every strand.", "The whole school", "went quiet.", "Then the whispers", "started.",
            "Huss huss huss.", "\"What did she do?\"", "\"She must be", "the worst person ever.\"", "Dex said it",
            "loudest.", "\"Stay away from her.", "Gray girl's trouble.\"", "So everyone did.", "Except me.",
            "Because I know", "what it's like", "when nobody can read you.", "She sat alone", "at lunch every day.",
            "So I sat with her.", "\"Why is your hair gray?\"", "She shrugged.", "\"My old school", "talked about me",
            "a lot.\"", "\"Why?\"", "\"Because I told", "the truth", "about someone.\"", "\"Who?\"", "She looked",
            "across the cafeteria.", "At Dex.", "Turns out Dex", "went to her old school.", "Until he got",
            "kicked out.", "That's when I", "noticed something.", "Dex never", "went swimming.", "Never took off",
            "his hat in the rain.", "And his hair", "didn't move.", "At all.", "So at lunch,", "Milo plugged in",
            "the biggest fan", "in the school.", "Dex's hair flew", "right off his head.", "A wig.", "Underneath?",
            "Gray.", "Every single strand.", "Grayer than Nora.", "The cafeteria", "went dead silent.",
            "Then the whole school", "did what it does best.", "Huss huss huss.", "Dex ran out.", "Nora got",
            "a hundred apologies.", "And me?", "Still bald.", "Still unreadable.", "Which was fine.",
            "Until this morning...", "when I looked", "in the mirror...", "and my eyebrow", "was gray.",
        ],
        "titles": [
            {"text": "GOSSIP = GRAY HAIR", "start": 0.0, "end": 3.0, "y": 200, "size": 50},
            {"text": "Would YOUR hair be gray? 👇", "start": 91.9, "end": 93.5, "y": 220, "size": 54,
             "color": E.YELLOW},
        ],
        "bubbles": [
            # Ben'in tek gri şeridi (b04)
            {"text": "nah lil bro has NO receipts 💀", "start": 12.0, "end": 13.4, "x": 360, "y": 250, "tilt": 3},
            # fısıltılar (b15)
            {"text": "the GOSSIP in this town 🗣️", "start": 38.8, "end": 40.2, "x": 380, "y": 230, "tilt": -3},
            # peruk uçtu (b29)
            {"text": "cuh was wearing a WIG 😭", "start": 73.9, "end": 75.3, "x": 360, "y": 250},
            # kafeterya buz kesti (b31)
            {"text": "fam ain't no way 😭", "start": 78.9, "end": 80.3, "x": 360, "y": 250, "tilt": 3},
        ],
        "hide_captions": [],
        "grades": [
            (60.47, 63.33, "sepia"),  # Dex eski okuldan atılıyor (geri dönüş)
            (65.81, 67.09, "rain"),   # yağmurda şapkasını çıkarmıyor
            (88.87, 93.5, "mirror"),  # aynanın gözünden: Kubo aynaya yaklaşır, kaşı gri
        ],
        "punch": [3.7, 5.5, 20.9, 32.9, 43.6, 59.9, 72.6, 75.1, 83.3, 91.8],
        "flash": [(72.6, 0.18)],
        "shake": [(72.7, 0.4, 7), (91.8, 0.3, 5)],
        "sfx": [
            (os.path.join(PR, "pop.mp3"), 12.0, 0.6),
            (os.path.join(PR, "pop.mp3"), 38.8, 0.6),
            (os.path.join(PR, "boom.mp3"), 72.6, 0.45),
            (os.path.join(PR, "pop.mp3"), 73.9, 0.6),
            (os.path.join(PR, "boom.mp3"), 91.8, 0.35),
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
