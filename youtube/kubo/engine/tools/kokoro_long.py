"""Uzun videolar için çok sesli anlatım (Kokoro-82M).
python kokoro_long.py script.txt çıktı_klasörü [hız=1.1] [parça i/n]  -> her satır için NNN.wav + NNN.json (kelime zamanları)
python kokoro_long.py script.txt çıktı_klasörü join                  -> vo.wav + vo.json
script.txt satırı: '# bölüm' ya da 'HARF|metin' (K Kubo, M müdür, F balık, W anne, S dolandırıcı, R robot; robot efekti kurguda verilir)."""
import sys, os, re, json
import numpy as np, soundfile as sf
SR = 24000
VOICE = {'K': ('bm_george', 1.0, 1.0), 'M': ('am_michael', 0.96, 1.0), 'F': ('am_puck', 0.80, 1.45), 'W': ('af_heart', 0.95, 1.0), 'S': ('am_fenrir', 1.06, 1.0), 'R': ('bm_george', 0.92, 1.0)}
SAY = {'Kubo': lambda v: '[Kubo](/kˈubQ/)' if v[0] == 'b' else '[Kubo](/kˈubO/)', 'MOOOO': lambda v: '[Moo](/mˈuːuːuːuː/)', 'Ahh': lambda v: '[Ah](/ˈɑːɑːɑː/)'}      # yazıldığı gibi okunmayanlar
GAP, SPEAKER_GAP, SECTION_GAP = 0.20, 0.30, 0.75
def lines(src):
    sec, out = '', []
    for l in open(src):
        l = l.strip()
        if l.startswith('#'): sec = l[1:].strip()
        elif l: out.append((sec, *l.split('|', 1)))
    return out
src, dst = sys.argv[1:3]; os.makedirs(dst, exist_ok=True); L = lines(src)
if sys.argv[3:4] == ['join']:
    au, meta, t, prev = [], [], 0.0, None
    for i, (sec, who, txt) in enumerate(L):
        a, _ = sf.read(f'{dst}/{i:03d}.wav', dtype='float32'); w = json.load(open(f'{dst}/{i:03d}.json'))
        g = 0.3 if prev is None else SECTION_GAP if sec != prev[0] else SPEAKER_GAP if who != prev[1] else GAP
        au.append(np.zeros(int(g * SR), 'float32')); t += int(g * SR) / SR
        meta.append(dict(i=i, sec=sec, who=who, text=txt, start=round(t, 3), end=round(t + len(a) / SR, 3), words=[[x, round(t + s, 3), round(t + e, 3)] for x, s, e in w]))
        au.append(a); t += len(a) / SR; prev = (sec, who)
    au.append(np.zeros(int(1.5 * SR), 'float32'))
    sf.write(f'{dst}/vo.wav', np.concatenate(au), SR); json.dump(meta, open(f'{dst}/vo.json', 'w'), indent=0)
    print('total', round(t + 1.5, 1)); sys.exit()
import torch; torch.set_num_threads(1)
from kokoro import KPipeline
speed = float(sys.argv[3]) if len(sys.argv) > 3 else 1.1
k, n = map(int, sys.argv[4].split('/')) if len(sys.argv) > 4 else (0, 1)
P = {}
for i, (sec, who, txt) in enumerate(L):
    if i % n != k or os.path.exists(f'{dst}/{i:03d}.json'): continue
    v, sp, pitch = VOICE[who]
    p = P.setdefault(v[0], None) or KPipeline(lang_code=v[0], repo_id='hexgrad/Kokoro-82M'); P[v[0]] = p
    au, ws, t = [], [], 0.0
    for k_, f_ in SAY.items(): txt = re.sub(r'\b' + k_ + r'\b', f_(v), txt)
    for r in p(txt, voice=v, speed=speed * sp * (0.4 if 'mˈuːuː' in txt else 1)):
        for tok in r.tokens or []:
            if tok.start_ts is not None and re.search(r'\w', tok.text): ws.append([tok.text, t + tok.start_ts, t + tok.end_ts])
        a = r.audio.numpy(); au.append(a); t += len(a) / SR
    a = np.concatenate(au); q = np.where(np.abs(a) > 0.012)[0]; s0 = max(0, q[0] - 480); a = a[s0:q[-1] + 1440]
    if pitch != 1.0: a = np.interp(np.arange(0, len(a), pitch), np.arange(len(a)), a).astype('float32')
    f = lambda x: max(0, (x - s0 / SR) / pitch)
    sf.write(f'{dst}/{i:03d}.wav', a, SR); json.dump([[w, f(s), f(e)] for w, s, e in ws], open(f'{dst}/{i:03d}.json', 'w'))
