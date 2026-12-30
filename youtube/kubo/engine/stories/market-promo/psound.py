"""Ses: anlatım + baştan sona kesilmeyen kısık müzik (kodla bestelenir) + az sayıda efekt."""
import importlib.util, os, subprocess, sys
import numpy as np
from scipy.io import wavfile
import tempo as X
MK = os.path.join(os.path.dirname(os.path.realpath(__file__)), "../market-tricks"); R = 48000; sys.path.insert(1, MK)
def mod(n, f): s = importlib.util.spec_from_file_location(n, f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


def music():
    S = mod("mkscore", MK + "/score.py"); a, b = X.start("p_treat") + 1.2, X.start("p_full"); S.stroll(0.0, a, 126, 55, 6, S.marimba, 1.0, True); S.sneak(a - 0.05, b, 104, 47, 17); S.stroll(b - 0.02, X.TOTAL + 2, 132, 57, 16, S.marimba, 1.1, True)
    n = int(X.TOTAL * R); l, r = S.L[:n], S.Rr[:n]; y = np.stack([l + .16 * S.room(l, 1)[:n], r + .16 * S.room(r, 2)[:n]], 1); y /= np.percentile(np.abs(y), 99.95); return np.tanh(y * .9) * .8


def build(out):
    K = mod("mksound", MK + "/sound.py"); n = int(X.TOTAL * R); at, st = X.at, X.start; vo = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", X.AUD + "/vo.flac", "-f", "f32le", "-ac", "1", "-ar", str(R), "-"], capture_output=True, check=True).stdout, "f4").astype(float); vo = np.pad(vo, (0, max(0, n - vo.size)))[:n]; vo *= .13 / np.sqrt((vo[np.abs(vo) > .02] ** 2).mean())
    e = K.low(np.abs(vo), int(.05 * R)); d = K.low(np.clip(e / .035, 0, 1), int(.25 * R)); mus = music(); mix = mus * (.050 / np.sqrt((mus ** 2).mean()) * (1 - .50 * d))[:, None]
    Q = [(0.0, K.printer(X.dur("p_open") - .2), .13), (at(1, "forty-seven") - .04, K.register(), .30), (at(2, "not") - .04, K.ding(), .26), (at(4, "tiny") + .12, "hit_soft_light_1", .34), (at(6, "turns") - .05, "dance-plague/audio/scratch.wav", .32), (at(7, "beat") + .44, K.thud(), .42), (at(8, "last"), K.coin(), .16), (at(9, "you") - .04, K.thud(), .34), (at(10, "full") - .1, K.register(), .28), (at(10, "full") + .10, K.thud(), .22)]
    Q += [(at(3, w) - .02, K.blip(520 + 70 * i), .14) for i, w in enumerate(("time", "fell", "every", "trick", "shelf"))] + [(st(s) - .19, K.swish(.40, bright=7), .20) for s in ("p_47", "p_17", "p_fell", "p_box", "p_full")] + [(st("p_shelf") - .25, K.swish(.5, True, 14), .16), (at(5, "by") - .05, K.swish(.45, False, 9), .20), (st("p_beat") - .27, K.swish(.55, True, 14), .20)]
    for t, x, g in Q: x = K.load(x) if isinstance(x, str) else x; i = max(0, int(t * R)); m = min(len(x), n - i); mix[i:i + m] += g * x[:m]
    mix += vo[:, None]; f = int(.12 * R); mix[-f:] *= np.linspace(1, 0, f)[:, None]; w = out + ".raw.wav"; wavfile.write(w, R, (mix / np.abs(mix).max() * 32000).astype("<i2"))
    I = float(subprocess.run(["ffmpeg", "-hide_banner", "-i", w, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.rsplit("I:", 1)[1].split("LUFS")[0]); subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", w, "-af", "volume=%.2fdB,aresample=192000,alimiter=limit=0.70:level=0:attack=2:release=60,aresample=48000" % (-17.0 - I), out]); os.remove(w); print("ham", I)


if __name__ == "__main__": build(sys.argv[1])
