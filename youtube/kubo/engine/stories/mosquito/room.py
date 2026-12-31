"""Savaş alanı: Kubo'nun yatak odası (snack-3am yatağı) + zemin altı taban (döşeme aralığından ışık sızmasın)."""
import snack_rooms as R
from snack_rooms import S, P


def build(lk):
    R.bed(lk); S.box("mq_sub", (0, 3, -0.45), (30, 22, 0.5), P("#5a3a22", 0.9), bevel=0); w = P("#365682", 0.9); S.box("mq_w1", (-14.2, 3, 5), (.5, 20, 10.4), w, bevel=0); S.box("mq_w2", (0, 18.5, 5), (30, .5, 10.4), w, bevel=0)
