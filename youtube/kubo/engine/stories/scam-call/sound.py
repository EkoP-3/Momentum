"""Konuşma + müzik (hiç durmaz, konuşurken kısılır) + az efekt. python sound.py <score.wav> <çıktı.wav>"""
import json, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, HERE)
import shots as X
from compose import TR
import timing
src = open(os.path.join(HERE, "..", "market-tricks", "sound.py")).read(); exec(src[:src.index("def cues():")].replace("import shots as X", "").replace("from transitions import TR", "").replace("os.path.realpath(__file__)", "HERE + '/x'").replace("at, S = X.at, X.start", "at, S = X.at, (lambda n: X.SPAN[n][0])"))


def ring(d=.5, f=(1320, 1660)): t = T(d); return norm(st(sum(np.sin(6.283 * q * t) for q in f) * (np.sin(6.283 * 22 * t) > 0) * np.clip(t / .01, 0, 1) * np.clip((d - t) / .05, 0, 1)), .35)
def dtmf(a, b): t = T(.16); return norm(st((np.sin(6.283 * a * t) + np.sin(6.283 * b * t)) * np.clip(t / .004, 0, 1) * np.clip((.16 - t) / .02, 0, 1)), .4)
def key(s=0): t = T(.05); return norm(st(low(np.random.default_rng(s).normal(size=t.size), 3) * np.exp(-t * 120)), .5)
def knock(): t = T(.16); return norm(st((np.sin(6.283 * 150 * t) + .6 * np.sin(6.283 * 235 * t)) * np.exp(-t * 34) + .25 * low(nz(.16)[:t.size], 9) * np.exp(-t * 60)), .85)
def chairs(): return norm(sum(np.pad(st(low(np.sign(np.sin(6.283 * np.cumsum(np.linspace(f, f * 1.5, int(.26 * R))) / R)), 10) * np.sin(np.pi * np.linspace(0, 1, int(.26 * R)))), ((int(o * R), int((.6 - o) * R)), (0, 0)) )[:int(.84 * R)] for f, o in ((210, 0), (260, .09), (180, .17), (300, .24))), .5)


def cues():
    for n, (kd, d, k) in TR.items():
        a = X.T[n][0] - d * .5
        if kd == "sweep": cue(a, swish(d + .05, True, 22), .07)
        elif kd in ("split", "open"): cue(a, swish(d + .05, kd == "split", 20), .10)
        elif kd == "whip": cue(a - .03, swish(d + .12, True, 8), .28)
        elif kd == "iris": cue(a, swish(d, True, 20), .18)
        elif kd == "phone": cue(a, swish(d, True, 14), .24)
    for n in ("h_couch", "p_bank", "p_real", "p_unknown"): cue(S(n) + .12, ring(), .20)
    cue(S("h_wait") + .95, ring(), .20); cue(at(3, "menu"), dtmf(770, 1336), .22); cue(at(26, "robot"), dtmf(852, 1209), .20); cue(at(47, "department"), dtmf(770, 1336), .22); cue(S("h_press") + 1.7, dtmf(770, 1336), .24)
    cue(at(4, "nine") - .15, printer(.45), .20); cue(at(22, "number") - .05, paper(.4), .22); cue(at(88, "over"), paper(.4), .22); cue(S("h_cards") + .2, paper(.4), .18); cue(S("q_land") + .42, thud(), .42); cue(S("o_drop") + .05, blip(700, .45, -700), .12)
    for w, l in (("Seven", 35), ("Four", 38), ("Fourteen", 40)): [cue(at(l) + .05 * i, key(i), .16) for i in range(3)]
    cue(at(26, "coffee") - .1, slide(.3), .06); cue(at(64, "Never"), thud(), .28); cue(at(13, "Never"), thud(), .26); cue(S("o_stand") + .35, chairs(), .22); cue(at(74, "sheep") - .02, ding(), .24); cue(S("q_back") + .25, swish(2.0, True, 16), .16)
    cue(at(81, "Gary") + .1, thud(), .34); [cue(S("o_knock") + .30 + .20 * i, knock(), .46) for i in range(3)]; [cue(S("o_knock") + 1.0 + .16 * i, knock(), .40) for i in range(2)]; cue(S("p_refund") + .15, register(), .30); [cue(S("p_menu") + .9 + .5 * i, dtmf(697 + 75 * i, 1209 + 127 * i), .14) for i in range(2)]
    if MI: extra()


