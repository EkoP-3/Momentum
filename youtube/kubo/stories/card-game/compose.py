"""I Bet My Company On A Card Game: kareler + kelime kelime altyazı + George + müzik + efektler.
python compose.py <kare klasörü: ad_0001.png> ÇALIŞMA_KLASÖRÜ ÇIKTI.mp4   (TSE_SFX: motorun efekt klasörü)"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, "..", ".."), os.path.join(HERE, "..", "..", "engine", "stories", "card-game")]
import edit_lib as E, shots as X  # noqa: E402,E401
E.W, E.H = 1080, 1920; K = 1.5  # yazı ölçüleri 720 genişliğe göre verilir
SFX = os.environ.get("TSE_SFX", os.path.expanduser("~/town-story-engine/assets/sfx")); PR = os.path.join(HERE, "..", "pet-rock", "audio"); snd = lambda n: os.path.join(SFX, n + ".wav"); AU = lambda n: os.path.join(HERE, "audio", n + ".wav"); S = X.S0  # noqa: E731,E702
LUT = np.arange(256) / 255; LUT = (np.clip(LUT + 0.045 * np.sin((LUT - 0.5) * 2 * np.pi) + 0.012, 0, 1) * 255).astype("u1")


def grade(base, dt, t): a = np.array(base); a[..., :3] = LUT[a[..., :3]]; return Image.fromarray(a, "RGBA")


def frames(src, work):
    d = os.path.join(work, "seq"); os.makedirs(d, exist_ok=True); [os.remove(os.path.join(d, f)) for f in os.listdir(d)]; g = 0
    for n in X.N:
        for f in range(1, X.N[n] + 1):
            g += 1; p = os.path.join(src, "%s_%04d.png" % (n, f)); assert os.path.exists(p), p; os.symlink(os.path.abspath(p), os.path.join(d, "%04d.png" % g))
    return d


def music(work, pts):
    """Müzik baştan sona sürer; yalnız duyguya göre kısılır."""
    out = os.path.join(work, "music_env.wav"); ex = "%.3f" % pts[-1][1]
    for (t0, g0), (t1, g1) in reversed(list(zip(pts, pts[1:]))): ex = "if(lt(t,%.3f),%.3f+(%.3f)*(t-%.3f)/%.3f,%s)" % (t1, g0, g1 - g0, t0, max(.01, t1 - t0), ex)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0.0", "-t", "50", "-i", os.path.join(PR, "music_numbers.m4a"), "-af", "silenceremove=start_periods=1:start_threshold=-36dB,volume='%s':eval=frame" % ex, out], check=True); return out


def config(src, work):
    words = [w for x in X.T.values() for w in x["words"]]; json.dump(words, open(os.path.join(HERE, "words.json"), "w")); D = X.FRAMES / 24; at = lambda n, t=0.0: S[n] + t; fq = frames(src, work)  # noqa: E731
    mus = music(work, [(0, 1.5), (S["broke"], 1.3), (S["ask"], 1.15), (S["no"] + .45, 1.1), (S["no"] + .6, .5), (S["home"] + .6, .7), (S["vegas"], 1.5), (S["last"], 1.25), (S["table"], 1.0), (S["sweat"], .45), (S["sweat"] + 1.3, .35), (S["monday"] + .1, .7), (S["sum"], .8), (S["sum"] + .2, 1.5), (S["where"], .9), (S["vegas2"], .6), (S["vegas2"] + .9, 1.1), (S["flying"], 1.6), (S["package"], 1.2), (S["fedex"] + .8, 1.3), (S["fedex"] + 1.2, 1.7), (D, 1.7)])
    nl = X.L("no", "no", 2) + .06; fx = X.L("fortune", "fortune", 3) - .16; co = X.L("broke", "broke", 5) - .32; ho = X.L("home", "home", 4); ch = X.L("last", "last", 3)
    sfx = [(AU("chips"), .34, .55), (AU("card"), 1.66, .7), (snd("whoosh_0"), at("planes", -.08), .25), (snd("metal_1"), at("broke", .12), .22), (snd("metal_0"), at("broke", .38), .2), (snd("metal_2"), at("broke", .64), .22), (AU("coin"), at("broke", co + .36), .42),
           (AU("paper"), at("bill", .40), .8), (snd("ui_drop_0"), at("bill", X.L("bill", "bill", 4) + .1), .3), (snd("cloth_2"), at("five", .1), .5), (snd("step_wood_1"), at("ask", .1), .35), (AU("paper"), at("ask", .5), .5),
           (snd("door_close_1"), at("no", nl), .8), (snd("wood_knock_1"), at("no", nl), .9)] + [(snd("step_tile_%d" % (k % 5)), at("home", .05 + .22 * k), .5) for k in range(4)] + [(snd("whoosh_1"), at("home", ho + .18), .5), (AU("jet"), at("vegas", -.35), .42)]
    sfx += [(snd("cloth_4"), at("last", .5), .5), (AU("chips"), at("last", ch + .12), .6)] + [(AU("card"), at("table", t), .75) for t in (.12, .44, .76, 1.08)] + [(AU("card"), at("sweat", .1), .75), (AU("heart"), at("sweat", .25), .9), (AU("heart"), at("sweat", .78), 1.0), (AU("rise"), at("sweat", 0), .28), (snd("whoosh_2"), at("sweat", 1.2), .5),
           (AU("paper"), at("monday", .05), .6), (snd("ui_confirm_1"), at("sum", .05), .3), (snd("hit_soft_1"), at("where", .36), .6), (snd("step_wood_2"), at("where", .05), .35), (snd("step_wood_3"), at("where", .28), .35), (AU("chips_s"), at("vegas2", .77), .9), (AU("chips_s"), at("vegas2", 1.0), .5),
           (snd("door_close_1"), at("fortune", fx), .6), (snd("wood_knock_1"), at("fortune", fx), .7), (AU("jet"), at("flying", -.15), .75), (AU("bell"), at("package", -.10), .32), (snd("door_open_0"), at("package", .05), .5), (snd("cloth_2"), at("package", X.L("package", "package", 4) - .1), .5),
           (snd("cloth_1"), at("fred", .5), .3), (snd("whoosh_1"), at("fedex", X.L("fedex", "fedex", 2) - .12), .45), (AU("chips_s"), at("fedex", 1.88), .7), (snd("whoosh_0"), at("fedex", 2.0), .4)]
    return dict(fps=24, duration=D, speed=1.0, frames=fq, frame_fmt=os.path.join(fq, "%04d.png"), shots=[], words=os.path.join(HERE, "words.json"), narration=os.path.join(HERE, "audio", "vo.wav"), music=mus, music_start=0.0, music_vol=.38, music_fade=.05, music_out=.12, duck_ratio=1.8,
                caption_y=int(205 * K), caption_size=int(62 * K), caption_mode="word", caption_case="lower", titles=[], cutaways=[dict(start=0, end=999, draw=grade)], overlays=[], bubbles=[], hide_captions=[], grades=[], punch=[X.W("sum", 0)], flash=[], shake=[], sfx=sfx)


if __name__ == "__main__": src, work, out = sys.argv[1:4]; os.makedirs(work, exist_ok=True); E.render(config(src, work), out, work)
