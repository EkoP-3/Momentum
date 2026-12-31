"""Bir kanalın son Shorts'larını, kanalın kendi ortancasına göre kaç kat izlendiğiyle sıralar (API ve kredi istemez).
Kullanım: python3 -I kanal_tutanlar.py @capybluh [@baska_kanal ...]"""
import re, statistics, subprocess, sys
MUL = {'': 1, ' thousand': 1e3, 'K': 1e3, ' million': 1e6, 'M': 1e6, ' billion': 1e9, 'B': 1e9}
PAT = r'"accessibilityText":"((?:[^"\\]|\\.)*?), ([\d.,]+)( thousand| million| billion|K|M|B)? views'
for ch in sys.argv[1:]:
    if not re.fullmatch(r'@[\w.\-]+', ch):
        sys.exit('kanal adı @ad biçiminde olmalı: ' + ch)
    h = subprocess.run(['curl', '-sL', '-m', '30', '-H', 'Accept-Language: en', f'https://www.youtube.com/{ch}/shorts'], capture_output=True).stdout.decode(errors='replace')
    v = [(float(n.replace(',', '')) * MUL[u], t) for t, n, u in re.findall(PAT, h)]
    if len(v) < 4:
        print(ch, 'için yeterli video okunamadı'); continue
    med = statistics.median(x for x, _ in v)
    print(f'\n{ch}: son {len(v)} Shorts, ortanca {med:,.0f}')
    for x, t in sorted(v, reverse=True)[:10]:
        print(f'{x / med:5.1f}x {x:>13,.0f}  {t}')
