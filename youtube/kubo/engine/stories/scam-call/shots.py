"""Çekim listesi: her çekim konuşmadaki bir kelimede başlar. 'A+B' = bölünmüş ekran (A ekranın solu, B sağı)."""
import json, os, re
HERE = os.path.dirname(os.path.realpath(__file__)); VO = json.load(open(os.path.join(HERE, "../../../stories/scam-call/audio/vo.json"))); FPS = 12
def norm(w): return re.sub(r"[^a-z0-9]", "", w.lower())
def at(line, word=None, nth=1, end=False):
    L = VO[line]
    if word is None: return L["end"] if end else L["start"]
    k = 0
    for w, a, b in L["words"]:
        if norm(w) == norm(word):
            k += 1
            if k == nth: return b if end else a
    raise KeyError((line, word, nth, [w[0] for w in L["words"]]))


# ad, satır, kelime (None = satır başı, "$" = satır sonu), önden kesme payı (sn)
CUTS = [
    ("q_open", 0, None, 9), ("q_sheep", 0, "on", .1), ("q_human", 0, "just", .1), ("h_stole", 1, None, .1), ("o_dial", 2, None, .1), ("h_menu", 3, None, .1), ("q_robot", 4, None, .15), ("q_ticket", 4, "number", .5), ("q_no", 5, None, .1),
    ("h_couch", 6, None, .5), ("p_bank", 6, "My", .35), ("h_pick", 6, "So", .1), ("h_li1+o_hello", 7, None, .15), ("o_steal", 7, "Someone", .1), ("h_money", 8, None, .1), ("o_allsir", 9, None, .1), ("h_four", 10, None, .1), ("o_four", 11, None, .6), ("h_hang+o_li1", 12, None, .15), ("o_never", 13, None, .1), ("h_they+o_they", 14, None, .2), ("h_sense", 16, None, .2),
    ("o_move", 17, None, .3), ("o_gift", 17, "Into", .05), ("h_gift+o_safety", 18, None, .15), ("h_kind", 20, None, .1), ("o_bplanet", 21, None, .15), ("h_cards", 22, None, .15), ("p_gift", 22, "read", .35), ("h_welcome", 22, "even", .15), ("o_burger", 23, None, .1), ("p_real", 24, None, .5), ("h_real", 24, "To", .15),
    ("h_people", 25, None, .4), ("p_list", 25, "go", .6), ("o_again", 25, "call", .6), ("h_coffee", 26, None, .1), ("h_keyb", 26, "bought", .2), ("h_wait", 26, "waited", .75),
    ("o_kevin", 27, None, .9), ("o_refund", 27, "We", .1), ("h_histeve+o_li2", 28, None, .25), ("h_wow", 30, "Wow", .15), ("o_lot", 31, None, .1), ("o_code", 31, "I", .1), ("h_code", 32, None, .25), ("p_code", 32, "do", .25), ("o_anyone", 33, None, .2), ("h_ready", 34, None, .2), ("o_seven", 34, "Seven", .15), ("h_time", 36, None, .25),
    ("h_c1+o_c1", 37, None, .2), ("o_teen", 40, None, .1), ("h_sneeze", 41, None, .2), ("o_digits", 42, None, .15), ("h_ten", 43, None, .15), ("o_phone", 44, None, .1), ("h_thumb", 45, None, .15),
    ("h_mugs", 46, None, .2), ("h_coffee2", 46, "how", .15), ("h_transfer", 47, None, .15), ("o_what", 48, None, .15), ("o_drop", 48, "$", -.1), ("q_land", 49, None, .55), ("q_welcome", 49, "For", .15), ("q_called", 50, None, .1), ("q_loud", 51, None, .1), ("q_ahh", 52, None, .05), ("q_peach", 53, None, .15), ("q_hold", 53, "To", .1, 2),
    ("h_play", 54, None, .2), ("h_fish", 55, None, .75), ("q_dance", 55, "take", .1), ("h_love", 56, None, .3), ("h_price", 56, "Best", .15), ("o_tired", 57, None, .6), ("h_stache", 58, None, .15), ("h_nice", 58, "Nice", .1), ("h_li3+o_cant", 59, None, .2), ("h_mine", 60, None, .15), ("h_verify", 60, "Before", .1), ("h_petq", 60, "What", .1), ("o_pet", 61, None, .15), ("h_scam", 62, None, .25), ("o_allscam", 63, None, .6), ("h_never", 64, None, .15), ("h_they2+o_they2", 65, None, .15),
    ("q_moo", 67, None, .7), ("q_nope", 68, None, .4), ("q_back", 69, None, .15), ("o_moo1", 70, None, .9), ("q_sorry", 71, None, .2), ("o_moo2", 72, None, .7), ("o_stand", 73, None, .7), ("h_chairs", 73, "I", .1), ("q_thatsheep", 74, None, .2),
    ("o_hour3", 75, None, .4), ("h_trap", 75, "But", .1), ("h_deeper", 75, "The", .1), ("h_taught", 76, None, .15), ("o_boss", 77, None, .25), ("o_wife", 77, "I", .1), ("q_speak", 78, None, .2), ("q_mic", 78, "please", .1), ("o_fine", 79, None, .15), ("o_addr", 79, "Third", .1), ("h_quiet+o_quiet", 79, "$", -.15),
    ("h_higary", 81, None, .8), ("o_ohno", 82, None, .6), ("h_rule", 83, None, .2), ("h_rule2", 83, "Everybody", .1), ("o_knock", 84, None, 1.25), ("h_police", 85, None, .2), ("o_cops", 86, None, .95),
    ("h_sent", 87, None, .4), ("h_moo", 87, "moo", .6), ("p_refund", 87, "card", .3), ("o_ate", 87, "The", .2, 5), ("p_card", 88, "Turn", .15), ("h_bank", 88, None, .2), ("h_burgers", 88, "And", .1, 2), ("h_please", 89, None, .15), ("p_unknown", 90, None, .9), ("j_steve", 91, None, .45), ("h_press", 91, "$", -.1), ("p_menu", 92, "$", -.15)]
