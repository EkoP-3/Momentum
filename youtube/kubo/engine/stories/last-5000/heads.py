"""Karakter başlarının ekrandaki yeri (levhalar başı takip etsin): T3=<three klasörü> python3 heads.py -> heads.json  {çekim: {karakter: [[x, y, r], ...]}} (1280x720)"""
import json, os, sys
HERE = os.path.dirname(os.path.realpath(__file__)); src = open(HERE + "/cutaudit.py").read(); exec(src[:src.index("def info(")].replace("os.path.realpath(__file__)", "HERE + '/x'"))
out = {}; no = []
for n in shots.ORDER:
    if n[0] == "p": continue
    if not os.path.exists(BK % n): no.append(n); continue
    o = {}
    for k, F in enumerate(json.load(open(BK % n))["frames"]):
        for a, v in F["actors"].items():
            l = v["loc"]; s = (v.get("scale") or 1); s = s if isinstance(s, (int, float)) else s[2]; q = proj(F["cam"], [l[0], l[1], l[2] + 4.45 * s]); u = proj(F["cam"], [l[0], l[1], l[2] + 5.2 * s])
            if q and u and -.3 < q[0] < 1.3 and -.3 < q[1] < 1.3: o.setdefault(a, {})[k] = [round(q[0] * 1280), round(q[1] * 720), round(abs(q[1] - u[1]) * 720)]
    out[n] = {a: [v.get(k, 0) for k in range(max(v) + 1)] for a, v in o.items()}
json.dump(out, open(HERE + "/heads.json", "w"), separators=(",", ":")); print("çekim", len(out), "eksik", no, os.path.getsize(HERE + "/heads.json") // 1024, "KB")
for n in ("e_fred", "c_cash", "t_lose", "h_w1"): print(n, {a: v[len(v) // 2] for a, v in out.get(n, {}).items()})
