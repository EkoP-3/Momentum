"""Karakter kontrolü: her karakteri önden, 3/4'ten ve yandan gösteren önizleme klibi kurar.
Kullanım: python tools/lineup.py <isim> [isim...]  ardından: bash tools/preview.sh lineup "0 1 .." çıktı.jpg 8 360"""
import json, os, sys
R = os.environ.get("DEST", os.path.expanduser("~/town-story-engine")); C = os.path.join(R, "bounce", "clips", "lineup"); os.makedirs(C, exist_ok=True)
B = [dict(text="one two three four", set="baseplate", place={"a%d" % i: [0, 0, 0]}, life=[0, 0], look={"base": "day"},
          do=[dict(who="a%d" % i, do="face", face="happy", at=0), dict(who="a%d" % i, do="walk", to=[0, 1.2], at=1.1)],
          shots=[dict(at=t, path=[[t, x, y, 4.2, 0, 0, 3.2, 40, 0], [t + .4, x, y, 4.2, 0, 0, 3.2, 40, 0]]) for t, x, y in ((0, 0, 11), (.4, 7.8, 7.8), (.8, -10.5, 3))]) for i in range(len(sys.argv) - 1)]
json.dump(dict(cast={"a%d" % i: n for i, n in enumerate(sys.argv[1:])}, belly=False, beats=B), open(os.path.join(C, "plan.json"), "w"))
open(os.path.join(C, "story.py"), "w").write('import os, sys\nsys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))\nimport plan_story\nFPS, SEGMENTS, frames_of, build = plan_story.load(os.path.dirname(os.path.abspath(__file__)))\n')
if os.path.exists(os.path.join(C, "timings.json")): os.remove(os.path.join(C, "timings.json"))
