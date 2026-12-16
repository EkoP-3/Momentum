---
name: blender-3d-gpu
description: Blender (bpy) ile blok/Roblox tarzı 3D karakter, sahne ve animasyon kurup ekran kartıyla (EEVEE veya Cycles GPU) render etmek için. Bir görseli, fikri ya da karakteri 3D'ye dökmek, poz vermek, kamera/ışık kurmak, kare veya video çıkarmak istendiğinde kullan.
---

# Blender 3D + GPU

Kütüphane: `lib/blox3d.py` (yalnızca `bpy` + `mathutils`). Örnek: `lib/example_scene.py`.

## Çalıştırma
- Gerçek Blender (önerilen, GPU'lu makine): `blender -b --python sahne.py -- <argümanlar>`
- Python modülü: `pip install bpy` → `python sahne.py -- <argümanlar>` (ekran kartı sürücüsü yoksa işlemciye düşer, yavaştır).
- Örnek: `blender -b --python lib/example_scene.py -- out still EEVEE` · `-- out anim CYCLES`

## GPU
- **EEVEE**: gerçek Blender'da kendiliğinden ekran kartında çalışır, ayar gerekmez. En hızlısı; blok tarzı için yeterli.
- **Cycles**: `B.use_gpu()` OPTIX → CUDA → HIP → ONEAPI → METAL sırasıyla dener, bulamazsa CPU. Gerçekçi ışık/yansıma gerekirse.
- Kontrol: `blender -b --python-expr "import gpu; print(gpu.platform.renderer())"` — "llvmpipe"/"software" görünürse sürücü sorunu.
- Tipik hız (720x1280): EEVEE GPU 0,3–2 sn/kare; Cycles GPU 64 örnek 2–10 sn/kare; CPU bunun 10–50 katı.

## API özeti (`import blox3d as B`)
| Fonksiyon | İş |
|---|---|
| `reset()` | Boş sahne + gökyüzü |
| `use_gpu()` | Cycles için GPU seç, adını döndür |
| `blocky_character(name, loc, yaw, shirt, pants, skin, face=png, scale)` | Klasik blok avatar (boy ~5 birim); yaw 0 = kameraya (-Y) bakar |
| `pose(ch, arm_l, arm_r, leg_l, leg_r, head_turn, head_nod, frame=None)` | Eklem açıları (derece); `frame` ile anahtar kare |
| `walk_cycle(ch, start, end, step, swing)` · `move(obj, frame, loc, yaw)` | Yürüme ve yer değiştirme animasyonu |
| `box(name, loc, size, color, bevel, parent)` | Temel yapı taşı (parent varsa loc yereldir) |
| `block_house`, `block_tree`, `ground`, `sky` | Hazır dekor |
| `sun`, `three_point_light`, `camera(loc, target, lens)`, `aim` | Işık ve kamera |
| `render_still(path, res, engine, samples)` · `render_frames(folder, start, end, ...)` | PNG kare / kare dizisi |
| `save_blend(path)` | Sahneyi .blend olarak kaydet (Blender'da açıp elle düzenlemek için) |

Kareleri videoya çevirmek: `ffmpeg -framerate 24 -i frames/%04d.png -c:v libx264 -pix_fmt yuv420p out.mp4`

## Görselden 3D'ye iş akışı
1. Referansı incele: oranlar (kafa/gövde/kol), renkler (hex), aksesuarlar, yüz.
2. Yüzü şeffaf PNG olarak hazırla (yüz düzlemi kafanın önüne yapışır: `face=`).
3. `blocky_character` + gerekiyorsa `box` ile aksesuar (şapka, kulaklık…) ekle; parent = ilgili eklem (`bpy.data.objects[ch["_P"]["head"]]`).
4. Düşük çözünürlükte (360x640, EEVEE) test karesi al, karşılaştır, düzelt; sonra tam çözünürlük.
5. Kenar yumuşaklığı: `bevel` (0 = keskin Roblox klasik, 0.1–0.3 = yumuşak oyuncak görünümü).

## Tuzaklar
- `box(..., parent=X)` konumu X'e göre yereldir; dünya konumu için parent vermeden oluştur.
- Dikey video için kamera dar görür: grup çekimlerinde `lens` 28–35 kullan, karakterleri yakın diz.
- Doku keskin piksel görünsün diye `interpolation = "Closest"` kullanılır.
- Başka oyunların karakter/asset'lerini birebir kopyalama; tarzı al, tasarım senin olsun.
