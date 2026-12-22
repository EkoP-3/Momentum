# Kubo × town-story-engine

[town-story-engine](https://github.com/CocajolaOffical/town-story-engine) (MIT) üzerine Kubo'nun eklentileri.
Motorun kendisi bu depoda değil; `setup.sh` onu indirip yamaları uygular.

| dosya | ne |
|---|---|
| `setup.sh` | motoru sabit commit'te indirir, yamayı + Kubo avatarını ekler, Python ortamını ve Blender köprüsünü kurar |
| `town-story-engine.patch` | motor değişiklikleri: karakter başına yüz seti, Linux'ta tabela yazı tipi, `float` / `glide` hareketleri, `bush` (çalı) objesi, figüranların birbirinin içinden geçmemesi, canlı hareketler (`moves/lively.py`), savrulan ve elde tutulan kamera, hareket bulanıklığı, hızlı poz önizleme (`tools/stickview.py`) |
| `avatar/` | Kubo: turuncu kapüşonlu, lacivert pantolon, yeşil kulaklık, kendi yüz seti |
| `blender_shim.py` | Blender programı yerine `bpy` modülünü çalıştırır; ekran kartsız ortamda EEVEE çökmesin diye kareleri 5'erli parçalarda render eder (`SHIM_STEP=16` sadece önizleme kareleri) |
| `stories/<bölüm>/` | senaryo, kelime zamanları, `mkplan.py` (plan.json üretir) |

Bölüm akışı: `python make_video.py new <ad>` → ses `audio/vo_raw.mp3` → `make_video.py voice <ad> --target 40`
→ `python stories/<ad>/mkplan.py bounce/clips/<ad>/plan.json` → `make_video.py check <ad>` (0 sorun)
→ `python bounce/tools/story_render.py bounce/clips/<ad> --res 720x1280 --samples 12 --jobs 1`
→ motorun tek kelimelik altyazıları yerine `youtube/kubo/edit_lib.py` kurgu katmanı.

Not: kıyafet dokuları Roblox katalog eşyalarından türetilmiştir. Kanalın kimliği Kubo'dur; Builderman kullanılmaz.
