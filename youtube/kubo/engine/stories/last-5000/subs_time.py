"""Kelime zamanları (sherpa-onnx): python subs_time.py <model klasörü> -> words.json
Ses satır satır çözülür, çıkan kelimeler senaryodaki yazıyla eşlenir; yazım her zaman senaryodan gelir, zaman sherpa-onnx'ten. Eşleşmeyen kelime komşularının arasına dağıtılır."""
import difflib, json, os, re, sys
import sherpa_onnx, soundfile as sf
HERE = os.path.dirname(os.path.realpath(__file__)); AU = os.path.join(HERE, "../../../stories/last-5000/audio"); M = sys.argv[1]
VO = json.load(open(AU + "/vo.json")); a, sr = sf.read(AU + "/vo.flac", dtype="float32")
R = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=M + "/encoder.int8.onnx", decoder=M + "/decoder.int8.onnx", joiner=M + "/joiner.int8.onnx", tokens=M + "/tokens.txt", num_threads=4, model_type="nemo_transducer")
nz = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())  # noqa: E731
out, bad, tot, dif = [], [], 0, []
for L in VO:
    p = .3; s0 = max(0, L["start"] - p); st = R.create_stream(); st.accept_waveform(sr, a[int(s0 * sr):int((L["end"] + p) * sr)]); R.decode_stream(st); r = st.result; W = []
    for tk, t in zip(r.tokens, r.timestamps):
        if tk.startswith((" ", "▁")) or not W: W.append([tk.strip(" ▁"), t + s0])
        else: W[-1][0] += tk
    W = [w for w in W if nz(w[0])]; T = [x for x in L["text"].split() if nz(x)]; n = len(T); at = [None] * n
    for i, j, k in difflib.SequenceMatcher(None, [nz(x) for x in T], [nz(w[0]) for w in W], False).get_matching_blocks():
        for q in range(k): at[i + q] = W[j + q][1]
    miss = [T[i] for i in range(n) if at[i] is None]; tot += n; miss and bad.append((L["i"], miss, " ".join(w[0] for w in W)))
    old = L["words"] if len(L["words"]) == n else None
    for i in range(n):
        if at[i] is None:
            if old: at[i] = old[i][1]
            else: l = at[i - 1] if i else L["start"]; h = next((v for v in at[i + 1:] if v is not None), L["end"]); at[i] = l + (h - l) / 2 if i else L["start"]
        elif old: dif.append(at[i] - old[i][1])
        at[i] = max(at[i], at[i - 1] + .04) if i else max(L["start"] - .05, at[i])
    out.append(dict(i=L["i"], who=L["who"], start=L["start"], end=L["end"], words=[[T[i], round(at[i], 3), round(at[i + 1] if i + 1 < n else L["end"], 3)] for i in range(n)]))
json.dump(out, open(HERE + "/words.json", "w"), indent=0); dif.sort()
print(len(out), "satır", tot, "kelime; eşleşmeyen", sum(len(b[1]) for b in bad)); [print(b) for b in bad]; dif and print("eski zamana göre fark: ortanca %.3f  %%5 %.3f  %%95 %.3f" % (dif[len(dif) // 2], dif[len(dif) // 20], dif[-len(dif) // 20]))
