"""Pet-rock bölümünün kurgusu: altyazı, balonlar, efektler ve ses miksi.

python compose.py FRAMES_DIR WORK_DIR OUT.mp4            # tam video
python compose.py FRAMES_DIR WORK_DIR preview 10,24,44   # sadece seçili saniyeler (jpg)
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import edit_lib as E  # noqa: E402

A = os.path.join(HERE, "audio")


def shot_list():
    py = sys.executable
    out = subprocess.run([py, os.path.join(HERE, "shots.py"), "--", "list"],
                         capture_output=True, text=True).stdout
    shots = []
    for line in out.splitlines():
        p = line.split()
        if len(p) == 4 and p[0].startswith("s"):
            shots.append((p[0], float(p[1]), float(p[2]), int(p[3])))
    return shots


def config(frames):
    return {
        "fps": 24,
        "duration": 52.6,  # kaynak (anlatım) süresi; tüm zamanlar bu çizelgede
        "speed": 1.2,      # çıktı = 52.6 / 1.2 ≈ 43.8 sn
        "frames": frames,
        "shots": SHOTS,
        "words": os.path.join(HERE, "words.json"),
        "narration": os.path.join(HERE, "narration.mp3"),
        "music": os.path.join(A, "music_numbers.m4a"),  # kullanıcının parçası (depoya eklenmez)
        "music_start": 0.0,   # enstrümantal versiyon, baştan başlar
        "music_vol": 0.23,    # anlatımın altında, ama duyulur
        "duck_ratio": 3,      # konuşurken hafif kısılır, kaybolmaz
        "caption_y": 930,
        "caption_y_at": [(5.0, 8.1, 690), (17.4, 22.3, 760), (33.1, 36.9, 640), (43.3, 44.6, 720)],  # Kubo yakın çekim: taşı kapatma
        "caption_size": 66,
        "titles": [
            {"text": "YOUR PET = YOUR SOUL 🪨", "start": 0.0, "end": 4.9, "y": 200, "size": 58},
            {"text": "Which pet would match YOUR soul? 👇", "start": 49.7, "end": 52.6,
             "y": 230, "size": 60, "color": E.YELLOW},
        ],
        "hide_captions": [{"start": 49.7, "end": 52.6}],
        "bubbles": [
            {"text": "nah lil bro is HIM 💀", "start": 14.3, "end": 16.9, "x": 360, "y": 300},
            {"text": "huss huss huss 🤫", "start": 22.5, "end": 24.0, "x": 300, "y": 290, "tilt": 5},
            {"text": "bro got a ROCK 😭", "start": 24.1, "end": 25.4, "x": 400, "y": 300},
            {"text": "👀", "start": 40.2, "end": 43.3, "x": 600, "y": 330, "size": 60, "tilt": 0},
            {"text": "fam ain't no way 💀", "start": 44.9, "end": 46.9, "x": 360, "y": 300},
        ],
        "punch": [7.2, 16.32, 32.48, 35.68, 44.8],
        "flash": [(35.68, 0.35)],
        "shake": [(32.2, 0.9, 10), (35.68, 0.6, 8)],
        "sfx": [
            (os.path.join(A, "boom.mp3"), 7.15, 0.9),
            (os.path.join(A, "roar.mp3"), 13.9, 0.8),
            (os.path.join(A, "pop.mp3"), 14.3, 0.7),
            (os.path.join(A, "boom.mp3"), 16.3, 0.6),
            (os.path.join(A, "whisper.mp3"), 22.4, 0.9),
            (os.path.join(A, "pop.mp3"), 24.1, 0.7),
            (os.path.join(A, "roar.mp3"), 31.0, 0.6),
            (os.path.join(A, "fire.mp3"), 32.0, 0.9),
            (os.path.join(A, "crack.mp3"), 35.4, 1.0),
            (os.path.join(A, "squeak.mp3"), 37.7, 0.9),
            (os.path.join(A, "boom.mp3"), 40.1, 0.5),
            (os.path.join(A, "run.mp3"), 44.6, 0.9),
            (os.path.join(A, "pop.mp3"), 44.9, 0.7),
        ],
    }


SHOTS = shot_list()

if __name__ == "__main__":
    frames, work, out = sys.argv[1:4]
    cfg = config(frames)
    if out == "preview":
        secs = [float(x) for x in sys.argv[4].split(",")]
        E.render(cfg, None, work, only=[int(s * cfg["fps"] / cfg["speed"]) for s in secs])
    else:
        E.render(cfg, out, work)
