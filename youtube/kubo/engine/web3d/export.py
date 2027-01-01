import numpy as np, json, hashlib, collections, time
OUT=os.environ['XOUT']; os.makedirs(OUT+'/tex',exist_ok=True); NF=int(os.environ.get('XN',len(frames)))
blob=bytearray(); geos={}; objs={}; mats={}; cams=[]; lights=[]; info={}
def put(a):
    o=len(blob); blob.extend(a.tobytes()); return [o,int(a.size)]
def tex(im):
    if im.source=='SEQUENCE':
        q=os.path.join(os.path.dirname(bpy.path.abspath(im.filepath)),'f%04d.png'%scene.frame_current); b=open(q,'rb').read(); n=hashlib.md5(b).hexdigest()[:10]+'.png'; open(OUT+'/tex/'+n,'wb').write(b); return n
    n=hashlib.md5(im.name.encode()).hexdigest()[:10]+'.png'; p=OUT+'/tex/'+n
    if not os.path.exists(p):
        w,h=im.size
        if not w*h: print('EMPTY IMAGE',im.name,im.filepath,im.source); return None
        a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(h,w,4)[::-1]
        from PIL import Image as I; I.fromarray((np.clip(a,0,1)*255+.5).astype('uint8')).save(p)
    return n
def dv(s): v=s.default_value; return [round(float(x),5) for x in v] if hasattr(v,'__len__') else round(float(v),5)
def over(im,skin,key):
    """face decal laid over a plain skin colour (linear rgb) -> one opaque picture"""
    from PIL import Image as I
    b=tex(im)
    if not b: return None
    n='o'+hashlib.md5((b+str([round(x,4) for x in skin])).encode()).hexdigest()[:10]+'.png'; p=OUT+'/tex/'+n
    if not os.path.exists(p):
        a=np.asarray(I.open(OUT+'/tex/'+b).convert('RGBA')).astype(np.float32)/255; k=np.array(skin[:3]); k=np.where(k<=.0031308,k*12.92,1.055*np.maximum(k,0)**(1/2.4)-.055); al=a[...,3:]
        I.fromarray(((a[...,:3]*al+k*(1-al))*255+.5).astype('uint8')).save(p)
    return n
def link(d,m,x):
    if x.type=='TEX_BRICK':
        I=x.inputs; mp=[n for n in m.node_tree.nodes if n.type=='MAPPING']; k=mp[0].inputs['Scale'].default_value[0] if mp else 1.0
        d['brick']=[dv(I['Color1'])[:3],dv(I['Color2'])[:3],dv(I['Mortar'])[:3],k,I['Brick Width'].default_value,I['Row Height'].default_value,I['Mortar Size'].default_value]; return
    if x.type=='MIX':
        im=[n for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image]; c=[i for i in x.inputs if i.type=='RGBA' and not i.is_linked]
        if os.environ.get('XDBG'): print('MIX',m.name,x.blend_type,[(i.name,i.type,i.is_linked and (i.links[0].from_node.name,i.links[0].from_socket.name),dv(i) if not i.is_linked else '') for i in x.inputs if i.enabled],[(n.name,n.image.name,n.image.source) for n in im])
        f=x.inputs[0]
        if im and f.is_linked and f.links[0].from_node.type=='TEX_IMAGE':
            y=f.links[0].from_node; A=x.inputs[6]; k=dv(A) if not A.is_linked else dv(A.links[0].from_node.outputs[0]) if A.links[0].from_node.type=='RGB' else (.8,.6,.45,1)
            d['map']=over(y.image,k,m.name); return
        if x.blend_type=='COLOR' and c: d['c']=[v*.8 for v in dv(c[-1])[:3]]; return
    d['map_node']=x.type
