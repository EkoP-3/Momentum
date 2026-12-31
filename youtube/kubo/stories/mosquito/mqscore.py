"""Özgün film müziği: notalar saniyeyle yazılır, FluidR3 (MIT) orkestrasıyla çalınır. Anne gelince aynı tema müzik kutusuna düşer.
python mqscore.py ÇIKTI.wav"""
import os, subprocess, sys, tempfile
import mido
SF = "/usr/share/sounds/sf2/FluidR3_GM.sf2"
ORDER = [("land", 2.5), ("lamp", 3.0), ("suit", 4.25), ("duel", 3.0), ("slowmo", 4.0), ("hits", 3.25), ("bite", 3.25), ("clash", 5.0), ("mom", 1.5), ("smack", 4.5), ("exit", 2.75), ("night", 4.5)]
S0, _t = {}, 0.0
for n, d in ORDER: S0[n] = _t; _t += d
TOTAL = _t
CH = dict(strings=(0, 48, 64), trem=(1, 44, 64), pizz=(2, 45, 50), horn=(3, 60, 50), brass=(4, 61, 74), tuba=(5, 58, 64), choir=(6, 52, 64), timp=(7, 47, 64), taiko=(8, 116, 64), box=(10, 10, 64), whistle=(11, 78, 60), bell=(12, 14, 64), harp=(13, 46, 80), bass=(14, 43, 70), flute=(15, 73, 58))
#        hero theme in D minor: (pitch, beats)
THEME = [(62, 1.5), (69, .5), (74, 1), (72, .5), (70, .5), (69, 1.5), (65, .5), (67, 1), (69, 1)]


