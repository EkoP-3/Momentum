"""Videonun özgün müziği (telifsiz, kodla üretilir): sinsi pizzicato ana tema, bekletme bölümünde asansör müziği, balığın ezgisi, üçüncü saatte gerilim.
python score.py <çıktı.wav>"""
import os, sys, wave
import numpy as np
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, HERE)
import shots as X
src = open(os.path.join(HERE, "..", "market-tricks", "score.py")).read(); exec(src[src.index("import numpy"):src.index("KICK = (")].replace("import shots as X", "").replace("X.TOTAL", "X.TOTAL")); exec("KICK" + src[src.index("KICK = (") + 4:].split("\n")[0])


def add(x, t, g=1.0, pan=0.0):
    i = int(t * R)
    if i < 0 or i >= N: return
    n = min(x.size, N - i); L[i:i + n] += x[:n] * g * (1 - 0.5 * max(0, pan)); Rr[i:i + n] += x[:n] * g * (1 + 0.5 * min(0, pan))


# akorlar: (bas, [ses...])
SNEAK = [(38, (62, 65, 69)), (38, (62, 65, 69)), (43, (62, 67, 70)), (45, (61, 64, 69))]                   # re minör, sinsi
HAPPY = [(41, (60, 65, 69)), (38, (62, 65, 69)), (43, (62, 65, 70)), (36, (60, 64, 67))]                   # fa majör, saf ve neşeli
HOLD = [(36, (64, 67, 71)), (45, (60, 64, 67)), (38, (60, 65, 69)), (43, (62, 65, 71))]                    # asansör bossası
TENSE = [(38, (62, 65, 69)), (37, (61, 64, 69)), (36, (60, 65, 69)), (35, (59, 62, 68))]
MEL = {"sneak": [0, None, 1, None, 2, 1, None, 0], "happy": [2, 1, 0, 1, 2, None, 2, None], "hold": [2, None, 1, 2, None, 0, 1, None], "tense": [0, None, None, 0, None, None, 1, None]}


def section(t0, t1, kind, bpm, g=1.0):
    ch = dict(sneak=SNEAK, happy=HAPPY, hold=HOLD, tense=TENSE)[kind]; e = 30.0 / bpm; t, i = t0, 0
    while t < t1 - 0.02:
        b, V = ch[(i // 8) % 4]; k = i % 8; turn = (i // 32) % 2; s = g * min(1, 0.55 + 0.45 * (t - t0) / 0.6 if t0 > 0 else 1)
        if kind == "hold":
            if k in (0, 3, 4, 7): add(bass(b if k in (0, 4) else b + 7, e * 1.6), t, 0.75 * s)
            if k in (0, 3, 6): [add(rhodes(v, e * 2), t, 0.75 * s, p) for v, p in zip(V, (-.5, 0, .5))]
            add(SHK, t, 1.0 * s, 0.4)
            if k in (2, 6): add(BRUSH, t, 0.8 * s, -0.3)
            m = MEL["hold"][(k + (3 if turn else 0)) % 8]
            if m is not None: add(vibes(V[m] + 12, e), t, 0.85 * s, 0.2)
        else:
            if k in (0, 4) or (kind == "sneak" and k == 7): add(bass(b + (7 if k == 4 and kind != "tense" else 0), e * 1.7), t, 0.95 * s)
            if kind == "tense":
                add(pizz(V[k % 3], e), t, 0.55 * s, -0.3 if k % 2 else 0.3); add(HAT, t, 0.9 * s)
                if k == 0: add(flute(V[2], e * 7), t, 0.55 * s)
            else:
                if k % 2 == 1: [add(pizz(v, e), t, 0.50 * s, p) for v, p in zip(V, (-.4, 0, .4))]
                m = MEL[kind][(k + (2 if turn else 0)) % 8]
                if m is not None: add((marimba if kind == "happy" else clav if turn else pizz)(V[m] + 12, e), t, (0.8 if kind == "happy" else 0.7) * s, 0.25)
                if k in (2, 6): add(BRUSH, t, 0.9 * s)
                add(HAT, t, 0.7 * s, 0.3)
            if k in (0, 4): add(KICK, t, 0.55 * s)
        t += e; i += 1


def fish(t0):
    """Balığın şarkısı: 'Don't go, don't go, take me home!' ezgisi, oyuncak sesiyle."""
    for o, m, d in ((0, 72, .3), (.36, 77, .55), (1.0, 72, .3), (1.36, 77, .55), (2.0, 79, .3), (2.3, 77, .3), (2.6, 74, .3), (2.9, 77, .7)): add(clav(m, d), t0 + o * 0.72, 1.1); add(vibes(m, d), t0 + o * 0.72, 0.8)


if __name__ == "__main__":
    S = lambda n: X.SPAN[n][0]  # noqa: E731
    P = [(0.0, "sneak", 112), (S("h_couch"), "happy", 116), (S("h_people"), "sneak", 104), (S("o_kevin"), "sneak", 116), (S("q_land"), "hold", 120), (S("o_tired"), "sneak", 112), (S("q_moo"), "hold", 128), (S("o_hour3"), "tense", 92), (S("o_fine"), "tense", 126), (S("h_quiet") + 0.2, "sneak", 84), (S("h_higary") + 1.0, "sneak", 118), (S("h_sent"), "happy", 112), (S("p_unknown"), "sneak", 112), (S("p_menu"), "hold", 124)]
    for i, (a, k, b) in enumerate(P): section(a, P[i + 1][0] if i + 1 < len(P) else X.TOTAL + 1, k, b)
    fish(X.at(55) - 0.05); fish(X.at(55) + 2.5) if 0 else None
    m = np.stack([L, Rr], 1); m = m / np.sqrt((m ** 2).mean()) * 0.10; m = np.tanh(m * 1.1); w_ = wave.open(sys.argv[1], "w"); w_.setnchannels(2); w_.setsampwidth(2); w_.setframerate(R); w_.writeframes((np.clip(m, -1, 1) * 32767).astype("<i2").tobytes()); w_.close(); print("müzik hazır %.1f sn" % (len(m) / R))
