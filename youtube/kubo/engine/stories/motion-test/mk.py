import json,os
H=os.path.dirname(os.path.abspath(__file__))
B=[];T=[];t=0
def beat(name,dur,blur=0.4,**k):
    global t
    k.setdefault("set",os.environ.get("SET","park")); k.setdefault("life",[0,0])
    B.append(dict(text="x%d"%len(B),name=name,blur=blur,**k)); T.append(t); t+=dur
run=dict(place={"kubo":[7,0,90]},shots=[dict(on="kubo",size=0.42,az=62,world_az=False,move="hold",amount=0,follow=0.35)])
run["shots"]=[dict(on="kubo",size=0.42,az=0,world_az=True,move="hold",amount=0,follow=0.35)]
face=dict(who="kubo",do="face",face="shock",at=0)
beat("old_run",1.9,blur=0,do=[face,dict(who="kubo",do="run",to=[-9,0],at=0.3,stop=True)],**run)
beat("new_dash",1.9,do=[face,dict(who="kubo",do="dash",to=[-9,0],at=0.0)],**run)
two=dict(place={"kubo":[2.2,0,20],"kai":[-5,1,-20]},do=[dict(who="kubo",do="pose",pose="point",at=0.4,face="smug"),dict(who="kai",do="shock",at=1.5)])
beat("old_cut",2.2,blur=0,shots=[dict(on="kubo",size="medium",az=15,move="push"),dict(on="kai",at=1.3,size="medium",az=-15,move="push")],**two)
two["do"][0]=dict(two["do"][0],antic=True)
beat("new_whip",2.2,shots=[dict(on="kubo",size="medium",az=15,move="push",handheld=1.0),dict(on="kai",at=1.3,size="medium",az=-15,move="push",via="whip",handheld=1.0)],**two)
beat("sneak",2.3,place={"kubo":[4,0,90]},do=[dict(who="kubo",do="face",face="sus",at=0),dict(who="kubo",do="sneak",to=[-6.5,0],at=0.0)],shots=[dict(on="kubo",size=0.42,az=35,world_az=True,move="hold",amount=0,follow=0.35)])
beat("stumble",1.6,place={"kubo":[4,0,90]},do=[dict(who="kubo",do="walk",to=[1.5,0],at=0,stop=False),dict(who="kubo",do="stumble",dist=4,at=0.45)],shots=[dict(on="kubo",size=0.42,az=25,world_az=True,move="hold",amount=0,follow=0.35)])
beat("push",2.0,place={"kubo":[4,0,90]},props=[dict(prop="medical_cabinet",name="box",pos=[0.9,0,0],yaw=0)],do=[dict(who="kubo",do="face",face="pain",at=0),dict(who="kubo",do="push_along",to=[-3,0],prop="box",at=0.2)],shots=[dict(on="kubo",size=0.42,az=20,world_az=True,move="hold",amount=0,follow=0.35)])
beat("throw",2.0,place={"kubo":[3.3,0,90],"kai":[-3.3,0,-90]},do=[dict(who="kubo",do="throw",item="ITEM",to="kai",at=0.8,face="happy"),dict(who="kai",do="face",face="happy",at=1.3)],shots=[dict(on=["kubo","kai"],size=0.35,az=0,world_az=True,move="hold",amount=0,handheld=0.6)])
for st in ("groove","floss","robot","spin"):
    beat("dance_"+st,2.0,place={"kubo":[0,0,0]},do=[dict(who="kubo",do="dance",style=st,at=0,face="joy")],shots=[dict(on="kubo",size=0.42,az=12,move="push",amount=0.1)])
beat("laugh",2.0,place={"kubo":[0,0,0]},do=[dict(who="kubo",do="laugh",at=0.1)],shots=[dict(on="kubo",size="medium",az=30,move="push",amount=0.1,handheld=0.8)])
beat("panic",2.2,place={"kubo":[0,0,0]},do=[dict(who="kubo",do="panic",at=0.0,reach=2.2)],shots=[dict(on="kubo",size=0.36,az=0,world_az=True,move="hold",amount=0)])
beat("handshake",1.8,place={"kubo":[2.1,0,90],"kai":[-2.1,0,-90]},do=[dict(who="kubo",do="handshake",to="kai",at=0.5)],shots=[dict(on=["kubo","kai"],size=0.42,az=20,world_az=True,move="push",amount=0.1)])
beat("shove",1.8,place={"kubo":[2,0,90],"kai":[-1.2,0,-90]},do=[dict(who="kubo",do="shove",to="kai",dist=2.6,at=0.6)],shots=[dict(on=["kubo","kai"],size=0.28,az=15,world_az=True,move="hold",amount=0,handheld=0.8)])
beat("drag",2.0,place={"kubo":[1,0,90],"kai":[4,0,90]},do=[dict(who="kubo",do="face",face="happy",at=0),dict(who="kubo",do="drag",target="kai",to=[-6,0],at=0.1)],shots=[dict(on=["kubo","kai"],size=0.38,az=15,world_az=True,move="hold",amount=0,follow=0.35)])
beat("track",2.2,place={"kubo":[14,-7,90],"kai":[18.5,-6.2,90]},do=[dict(who="kubo",do="face",face="scream",at=0),dict(who="kubo",do="run",to=[-24,-7],at=0.0),dict(who="kai",do="face",face="angry",at=0),dict(who="kai",do="run",to=[-20,-6.2],at=0)],shots=[dict(on="kubo",size="medium",track="front"),dict(on="kubo",at=1.1,size=0.42,track="side",via="whip")])
s=json.dumps(dict(cast={"kubo":"kubo","kai":"kai"},blur=0.4,beats=B)).replace("ITEM",os.environ.get("ITEM","soccer_ball"))
open(H+"/plan.json","w").write(s)
json.dump(dict(words=[b["text"] for b in B],times=[[x,x+.2] for x in T],duration=t),open(H+"/timings.json","w"))
print(len(B),t,[b["name"] for b in B])