def notes():
    E = []; at = lambda s, t=0.0: S0[s] + t  # noqa: E731
    def n(i, p, t, d, v):
        for q in (p if isinstance(p, (list, tuple)) else [p]): E.append((t, d, CH[i][0], q, max(1, min(127, int(v)))))
    def drum(k, t, v): E.append((t, .3, 9, k, int(v)))
    def boom(t, v=112): n("timp", 38, t, .9, v); n("taiko", 41, t, .8, v); drum(35, t, v)
    def roll(t0, t1, v0, v1, k=38, i="timp"):
        m = int((t1 - t0) / .055)
        for j in range(m): n(i, k, t0 + j * .055, .1, v0 + (v1 - v0) * j / m)
    def theme(i, t, beat, v, tr=0, k=9, legato=.95):
        for p, b in THEME[:k]: n(i, p + tr, t, b * beat * legato, v); t += b * beat
        return t
    def ost(i, t0, t1, step, pat, v0, v1):
        j, t = 0, t0
        while t < t1 - .02: n(i, pat[j % len(pat)], t, step * .85, (v0 + (v1 - v0) * (t - t0) / (t1 - t0)) * (1.0 if j % 4 == 0 else .8)); j += 1; t += step
    # land: moonlight, a fall, a hero landing
    a = at("land"); boom(a + .42, 118); drum(49, a + .42, 78); n("tuba", (38, 45), a + .42, 1.35, 88); n("choir", (62, 65, 69), a, 1.85, 78); n("trem", (50, 57), a, 1.85, 74); n("horn", 62, a + .75, .5, 84); n("horn", 69, a + 1.25, .6, 92)
    n("trem", (49, 50), a + 1.95, .75, 52)
    # lamp: sneaking, then face to face
    a = at("lamp"); ost("pizz", a + .15, a + 2.05, .19, (50, 57, 53, 57, 49, 57, 53, 56), 66, 80); n("flute", 81, a + 1.1, .25, 50); boom(a + 2.1, 96); n("tuba", (37, 43), a + 2.1, .85, 92); n("trem", (61, 67), a + 2.1, .9, 74)
    # suit: one hit for every piece of the armour, then the theme
    a = at("suit"); ost("strings", a, a + 2.5, .125, (50, 50, 57, 50, 53, 50, 57, 55), 58, 100); ost("bass", a, a + 2.5, .25, (38, 38), 74, 100)
    for t, v in ((.30, 92), (.62, 80), (1.18, 88), (1.42, 104), (1.82, 96)): boom(a + t, v); n("brass", (50, 57, 62), a + t, .16, v - 6)
    roll(a + 2.02, a + 2.48, 40, 100); boom(a + 2.5, 120); drum(49, a + 2.5, 104); e = theme("brass", a + 2.5, .25, 108, 0, 9); theme("horn", a + 2.5, .25, 104, -12, 9); n("choir", (62, 69, 74), a + 2.5, 1.7, 92); n("tuba", (38, 45), a + 2.5, .9, 96); n("tuba", (34, 41), a + 3.4, .85, 96); ost("strings", a + 2.5, a + 4.2, .125, (62, 65, 69, 65), 76, 88)
    # duel: whistle and a bell, then the charge
    a = at("duel"); n("bell", 50, a + .02, 1.6, 86); n("whistle", 69, a + .15, .28, 82); n("whistle", 74, a + .44, .13, 82); n("whistle", 69, a + .58, .5, 82); n("trem", (50, 57), a, 2.0, 46); n("bell", 50, a + 1.12, .8, 78); n("timp", 38, a + 1.56, .4, 74)
    roll(a + 1.5, a + 2.0, 24, 84, 40, "taiko"); ost("strings", a + 2.0, a + 3.0, .1, (50, 53, 57, 62, 53, 57, 62, 65, 57, 62), 96, 116); boom(a + 2.0, 110); n("brass", (50, 57, 62), a + 2.0, .9, 104)
    # slowmo: everything hangs in the air
    a = at("slowmo"); boom(a + .02, 90); n("choir", (50, 57, 62, 65), a, 1.25, 92); n("choir", (46, 53, 62, 67), a + 1.2, 1.2, 98); n("strings", (38, 50), a, 2.35, 70)
    for j, p in enumerate((74, 77, 81, 86, 84, 81, 77, 82)): n("harp", p, a + .15 + j * .27, .6, 74)
    n("timp", 38, a + .8, .5, 66); n("timp", 38, a + 1.6, .5, 72); roll(a + 2.0, a + 2.6, 40, 108); boom(a + 2.62, 124); drum(49, a + 2.62, 100); n("tuba", (38, 45), a + 2.62, .6, 100); n("pizz", 57, a + 3.25, .2, 74); n("pizz", 56, a + 3.5, .2, 74); n("pizz", 49, a + 3.75, .2, 82)
    # hits
    a = at("hits"); ost("strings", a, a + 1.5, .1, (50, 51, 50, 53), 92, 110)
    for j, t in enumerate((.32, .60, .86, 1.08, 1.28)): boom(a + t, 98 + 3 * j); n("brass", [q + j for q in (50, 56, 62)], a + t, .13, 104)
    roll(a + 1.42, a + 1.7, 50, 100); boom(a + 1.72, 126); drum(49, a + 1.72, 112); n("brass", (56, 62, 68), a + 1.72, .5, 116); n("choir", (62, 68, 74), a + 1.72, .9, 96)
    for j in range(8): n("strings", 86 - 3 * j, a + 1.95 + j * .09, .1, 92)
    boom(a + 2.72, 100); n("tuba", 38, a + 2.72, .5, 92)
    # bite: three gulps, three steps up, one monster
    a = at("bite"); n("trem", (49, 50), a, 2.3, 60)
    for j, t in enumerate((.95, 1.42, 1.90)): n("tuba", (38 + 2 * j, 44 + 2 * j), a + t, .4, 88 + 8 * j); ost("strings", a + t, a + t + .42, .07, (50 + 2 * j, 56 + 2 * j), 74 + 8 * j, 90 + 8 * j); n("timp", 38 + 2 * j, a + t, .4, 92)
    roll(a + 2.05, a + 2.3, 60, 110); boom(a + 2.6, 126); drum(57, a + 2.6, 100); n("tuba", (32, 38, 44), a + 2.35, .9, 118); n("brass", (50, 56, 60), a + 2.35, .9, 112); n("choir", (50, 56, 62), a + 2.35, .95, 104)
    # clash: the whole orchestra; it climbs until the light goes on
    a = at("clash"); n("horn", (50, 57), a, .5, 96); n("horn", (53, 62), a + .5, .5, 104); roll(a + .5, a + 1.02, 50, 112)
    ost("strings", a + 1.05, a + 4.95, .1, (62, 65, 69, 65, 74, 69, 65, 69), 98, 122); ost("bass", a + 1.05, a + 4.95, .2, (38, 38, 50, 38), 104, 118)
    for j, t in enumerate((1.05, 1.9, 2.8, 3.7, 4.2, 4.6)): boom(a + t, 108 + 3 * j); drum(49 if j % 2 == 0 else 57, a + t, 84 + 4 * j)
    theme("brass", a + 1.05, .27, 116); theme("horn", a + 1.05, .27, 112, -12)
    for t, d, r in ((1.05, .85, 38), (1.9, .9, 34), (2.8, .9, 41), (3.7, .5, 43), (4.2, .4, 45), (4.6, .38, 46)): n("tuba", (r, r + 7), a + t, d, 104); n("choir", (r + 24, r + 28 if r in (34, 41) else r + 27, r + 31), a + t, d, 104)
    for j, p in enumerate((70, 72, 73, 74, 76, 77, 79, 81)): n("brass", (p - 12, p), a + 3.18 + j * .222, .2, 112 + j)
    # mom: the same theme, two centimetres tall
    a = at("mom"); theme("box", a + .12, .30, 74, 12, 9, 1.3); n("pizz", 50, a + .12, .3, 52); n("pizz", 57, a + 1.02, .3, 52)
    # smack: she reaches for the slipper, a western sting, one hit, one little ta-da
    a = at("smack"); n("pizz", (74, 77), a + .55, .25, 56); n("bell", 50, a + 1.22, 1.0, 92); n("whistle", (74, 79), a + 1.5, .22, 84); n("whistle", 74, a + 1.75, .40, 84); n("timp", 38, a + 1.22, .5, 84); n("trem", (50, 57), a + 2.2, .62, 66)
    roll(a + 2.2, a + 2.8, 40, 84); boom(a + 2.86, 108); n("brass", (50, 57, 62), a + 2.86, .32, 100); n("pizz", (62, 69), a + 3.35, .3, 60); n("harp", (62, 66, 69, 74), a + 3.68, .8, 74); n("box", (81, 86, 89), a + 4.02, .5, 70)
    # exit: she gets the real theme, quietly noble
    a = at("exit"); theme("horn", a, .24, 82, 0, 9); n("strings", (50, 57, 65), a, 1.3, 66); n("strings", (46, 58, 65), a + 1.3, .9, 66); n("timp", 38, a, .5, 60); n("box", 86, a + 2.25, .5, 58)
    # night: lullaby, eyes, league, and back to the first frame
    a = at("night"); theme("box", a + .05, .25, 60, 12, 5, 1.4); n("strings", (50, 57), a, 1.4, 38)
    for j, p in enumerate((38, 41, 44, 47)): n("tuba", p, a + 1.4 + j * .22, 2.1 - j * .22, 66 + 8 * j)
    n("trem", (62, 68), a + 1.5, 2.0, 74); n("choir", (50, 56, 62), a + 2.2, 1.3, 84); roll(a + 2.9, a + 3.5, 30, 92); n("choir", (62, 65, 69), a + 3.6, .95, 80); boom(a + 4.08, 116); n("tuba", (38, 45), a + 4.08, .45, 86); n("trem", (50, 57), a + 3.6, .95, 74)
    return E


def render(out):
    m = mido.MidiFile(ticks_per_beat=1000); tr = mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage("set_tempo", tempo=1000000)); ev = []
    for ch, pr, pan in CH.values(): tr += [mido.Message("program_change", channel=ch, program=pr), mido.Message("control_change", channel=ch, control=10, value=pan), mido.Message("control_change", channel=ch, control=91, value=70)]
    for t, d, ch, p, v in notes(): ev += [(t, 1, mido.Message("note_on", channel=ch, note=p, velocity=v)), (t + d, 0, mido.Message("note_off", channel=ch, note=p))]
    ev.sort(key=lambda e: e[:2]); last = 0
    for t, _, x in ev: q = round(t * 1000); tr.append(x.copy(time=max(0, q - last))); last = max(last, q)
    f = tempfile.mktemp(".mid"); m.save(f); subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.5", "-r", "44100", "-F", out, SF, f], check=True, capture_output=True); os.remove(f)


if __name__ == "__main__": render(sys.argv[1])
