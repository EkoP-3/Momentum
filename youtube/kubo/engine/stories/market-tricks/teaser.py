"""Uzun videoya götüren dikey Short (LIMIT 8 hikâyesi). Çekimler VERT=1 ile ayrıca render edilir, yatay görüntü kırpılmaz.
VERT=1 python teaser.py <dikey kare klasörü> <mix.wav> <çalışma klasörü> <çıktı.mp4> [önizleme saniyeleri 0.5,3]"""
import json, math, os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
assert os.environ.get("VERT")
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "../../..")]
import skia
import shots as X, pages as G, compose as C
from paper import W, H, sm, pt, RED, Page
import edit_lib as E
FPS = 24
# kaynak zaman aralıkları (uzun videonun saatiyle): açılış cümlesi, LIMIT 8 hikâyesi, ders
SEG = [(0.0, 4.10), (151.75, 174.67), (185.95, 191.72)]
OFF = [sum(b - a for a, b in SEG[:i]) for i in range(len(SEG))]; TOTAL = sum(b - a for a, b in SEG)
WHIP = {1.92: "r", OFF[1]: "d", 169.42 - SEG[1][0] + OFF[1]: "r", OFF[2]: "r"}      # teaser saniyesi -> yön
D = 0.30


def never(c, t):
    b, a = X.at(33, "buy"), X.at(33, "told", 2); P = Page(c, t); P.bg("#f29a4a", "rays", "#ffd29a"); P.pic("sign_limit", 360, 420, 560, -2 + 2 * math.sin(2 * t)); P.eyes(360, 205, 36, (0.6, 0.4), 0 if int(t * 1.5) % 4 else 1)
    v = sm(t, a - 0.1, a + 0.2); P.spr("k:stand" if t < a else "k:sad", 360 - 175 * v, 1235, 470)
    if v: P.spr("k:smug", 545 + 400 * (1 - v), 1235, 470); [c.drawArc(skia.Rect(420 - 26 * i, 800 - 40 - 16 * i, 470, 800 + 40 + 16 * i), 145, 70, False, pt(RED, stroke=9)) for i in range(3) if t > a + 0.15 * i]
    G.grain(c)


def src(t):
    i = max(j for j, o in enumerate(OFF) if t >= o - 1e-6); return SEG[i][0] + t - OFF[i]


def pic(t, seg_t=None):
    """Picture at source time t (without transitions)."""
    s = skia.Surface(W, H); c = s.getCanvas()
    if 1.92 <= t < 5:                                                          # kanca: tabela, kırmızı kalem
        im = C.src3d("l_sign", X.start("l_sign") + X.dur("l_sign") - 0.7 + 0.16 * (t - 1.92)); z = 1 + 0.03 * (t - 1.92); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2); c.drawImageRect(im, skia.Rect(0, 0, W, H), C.LIN); P = Page(c, t)
        G._mark(P, t, 2.06, *MARK1); G._mark(P, t, 2.91, *MARK2, -2); G._arrow(P, t, 3.45, 90, MARK2[1] + 300, 210, MARK2[1] + 130); G._arrow(P, t, 3.57, 630, MARK2[1] + 300, 510, MARK2[1] + 130); return s.makeImageSnapshot()
    if X.start("d_never") <= t < 175: never(c, t); return s.makeImageSnapshot()
    n = X.ORDER[C.at_time(t)]; return C.layer(n, t)


MARK1 = (360, 560, 520, 210); MARK2 = (360, 745, 640, 230)


def frame(t):
    for k, d in WHIP.items():
        a = k - D / 2
        if a <= t < a + D:
            i = max(j for j, o in enumerate(OFF) if k >= o - 1e-6); A = SEG[i - 1][1] - 0.001 if k in OFF else src(k) - 0.02; A = min(A, A - (k - t)) if t < k else A; B = max(src(k), src(k) + t - k); s = skia.Surface(W, H)
            C.t_whip(s.getCanvas(), pic(A), pic(B), (t - a + 0.5 / FPS) / D, {"d": d, "dur": D}); return s.makeImageSnapshot()
    return pic(src(t))


def job(a):
    C.FR, out, L = a
    for f in L: frame(f / FPS).save("%s/%04d.png" % (out, f + 1), skia.kPNG)


def words():
    o = []
    for l in list(X.INTRO.values()) + X.VO:
        for w, a, b in l["words"]:
            for (s0, s1), of in zip(SEG, OFF):
                if s0 - 0.05 <= a < s1 - 0.05 and not (s0 == 0 and a > 4.05): o.append([w, round(a - s0 + of, 3), round(b - s0 + of, 3)])
    return sorted(o, key=lambda w: w[1])


def main():
    C.FR, mix, work, out = sys.argv[1:5]; fr = work + "/frames"; os.makedirs(fr, exist_ok=True); N = round(TOTAL * FPS); only = [round(float(x) * FPS) for x in sys.argv[5].split(",")] if len(sys.argv) > 5 else None; L = only or list(range(N))
    with ProcessPoolExecutor(4) as e: list(e.map(job, [(C.FR, fr, L[i::4]) for i in range(4)]))
    w = words(); json.dump(w, open(work + "/words.json", "w")); f = ";".join("[0:a]atrim=%.3f:%.3f,asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st=%.3f:d=0.05[a%d]" % (a, b, b - a - 0.05, i) for i, (a, b) in enumerate(SEG))
    subprocess.check_call(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", mix, "-filter_complex", f + ";" + "".join("[a%d]" % i for i in range(len(SEG))) + "concat=n=%d:v=0:a=1[o]" % len(SEG), "-map", "[o]", "-ar", "48000", work + "/voice.wav"])
    subprocess.check_call(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "%.2f" % (TOTAL + 1), work + "/silence.wav"])
    cfg = dict(fps=FPS, duration=N / FPS, speed=1.0, frames=fr, frame_fmt=fr + "/%04d.png", shots=[], words=work + "/words.json", narration=work + "/voice.wav", music=work + "/silence.wav", music_vol=0.0, caption_y=1010, caption_size=62, caption_mode="word", caption_case="lower", titles=[], cutaways=[], overlays=[], bubbles=[], hide_captions=[], grades=[], punch=[], flash=[], shake=[], sfx=[])
    E.render(cfg, None if only else out, work, only=only); print("%.2f sn, %d kelime" % (TOTAL, len(w)))


if __name__ == "__main__": main()
