import sys,os
p=os.path.expanduser('~/town-story-engine/bounce/render/blender_render.py'); src=open(p).read()
a='bpy.ops.render.render(animation=True)'; assert src.count(a)==1
src=src.replace(a,'exec(compile(open(os.environ["XF"]).read(),os.environ["XF"],"exec"))')
g={'__name__':'__main__','__file__':p}; sys.argv[0]=p; exec(compile(src,p,'exec'),g)