def matstate(m):
    """animated part of a material"""
    d={}
    for n in m.node_tree.nodes:
        if n.type=='BSDF_PRINCIPLED':
            I=n.inputs
            d.update(t='p',c=dv(I['Base Color'])[:3],r=dv(I['Roughness']),m=dv(I['Metallic']),a=dv(I['Alpha']),e=dv(I['Emission Color'])[:3],es=dv(I['Emission Strength']),cw=dv(I['Coat Weight']),cr=dv(I['Coat Roughness']),sp=dv(I['Specular IOR Level']),tr=dv(I['Transmission Weight']))
            for k,q in(('Base Color','map'),('Alpha','amap')):
                if I[k].is_linked:
                    x=I[k].links[0].from_node
                    if x.type=='TEX_IMAGE' and x.image: d[q]=tex(x.image); d['ip']=x.interpolation; d['ex']=x.extension
                    elif q=='map': link(d,m,x)
                    else: d[q+'_node']=x.type
            if I['Emission Color'].is_linked and d.get('map') and I['Emission Color'].links[0].from_node.type=='TEX_IMAGE': d['em']=1
            break
        if n.type=='EMISSION': d.update(t='e',e=dv(n.inputs['Color'])[:3],es=dv(n.inputs['Strength'])); 
    for n in m.node_tree.nodes:
        if n.type in('MIX_SHADER','BSDF_TRANSPARENT'): d['x']=n.type
        if n.type=='MIX_SHADER': d['a']=dv(n.inputs[0])
    d['cull']=m.use_backface_culling; d['br']=getattr(m,'surface_render_method','')
    return d
def dump(m):
    r=[]
    for n in m.node_tree.nodes:
        q={'n':n.name,'t':n.type,'i':[(i.name,dv(i) if hasattr(i,'default_value') and not isinstance(i.default_value,str) else None,[l.from_node.name+'.'+l.from_socket.name for l in i.links]) for i in n.inputs]}
        for k in('operation','use_clamp'): 
            if hasattr(n,k): q[k]=str(getattr(n,k))
        if n.type=='VALTORGB': q['ramp']=[(round(e.position,4),[round(x,4) for x in e.color]) for e in n.color_ramp.elements]; q['ip']=n.color_ramp.interpolation
        r.append(q)
    return r
def geo(o,me):
    n=len(me.vertices); co=np.empty(n*3,np.float32); me.vertices.foreach_get('co',co)
    uv=b''                                                                             # aynı biçimli kol ile bacak kumaşıyla ayrılır
    if me.uv_layers.active: uu=np.empty(len(me.loops)*2,np.float32); me.uv_layers.active.data.foreach_get('uv',uu); uv=np.round(uu,4).tobytes()
    key=hashlib.md5(co.tobytes()+uv+str(len(me.polygons)).encode()+','.join(s.material.name if s.material else '' for s in o.material_slots).encode()).hexdigest()
    if key in geos: return key
    me.calc_loop_triangles(); T=me.loop_triangles; k=len(T); L=np.empty(k*3,np.int32); T.foreach_get('loops',L); Vt=np.empty(k*3,np.int32); T.foreach_get('vertices',Vt)
    mi=np.empty(k,np.int32); T.foreach_get('material_index',mi); nr=np.empty(len(me.loops)*3,np.float32); me.corner_normals.foreach_get('vector',nr)
    od=np.argsort(mi,kind='stable'); mi=mi[od]; L=L.reshape(-1,3)[od].ravel(); Vt=Vt.reshape(-1,3)[od].ravel()
    P=co.reshape(-1,3)[Vt]; N=nr.reshape(-1,3)[L]; U=None
    if me.uv_layers.active: u=np.empty(len(me.loops)*2,np.float32); me.uv_layers.active.data.foreach_get('uv',u); U=u.reshape(-1,2)[L]
    A=np.concatenate([P,N]+([U] if U is not None else []),1).astype(np.float32); W,inv=np.unique(np.round(A,5),axis=0,return_inverse=True); W=W.astype(np.float32)
    g=[]; 
    for m in sorted(set(mi.tolist())): w=np.where(mi==m)[0]; g.append([int(w[0])*3,len(w)*3,int(m)])
    lo,hi=co.reshape(-1,3).min(0),co.reshape(-1,3).max(0)
    geos[key]=dict(p=put(W[:,:3].copy()),n=put(W[:,3:6].copy()),u=put(W[:,6:8].copy()) if U is not None else None,i=put(inv.ravel().astype(np.uint32)),g=g,bb=[lo.tolist(),hi.tolist()]); return key
