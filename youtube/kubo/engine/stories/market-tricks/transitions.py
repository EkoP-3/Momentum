"""Hangi çekime hangi geçişle girilir: ad -> (tür, süre, ayar). Yazılmayanlar reyon içi düz kesme."""
TR = {
    "d_t1": ("whip", 0.30, {"d": "r"}), "d_t4": ("whip", 0.34, {"d": "r"}), "h_total": ("whip", 0.36, {"d": "r"}), "o_sub": ("wipe", 0.75, {"ob": "can"}),
    "d_list": ("flip", 0.75, {}), "h_haul": ("page", 0.70, {}), "d_list2": ("slide", 0.50, {}), "h_boss": ("slide", 0.50, {"out": 1}), "d_rewind": ("strip", 0.80, {}), "e_enter": ("match", 0.90, {"a": (1190, 560, 210, 118)}),
    "d_forty": ("whip", 0.45, {"d": "r"}), "d_study": ("push", 0.60, {"d": "r"}), "n_aisle": ("wipe", 0.80, {"ob": "cart"}),
    "d_hat": ("match", 0.95, {"a": (625, 178, 110, 70), "b": (640, 380, 470, 291), "mode": "grow"}), "d_brain": ("push", 0.60, {"d": "r"}), "d_cents": ("push", 0.60, {"d": "d"}), "n_penny": ("page", 0.70, {}), "y_flour": ("whip", 0.50, {"d": "r"}),
    "d_estate": ("flip", 0.70, {}), "d_moved": ("push", 0.60, {"d": "r"}), "y_low": ("whip", 0.50, {"d": "d"}), "l_glow": ("wipe", 0.60, {"ob": "post"}),
    "d_never": ("slide", 0.55, {}), "d_limit": ("push", 0.60, {"d": "r"}), "d_go": ("iris", 0.70, {"a": (950, 420, 60), "b": (640, 260, 212)}), "l_zero": ("wipe", 0.75, {"ob": "cart", "d": "l"}), "d_gone": ("strip", 0.80, {}), "s_duck": ("wipe", 0.75, {"ob": "can"}),
    "d_diet": ("flip", 0.70, {}), "d_pepper": ("push", 0.60, {"d": "d"}), "s_tag": ("page", 0.70, {}), "d_unit": ("match", 0.90, {"a": (588, 333, 520, 322), "b": (640, 360, 1010, 626), "mode": "grow"}), "d_flex": ("push", 0.60, {"d": "r"}), "s_love": ("whip", 0.50, {"d": "l"}),
    "m_far": ("hinge", 0.90, {"style": "fridge"}), "d_map": ("flip", 0.70, {}), "m_back": ("whip", 0.50, {"d": "l"}), "c_queue": ("wipe", 0.65, {"ob": "box"}),
    "d_uk": ("slide", 0.55, {}), "d_proof": ("push", 0.60, {"d": "r"}), "c_wall": ("page", 0.70, {}), "r_curb": ("fade", 0.80, {}),
    "d_rules": ("flip", 0.75, {}), "r_up": ("page", 0.70, {}), "R_again": ("doors", 1.00, {}), "d_slow": ("iris", 0.70, {"a": (814, 343, 88), "b": (280, 400, 172)}), "R_walk": ("whip", 0.50, {"d": "r"}),
    "d_sugar": ("flip", 0.70, {}), "R_eggs": ("page", 0.70, {}), "z_won": ("wipe", 0.60, {"ob": "post", "d": "l"}), "d_aus": ("flip", 0.70, {}), "d_reinv": ("push", 0.60, {"d": "r"}), "z_paying": ("page", 0.70, {}), "o_cake": ("hinge", 1.00, {"style": "home"}),
}