def hall(y, t0, t1, gain, wet, sr=24000):
    """Anons hoparlörü: söz yükselir, ardından tekrar eden yankı ve salon çınlaması kuyruğu gelir (sonraki repliğin altında söner)."""
    a, b = int(t0 * sr), int(t1 * sr); tail = int(1.9 * sr); q = np.zeros(b - a + tail); f = int(.012 * sr); w = np.ones(b - a); w[:f] = np.linspace(0, 1, f); w[-f:] = np.linspace(1, 0, f); d = y[a:b] * w; q[:b - a] = d
    e = np.zeros_like(q)
    for k, g in enumerate((.50, .30, .17, .09)): n = int(.27 * (k + 1) * sr); z = np.zeros_like(q); z[n:] = q[:-n]; e += g * low(z, 3 + 3 * k)
    r = np.random.default_rng(3).normal(size=int(1.3 * sr)) * np.exp(-np.arange(int(1.3 * sr)) / sr * 4.2); r[:int(.02 * sr)] = 0; r /= np.sqrt((r ** 2).sum()); m = 1 << int(np.ceil(np.log2(q.size + r.size))); rv = np.fft.irfft(np.fft.rfft(q, m) * np.fft.rfft(r, m), m)[:q.size]
    o = q * gain + wet * gain * (e + .30 * rv); pk = .62; o = np.where(np.abs(o) > pk, np.sign(o) * (pk + (1 - pk) * np.tanh((np.abs(o) - pk) / (1 - pk))), o); y = y.copy(); y[a:b] *= 1 - w; n = min(q.size, y.size - a); y[a:a + n] += o[:n]; return y


MI = os.environ.get("MI", "")                                                                  # MyInstants efektleri (depoda yok): fetch_sounds.sh klasörü
def fx(n, a=0, d=None, fade=.08):
    x = load(MI + "/" + n + ".mp3"); x = x[int(a * R):(int((a + d) * R) if d else None)]; k = int(fade * R); x = x.copy(); x[-k:] *= np.linspace(1, 0, k)[:, None]; return norm(x, .8)


def extra():
    """Beş efekt, hepsi olayın kendisine ait: hoparlör, koyun, şaşkın ekip, polis telsizi, hücre kapısı."""
    cue(at(51, "louder") - .42, fx("microphone-hit"), .34); cue(S("q_thatsheep") + .02, fx("minecraft-sheep2"), .30); cue(S("o_ohno") + .02, fx("that-crowd-gasp_MuxiSxq"), .22); cue(S("o_cops") + .10, fx("police-radio-chirp"), .20); cue(S("j_steve") - .62, fx("prison-door-closing-sound-effect", .95, 1.3), .30)


def voices():
    """Karşı tarafı telefondan duyduğumuz yerde (ekranda Kubo'nun odası varken Gary konuşursa) ses telefon süzgecinden geçer."""
    v = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", K + "/scam-call/audio/vo.flac", "-f", "f32le", "-ac", "1", "-ar", "24000", "-"], capture_output=True, check=True).stdout, "f4").astype(float); ph = timing.phone(v); g = np.zeros(v.size)
    for L in X.VO:
        for n, (s, d) in X.T.items():
            a, b = max(s, L["start"] - .05), min(s + d, L["end"] + .1)
            if b > a and "+" not in n and ((L["who"] == "S" and n[0] in "hp") or (L["who"] == "K" and n[0] == "o" and L["i"] not in (1, 2, 3, 9, 19, 22, 24, 25, 26, 46, 54, 56, 73, 75, 76, 87, 88, 89, 90))): g[int(a * 24000):int(b * 24000)] = 1
    g = low(g, 480); y = v * (1 - g) + ph * 1.15 * g
    for i, a0, gain, wet in ((49, "louder", 1.0, .55), (51, None, 2.3, 1.0)): y = hall(y, at(i, a0, 2 if i == 49 and a0 == "English" else 1) - .04 if a0 else next(L["start"] for L in X.VO if L["i"] == i) - .04, next(L["end"] for L in X.VO if L["i"] == i) + .05, gain, wet)
    return np.interp(np.arange(int(y.size * 2)) / 2, np.arange(y.size), y)


m0 = src[src.index("def main("):src.index("if __name__")]; i = m0.index("    vo = np.frombuffer"); j = m0.index("vo = np.pad("); exec(m0[:i] + "    vo = voices(); " + m0[j:]); main(sys.argv[1], sys.argv[2]); print("ses hazır")