t0=time.time(); O_K={}
for f in range(1,NF+1):
    scene.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); seen=collections.Counter()
    for i in dg.object_instances:
        o=i.object
        if o.hide_render or o.type not in('MESH','CURVE','FONT'): continue
        seen[o.name]+=1; nm=o.name if seen[o.name]==1 else '%s#%d'%(o.name,seen[o.name])
        M=[round(x,5) for r in i.matrix_world for x in r]
        O=objs.get(nm)
        if O is None: O=objs[nm]=dict(f={},mats=[s.material.name if s.material else None for s in o.material_slots],sh=bool(o.visible_shadow),cam=bool(o.visible_camera))
        og=o.original; still=nm in O_K and og.type=='MESH' and not og.data.shape_keys and not og.data.animation_data and all(m.type in('BEVEL','SUBSURF','SOLIDIFY','WEIGHTED_NORMAL') for m in og.modifiers)
        if still:                                                                      # biçimi değişmeyen eşya: yeri ve canlanan malzemesi (yüz) okunur
            O['f'][f]=[O_K[nm],M]
            for s in o.material_slots:
                m=s.material
                if m is None or f in mats[m.name]: continue
                mats[m.name][f]=matstate(m)                                            # yüz resmi kare başında elle değişir, anahtarı yoktur
            continue
        me=o.to_mesh()
        if me is None or not len(me.polygons): o.to_mesh_clear(); continue
        O['f'][f]=[geo(o,me),M]; O_K[nm]=O['f'][f][0]; o.to_mesh_clear()
        for s in o.material_slots:
            m=s.material
            if m is None: continue
            if m.name not in mats: mats[m.name]={}; info[m.name]=dump(bpy.data.materials[m.name]) if any(n.type in('TEX_NOISE','VALTORGB') for n in m.node_tree.nodes) else None
            if f not in mats[m.name]: mats[m.name][f]=matstate(m.original if hasattr(m,'original') else m) if False else matstate(m)
    c=cam.evaluated_get(dg); cams.append(dict(m=[x for r in c.matrix_world for x in r],fov=c.data.angle,fd=c.data.dof.focus_distance,fs=c.data.dof.aperture_fstop,lens=c.data.lens,dof=c.data.dof.use_dof,cut=frames[f-1].get('cut',0)))
    ll=[]
    for o in scene.objects:
        if o.type=='LIGHT' and not o.hide_render: e=o.evaluated_get(dg); d=e.data; ll.append(dict(n=o.name,t=d.type,m=[x for r in e.matrix_world for x in r],c=list(d.color),e=d.energy,s=d.use_shadow,size=getattr(d,'size',0) if d.type=='AREA' else d.shadow_soft_size,spread=getattr(d,'spread',0),spot=getattr(d,'spot_size',0),blend=getattr(d,'spot_blend',0)))
    lights.append(ll)
for m in mats:                                                              # keep only changes
    p=None
    for f in sorted(mats[m]):
        if mats[m][f]==p: del mats[m][f]
        else: p=mats[m][f]
open(OUT+'/geo.bin','wb').write(blob); json.dump(dict(fps=24,n=NF,geos=geos,objs=objs,mats=mats,cams=cams,lights=lights,info={k:v for k,v in info.items() if v},look={k:LOOK[k] for k in LOOK}),open(OUT+'/scene.json','w'))
print('EXPORT %.1fs geos %d objs %d blob %.1fMB animated mats %s'%(time.time()-t0,len(geos),len(objs),len(blob)/1e6,[m for m in mats if len(mats[m])>1]))