CUTS.sort(key=lambda c: (at(c[1], None, 1, True) if c[2] == "$" else at(c[1], c[2], c[4] if len(c) > 4 else 1)) - c[3])
ORDER = [c[0] for c in CUTS]; PART = [p for n in ORDER for p in n.split("+")]; HALF = {p for n in ORDER if "+" in n for p in n.split("+")}


def build():
    st = [max(0.0, round(((at(c[1], None, 1, True) if c[2] == "$" else at(c[1], c[2], c[4] if len(c) > 4 else 1)) - c[3]) * FPS) / FPS) for c in CUTS]; total = round((VO[-1]["end"] + 9.5) * FPS) / FPS; out = {}
    for i, n in enumerate(ORDER):
        e = st[i + 1] if i + 1 < len(st) else total; assert e - st[i] >= 0.4, (n, st[i], e); out[n] = (st[i], round(e - st[i], 4))
    return out, total


T, TOTAL = build(); SPAN = {p: T[n] for n in T for p in n.split("+")}
# ------------------------------------------------------------------ hikâyenin saati: pencere, duvar saati, telefon ve kupalar buradan okur
CALL = 18 * 60 + 57                                                                            # ikinci arama 18:57'de başlar; 21:57 = 3. saat
# (bu çekimden itibaren, saat (dk), bir sonraki satıra kadar geçen dakika)
CLOCK = [("q_open", CALL + 180, 1), ("h_couch", 14 * 60, 12), ("o_move", 14 * 60 + 15, 4), ("h_cards", 15 * 60 + 20, 10), ("p_real", 16 * 60 + 10, 2), ("h_people", 17 * 60 + 20, 4), ("h_coffee", 17 * 60 + 40, 10), ("h_wait", 18 * 60, 56), ("o_kevin", CALL, 2), ("h_code", CALL + 3, 1), ("h_mugs", CALL + 4, 2), ("q_land", CALL + 12, 6),
         ("h_play", CALL + 35, 3), ("o_tired", CALL + 70, 12), ("q_moo", CALL + 120, 15), ("o_hour3", CALL + 180, 2), ("o_boss", CALL + 183, 3), ("q_speak", CALL + 190, 4), ("o_knock", CALL + 208, 4), ("h_sent", 9 * 60 + 5, 2), ("p_refund", 9 * 60 + 12, 1), ("o_ate", 16 * 60 + 30, 0), ("h_bank", 9 * 60 + 20, 15), ("p_unknown", 9 * 60 + 41, 3)]
