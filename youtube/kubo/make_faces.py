"""Turn face images on white into transparent decals and pack them into an atlas.

Usage: python make_faces.py OUT_DIR name1=path1 name2=path2 ...
Background = near-white region connected to the image border (so enclosed whites
like teeth / eye whites stay opaque). Anti-aliased fringe gets partial alpha.
"""
import sys, os, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

CELL = 512
COLS = 4

out = sys.argv[1]
items = []
for a in sys.argv[2:]:
    name, rest = a.split("=", 1)
    path, _, box = rest.partition("@")
    items.append((name, path, float(box or 0.86)))
os.makedirs(out, exist_ok=True)


def flood_bg(rgb, thresh=200):
    """Boolean mask of light pixels connected to the border (BFS)."""
    light = rgb.min(axis=2) >= thresh
    h, w = light.shape
    bg = np.zeros_like(light)
    stack = [(y, x) for y in (0, h - 1) for x in range(w)] + [(y, x) for x in (0, w - 1) for y in range(h)]
    while stack:
        y, x = stack.pop()
        if 0 <= y < h and 0 <= x < w and light[y, x] and not bg[y, x]:
            bg[y, x] = True
            stack.extend(((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)))
    return bg


def to_decal(path):
    im = Image.open(path).convert("RGB")
    rgb = np.asarray(im).astype(np.float32)
    bg = flood_bg(rgb)
    # grow bg by 1px so the AA ring is treated as fringe
    bgimg = Image.fromarray((bg * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))
    fringe = (np.asarray(bgimg) > 0) & ~bg
    alpha = np.ones(bg.shape, np.float32)
    dark = (255 - rgb.min(axis=2)) / 255.0  # 0 on white, 1 on black
    alpha[bg] = np.clip((dark[bg] - 0.05) * 1.6, 0, 1)
    alpha[fringe] = np.clip(dark[fringe] * 1.3, 0, 1)
    # un-blend white from fringe colours so edges don't glow
    a = np.clip(alpha[..., None], 1e-3, 1)
    col = np.where((bg | fringe)[..., None], np.clip(255 - (255 - rgb) / a, 0, 255), rgb)
    rgba = np.dstack([col, alpha * 255]).astype(np.uint8)
    dec = Image.fromarray(rgba, "RGBA")
    # crop to content, then fit into a square cell with margin
    bbox = dec.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox()
    dec = dec.crop(bbox)
    return dec


def fit(dec, box=0.86):
    cell = Image.new("RGBA", (CELL, CELL), (0, 0, 0, 0))
    s = box * CELL / max(dec.size)
    dec = dec.resize((max(1, int(dec.width * s)), max(1, int(dec.height * s))), Image.LANCZOS)
    # faces sit slightly below centre on a Roblox head
    cell.alpha_composite(dec, ((CELL - dec.width) // 2, (CELL - dec.height) // 2 + int(CELL * 0.03)))
    return cell


names = []
cells = []
for name, path, box in items:
    c = fit(to_decal(path), box)
    c.save(os.path.join(out, f"{name}.png"))
    names.append(name)
    cells.append(c)

rows = (len(cells) + COLS - 1) // COLS
atlas = Image.new("RGBA", (COLS * CELL, rows * CELL), (0, 0, 0, 0))
for i, c in enumerate(cells):
    atlas.alpha_composite(c, ((i % COLS) * CELL, (i // COLS) * CELL))
atlas.save(os.path.join(out, "atlas.png"))
json.dump({"cols": COLS, "rows": rows, "faces": names}, open(os.path.join(out, "atlas.json"), "w"), indent=1)

# preview on skin colour
prev = Image.new("RGBA", atlas.size, (217, 133, 82, 255))
prev.alpha_composite(atlas)
prev.convert("RGB").resize((atlas.width // 2, atlas.height // 2)).save(os.path.join(out, "preview.png"))
print(names, atlas.size)
