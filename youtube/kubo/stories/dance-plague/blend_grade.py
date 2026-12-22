"""Ham kareleri motorun renk işlemiyle harmanlar (gün batımı sahneleri aşırı turuncu olmasın).
python blend_grade.py CLIP_DIR OUT_DIR   (sonra compose.py OUT_DIR ... ; OUT_DIR içine plan.json ve audio/final_audio.wav da kopyalanır)"""
import sys,os,glob,shutil
from multiprocessing import Pool
from PIL import Image
C,O=[os.path.abspath(x) for x in sys.argv[1:3]]
sys.path.insert(0,C+'/../../tools'); import plan_story
D={0,1,7,21,22,23,24,25,26,27,30,34,35,36}; w={}; src={}
for i,s in enumerate(plan_story.Plan(C).segments()):
    a,b=plan_story.frames_of(s[1],s[2])
    fs=sorted(glob.glob(f'{C}/segs/{i}/frames/*.png'))
    for n in range(a+1,b+1): w[n]=0.12 if i in D else 0.5; src[n]=fs[n-a-1]
def f(n):
    r=Image.open(src[n]).convert('RGB'); g=Image.open(f'{C}/frames/{n:04d}.png').convert('RGB')
    Image.blend(r,g,w[n]).save(f'{O}/frames/{n:04d}.png',compress_level=1)
if __name__=='__main__':
    os.makedirs(O+'/frames',exist_ok=True); os.makedirs(O+'/audio',exist_ok=True); shutil.copy(C+'/plan.json',O); shutil.copy(C+'/audio/final_audio.wav',O+'/audio'); Pool(4).map(f,sorted(w),chunksize=40)
