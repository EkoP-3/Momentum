"""1 Mosquito vs Me at 3 AM: süper kahraman savaşı. Hareketin tamamı stage.py içinde (hero.py kuklaları); burası yalnız süre, set ve ışık."""
import importlib.util, os
HERE = os.path.dirname(os.path.realpath(__file__))
sp = importlib.util.spec_from_file_location("qt3", os.path.join(HERE, "..", "quiet-3am", "story.py")); Y = importlib.util.module_from_spec(sp); sp.loader.exec_module(Y)
anim, pose, cam, actor, face = Y.anim, Y.pose, Y.cam, Y.actor, Y.face
ORDER = [("land", 2.5), ("lamp", 3.0), ("suit", 4.25), ("duel", 3.0), ("slowmo", 4.0), ("hits", 3.25), ("bite", 3.25), ("clash", 5.0), ("mom", 1.5), ("smack", 4.5), ("exit", 2.75), ("night", 4.5)]
TEST = [("test", 1.0)]
SETS = {n: "mq_room" for n, _ in ORDER + TEST}
LK = dict(base="hall", exposure=0.0, contrast=0.16, sat=1.08)
MOM = ("mom", "smack", "exit")


def build():
    n = os.environ["SHOT"]; s = anim.Scene("mq_" + n, round(dict(ORDER + TEST)[n] * 24) / 24, SETS[n]); s.look = dict(LK); s.stage = os.path.join(HERE, "stage.py"); s.stage_data = {"shot": n}; s.blur = 0.25
    k = actor(s, "k", "kubo_k", x=0, y=0, yaw=0); k.spring = {}; k.key(0, pose()); face(k, (0, "epic")); cam(s, [[0, 0, 12, 4, 0, 0, 3, 45, 0]])
    if n in MOM: m = actor(s, "m", "mom", x=8, y=0, yaw=0); m.spring = {}; m.key(0, pose())
    return s


if __name__ == "__main__":
    print(" ".join(n for n, _ in ORDER)); print(sum(round(d * 24) for _, d in ORDER), "frames")
