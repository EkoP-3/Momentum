"""Çekim listesi: her çekim anlatımdaki bir kelimede başlar ve sonrakine kadar sürer. d_ ile başlayanlar 2D (compose çizer), gerisi 3D."""
import json, os, re
HERE = os.path.dirname(os.path.realpath(__file__))
VO = json.load(open(os.path.join(HERE, "../../../stories/market-tricks/audio/vo.json")))
INTRO = {l["i"]: l for l in json.load(open(os.path.join(HERE, "../../../stories/market-tricks/audio/vo_intro.json")))}      # konuyu söyleyen giriş cümleleri: "i0", "i1"


def norm(w): return re.sub(r"[^a-z0-9]", "", w.lower())
def at(line, word=None, nth=1, end=False):
    """Time of a word in a narration line (or of the line itself)."""
    L = INTRO[line] if isinstance(line, str) else VO[line]
    if word is None: return L["end"] if end else L["start"]
    k = 0
    for w, a, b in L["words"]:
        if norm(w) == norm(word):
            k += 1
            if k == nth: return b if end else a
    raise KeyError((line, word, nth, [w[0] for w in L["words"]]))


# name, line, word, lead seconds (cut this much before the word), nth
FPS24 = {"n_tag", "s_tag", "e_smile"}      # hızlı kamera: her kare render edilir
# Son render iki parti: a = kullanıcının 27 Aralık notlarından etkilenmeyenler, b = kasa + giriş (yeni binalar) ve kapanış
BATCH_B = set("e_enter e_cart e_smile e_basket R_again R_bask z_pocket h_total h_wallet h_haul h_boss h_crowd c_queue c_bored c_wall c_total c_had c_back R_music R_ceil R_total R_five R_how R_list R_mother R_even z_won z_treat z_you z_paying o_end i_open o_sub".split())
DONE = {"n_tag", "n_joy", "y_flour", "n_aisle", "n_toss"}      # stil testinde son kalitede çıktı
CUTS = [
    ("i_open", "i0", None, 9, 1), ("d_t1", "i0", "tricks", .10, 1), ("d_t2", "i0", "make", .05, 1), ("d_t3", "i0", "spend", -.12, 1), ("d_t4", "i1", None, .08, 1),
    ("h_total", 0, None, .5, 1), ("h_wallet", 1, None, .25, 1), ("d_list", 2, None, .2, 1), ("h_haul", 3, None, .1, 1), ("d_list2", 4, None, .1, 1), ("h_boss", 5, None, .1, 1), ("h_crowd", 5, "store", .3, 1), ("d_rewind", 6, None, .1, 1),
    ("e_enter", 7, None, .5, 1), ("e_cart", 8, None, .45, 1), ("e_smile", 9, None, .15, 1), ("e_basket", 10, None, .3, 1), ("d_forty", 11, None, .15, 1), ("d_study", 11, "went", .3, 1),
    ("n_aisle", 12, None, .85, 1), ("n_tag", 12, "look", .35, 1), ("n_joy", 13, None, .15, 1), ("d_hat", 14, None, .55, 1), ("d_brain", 15, None, .1, 1), ("d_cents", 16, None, .1, 1), ("n_penny", 17, None, .15, 1), ("n_round", 18, None, .15, 1), ("n_toss", 19, None, .35, 1),
    ("y_flour", 20, None, .55, 1), ("y_front", 20, "right", .15, 1), ("y_reveal", 21, None, .15, 1), ("d_estate", 22, None, .1, 1), ("d_moved", 22, "researchers", .5, 1), ("y_low", 23, None, .15, 1), ("y_sad", 24, None, .1, 1), ("y_look", 25, None, .1, 1), ("y_grab", 26, None, .15, 1),
    ("l_glow", 27, None, .65, 1), ("l_sign", 28, None, .1, 1), ("l_flat", 29, None, .15, 1), ("l_think", 30, None, .15, 1), ("l_only", 31, None, .3, 1), ("l_take", 32, None, .2, 1), ("d_never", 33, None, .4, 1), ("d_limit", 34, None, .1, 1), ("d_go", 34, "sign", .3, 1), ("l_zero", 35, None, .15, 1), ("d_gone", 36, None, .15, 1),
    ("s_duck", 37, None, .85, 1), ("s_turn", 38, None, .55, 1), ("d_diet", 39, None, .1, 1), ("d_pepper", 40, None, .1, 1), ("s_tag", 41, None, .15, 1), ("d_unit", 41, "unit", .45, 1), ("d_flex", 42, None, .1, 1), ("s_love", 43, None, .3, 1),
    ("m_far", 44, None, .7, 1), ("m_walk", 44, "everybody", .3, 1), ("d_map", 45, None, .1, 1), ("m_back", 46, None, .15, 1), ("m_fish", 47, None, .5, 1), ("m_price", 48, None, .2, 1), ("m_honest", 49, None, .1, 1), ("m_batt", 50, None, .15, 1),
    ("c_queue", 51, None, .85, 1), ("c_bored", 51, "tired", .35, 1), ("d_uk", 52, None, .1, 1), ("d_proof", 52, "perfect", .75, 1), ("c_wall", 53, None, .3, 1), ("c_total", 54, None, .5, 1), ("c_had", 55, None, .15, 1), ("c_back", 56, None, .2, 1), ("c_bye", 57, None, .4, 1),
    ("r_curb", 58, None, .95, 1), ("r_ring", 59, None, .95, 1), ("r_mom", 60, None, .15, 1), ("r_say", 61, None, .15, 1), ("r_bin", 62, None, .1, 1), ("d_rules", 63, None, .3, 1), ("r_up", 65, None, .6, 1),
    ("R_again", 66, None, .8, 1), ("R_bask", 67, None, .2, 1), ("R_spr", 68, None, .5, 1), ("R_flour", 69, None, .15, 1), ("R_music", 70, None, .4, 1), ("d_slow", 71, None, .1, 1), ("R_walk", 71, "so", .15, 1), ("R_sugar", 72, None, .15, 1), ("d_sugar", 72, "usually", .7, 2), ("R_eggs", 73, None, .5, 1), ("R_one", 74, None, .15, 1), ("R_mont", 75, None, .15, 1), ("R_long", 75, "then", .45, 1), ("R_fish", 76, None, .8, 1), ("R_eye", 77, None, .4, 1), ("R_ceil", 78, None, .15, 1), ("R_total", 79, None, 1.2, 1), ("R_five", 80, None, .1, 1), ("R_how", 81, None, .7, 1), ("R_list", 82, None, .1, 1), ("R_mother", 83, None, .1, 1), ("R_even", 84, None, .1, 1),
    ("z_won", 85, None, .8, 1), ("z_treat", 85, "saved", .25, 1), ("z_you", 86, None, .9, 1), ("d_aus", 87, None, .1, 1), ("d_reinv", 88, None, .1, 1), ("z_paying", 89, None, .1, 1), ("z_pocket", 90, None, .15, 1),
    ("o_cake", 91, None, 1.1, 1), ("o_mom", 92, None, 1.2, 1), ("o_bag", 93, None, .8, 1), ("o_end", 94, None, -1.6, 1), ("o_sub", 94, None, -5.6, 1)]
ORDER = [c[0] for c in CUTS]
FPS = 24


def build():
    st = [max(0.0, round((at(l, w, n) - ld) * 12) / 12) for _, l, w, ld, n in CUTS]; total = round((VO[-1]["end"] + 14.0) * 12) / 12; out = {}
    for i, (n, *_ ) in enumerate(CUTS):
        e = st[i + 1] if i + 1 < len(st) else total; assert e - st[i] >= 0.5, (n, st[i], e); out[n] = (st[i], round(e - st[i], 4))
    return out, total


T, TOTAL = build()
def start(n): return T[n][0]
def dur(n): return T[n][1]
if __name__ == "__main__":
    a = sum(d for n, (s, d) in T.items() if n[:2] != "d_"); b = sum(d for n, (s, d) in T.items() if n[:2] == "d_")
    for n, (s, d) in T.items(): print("%-9s %6.2f %5.2f" % (n, s, d))
    print("toplam %.1f sn, 3D %.0f sn = %d kare (12 kare/sn), 2D %.0f sn, %d çekim" % (TOTAL, a, a * 12, b, len(T)))