MUGS = [("h_couch", 1), ("h_people", 1), ("h_keyb", 2), ("h_wait", 3), ("h_mugs", 4), ("h_play", 5), ("h_stache", 6), ("h_chairs", 7), ("h_trap", 9), ("h_sent", 0), ("h_bank", 1)]


def _row(tab, n): k = next(o for o in ORDER if n in o.split("+")); i = ORDER.index(k); return [r for r in tab if next(j for j, o in enumerate(ORDER) if r[0] in o.split("+")) <= i][-1]


def clock(n):
    """Çekimin saati: (gün içi dakika, görüşmenin saniyesi ya da None, dün mü)."""
    r = _row(CLOCK, n); i = CLOCK.index(r); t0 = SPAN[r[0]][0]; t1 = SPAN[CLOCK[i + 1][0]][0] if i + 1 < len(CLOCK) else TOTAL; m = r[1] + r[2] * (SPAN[n][0] - t0) / (t1 - t0); q = ORDER.index(next(o for o in ORDER if n in o.split("+"))); call = m - CALL
    on = q < ORDER.index("h_couch") or ORDER.index("o_kevin") <= q < ORDER.index("h_sent"); return m, (round(call * 60) if on else None), ORDER.index("h_couch") <= q < ORDER.index("h_people") or n == "o_ate"


def mugs(n): return 9 if ORDER.index(next(o for o in ORDER if n in o.split("+"))) < ORDER.index("h_couch") else _row(MUGS, n)[1]
def sky(n): m = clock(n)[0]; return "morning" if m < 12 * 60 else "day" if m < 17 * 60 else "gold" if m < 18.5 * 60 else "sunset" if m < CALL + 30 else "eve" if m < CALL + 110 else "night"


VIEWS = ["v_%s_%s" % (a, b) for a in ("home", "office") for b in ("day", "sunset", "night")]; SPAN.update({v: (0.0, round(1 / FPS, 4)) for v in VIEWS})
DZ, SEATZ = 2.30, 0.05                                                                       # masa üstü; oturan karakterin root.z'si (ayak yerde, kucak masanın altında)
# pencere dışı levhalar (scam_view.py): oda zemininin sokaktan yüksekliği, pencereden karşı cepheye uzaklık, karşıdaki evin ortası, levhanın boyu
EH, EO, GAP, PX, CARD = 4.0, 10.4, 42.0, 17.5, (78.0, 39.0)


def plate_cam(side):
    """Odadaki kameranın uzaklığından karşı cepheye dik bakış."""
    z = (EH if side == "home" else EO) + 4.3; D = GAP + (16.8 if side == "home" else 24.6); return PX, D - GAP, z, PX, -GAP, z, D


if __name__ == "__main__":
    for n, (s, d) in T.items(): print("%-18s %6.2f %5.2f" % (n, s, d))
    print("toplam %.1f sn, %d kesme, %d çekim, %d kare" % (TOTAL, len(T), len(PART), sum(round(SPAN[p][1] * FPS) * (0.5 if p in HALF else 1) for p in PART)))
    import sys
    if "clock" in sys.argv: [print("%-9s %02d:%02d %-8s %-8s kupa %d" % (p, *divmod(int(clock(p)[0]), 60), clock(p)[1], sky(p), mugs(p))) for p in PART]
