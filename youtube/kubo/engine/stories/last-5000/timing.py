"""Satır seslerini boşluklarla birleştirir: python timing.py <satır klasörü> <çıktı klasörü> -> vo.flac + vo.json"""
import json, os, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.realpath(__file__)); SR = 24000; GAP, SPK, SEC, TAIL = 0.17, 0.20, 0.55, 8.5
# satır başlangıcı -> satırdan ÖNCE eklenen nefes (şaka ve gerilim boşlukları)
EXTRA = {"Okay. Quick": .2, "This is my": .25, "So I flew to Las": .35, "Sir. How much": .45, "All of it.": .55, "All of it?!": .3, "I should probably": .5, "Still in": .6, "Midnight.": .5, "Six hundred?": .45, "He delivered": .35, "Monday. Twenty": .3, "It's growing": .3, "From what": .2, "Final call": .3, "Nineteen": .5, "Twenty-four. You": .5, "Twenty. You": .5, "Sir. You're": .5, "No, thank": .35, "Who let": .35, "Five thousand dollars.": .15, "So, yes.": .2, "Let me explain.": .45, "Huh.": .5, "Honestly,": .15, "Six.": .55, "Six thousand?": .45, "That's one package": .6, "How many is a few?": .3, "A few.": .45, "And they stayed.": .35, "No money": .4, "Put it on": .45, "How much money": .35,
         "Five thousand, a day?": .45, "Total.": .4, "No.": .5, "And then, I see": .5, "I want you to know": .7, "So I push": .35, "Card?": .6, "Card.": .7, "Did you sell": 1.5, "Yes.": .35, "He said no.": .2, "Then where": .45, "Vegas.": .8, "You took": .9, "What's the difference?": .35, "Now, here's": .5,
         "So one of us": .3, "Twelve.": .45, "Twelve?!": .4, "Thousand.": .55, "You can cash": .5, "People love": .2, "My name is": .4, "So if you only": .6}


def lines():
    sec, out = "", []
    for l in open(HERE + "/script.txt"):
        l = l.strip()
        if l.startswith("#"): sec = l[1:].strip()
        elif l: k, r = l.split(":", 1); out.append((sec, *r.split("|", 1), int(k)))
    return out


if __name__ == "__main__":
    src, dst = sys.argv[1:3]; au, meta, t, prev = [], [], 0.0, None
    for sec, who, txt, i in lines():
        a, _ = sf.read(f"{src}/{i:03d}.wav", dtype="float32"); w = json.load(open(f"{src}/{i:03d}.json"))
        r = float(np.sqrt(np.mean(a[np.abs(a) > .01] ** 2))); a = a * min(4, .09 / max(r, 1e-4))
        g = (.25 if prev is None else SEC if sec != prev[0] else SPK if who != prev[1] else GAP) + next((v for k, v in EXTRA.items() if txt.startswith(k)), 0); n = int(g * SR); au.append(np.zeros(n, "float32")); t += n / SR
        meta.append(dict(i=i, sec=sec, who=who, text=txt, start=round(t, 3), end=round(t + len(a) / SR, 3), words=[[x, round(t + s, 3), round(t + e, 3)] for x, s, e in w])); au.append(a); t += len(a) / SR; prev = (sec, who)
    au.append(np.zeros(int(TAIL * SR), "float32")); sf.write(dst + "/vo.flac", np.clip(np.concatenate(au), -1, 1), SR); json.dump(meta, open(dst + "/vo.json", "w"), indent=0)
    s0 = None
    for m in meta:
        if m["sec"] != s0: print(f"{int(m['start']//60)}:{m['start']%60:04.1f}  {m['sec']}"); s0 = m["sec"]
    print("toplam %d:%02d" % divmod(round(t + TAIL), 60))
