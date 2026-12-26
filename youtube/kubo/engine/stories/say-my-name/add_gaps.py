"""Sözsüz anlar için boşluk (motor ortak aracı garbo/add_gaps.py ile aynı mantık). python add_gaps.py CLIP_DIR"""
import os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "garbo", "add_gaps.py")).read()
a, b = src.index("GAPS = "), src.index("\nTAIL")
src = src[:a] + 'GAPS = [("quiet.", 1, 0.75), ("gone.", 1, 0.25), ("Kubo.", 3, 0.25), ("mail.", 1, 0.45), ("Walter!", 1, 2.3)]' + src[b:].replace("TAIL = 1.3", "TAIL = 2.9", 1)
exec(src)
