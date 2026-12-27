"""Anne ve baba da Kubo'nun gerçek Roblox yüz setini kullansın: kubo_k/faces kopyalanır."""
import glob, os, shutil
A = os.path.expanduser("~/town-story-engine/assets/avatars_classic/")
for who in ("kubo_dad", "kubo_mom"):
    os.makedirs(A + who + "/faces", exist_ok=True)
    for p in glob.glob(A + "kubo_k/faces/*.png"):
        shutil.copy(p, A + who + "/faces/")
print("yüzler hazır")
