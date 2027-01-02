import * as T from 'three';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {GTAOPass} from 'three/addons/postprocessing/GTAOPass.js';
const Q=new URLSearchParams(location.search),W=+Q.get('w')||720,H=+Q.get('h')||Math.round(W*16/9),NS=+Q.get('s')||12,AO=Q.get('ao')!=='0',SM=+Q.get('sm')||1024;
T.ColorManagement.enabled=true;
// Blender area lamp: cosine falloff limited by its spread; spot: soft edge.
T.ShaderChunk.lights_pars_begin=T.ShaderChunk.lights_pars_begin.replace(/float getSpotAttenuation\([^)]*\)\s*\{[^}]*\}/,`float getSpotAttenuation(const in float coneCosine,const in float penumbraCosine,const in float angleCosine){
 if(penumbraCosine<0.0){float a=max(0.0,angleCosine);float t=sqrt(max(0.0,1.0-a*a))/max(a,1e-3);float c=max(0.0,1.0-t/(-penumbraCosine*10.0));return a*c;}
 return smoothstep(coneCosine,penumbraCosine,angleCosine);}`);
const R=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(W,H);R.toneMapping=T.NoToneMapping;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;document.body.appendChild(R.domElement);
const col=a=>new T.Color().setRGB(a[0],a[1],a[2],T.LinearSRGBColorSpace);
const NOISE=`float h31(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fbm(vec3 p){float s=0.,a=1.,n=0.;for(int i=0;i<5;i++){s+=a*vn(p);n+=a;a*=.5;p=p*2.03+7.1;}return s/n;}`;
const f1=x=>Number(x).toFixed(5),v3=a=>`vec3(${a.slice(0,3).map(f1).join(',')})`;
function proc(m,info){ // Blender's noise / stripe colour ramps
  const g=t=>info.find(n=>n.t===t),r=g('VALTORGB').ramp;let fac;
  if(g('TEX_NOISE')){const s=g('MAPPING').i.find(i=>i[0]==='Scale')[1],k=g('TEX_NOISE').i.find(i=>i[0]==='Scale')[1];fac=`vec3 q=vOb*${v3(s)}*${f1(k)};q+=.7*(vec3(vn(q+13.5),vn(q+31.2),vn(q+57.7))-.5);float fac=fbm(q);`;}
  else fac=`float fac=.5+.5*sin(vOb.x*${f1(info.find(n=>n.n==='Math').i[1][1])});`;
  m.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vOb;').replace('#include <begin_vertex>','#include <begin_vertex>\nvOb=position;');
   s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vOb;\n'+NOISE).replace('#include <color_fragment>',`{${fac}diffuseColor.rgb=mix(${v3(r[0][1])},${v3(r[1][1])},clamp((fac-${f1(r[0][0])})/${f1(r[1][0]-r[0][0])},0.,1.));}`)};
  m.customProgramCacheKey=()=>JSON.stringify(r)+fac;}
function brick(m,b){const [a,c,o,k,w,h,t]=b;m.color.set(0xffffff);m.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vOb;').replace('#include <begin_vertex>','#include <begin_vertex>\nvOb=position;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vOb;\n'+NOISE).replace('#include <color_fragment>',`{vec2 q=vec2(vOb.x+vOb.y,vOb.z)*${f1(k)};float r=floor(q.y/${f1(h)});q.x+=mod(r,2.)*${f1(w*.5)};float i=floor(q.x/${f1(w)});vec2 e=vec2(q.x-i*${f1(w)},q.y-r*${f1(h)});float d=min(min(e.x,${f1(w)}-e.x),min(e.y,${f1(h)}-e.y));diffuseColor.rgb=mix(${v3(o)},mix(${v3(a)},${v3(c)},h31(vec3(i,r,3.))),smoothstep(${f1(t*.7)},${f1(t*1.3)},d));}`)};m.customProgramCacheKey=()=>'brick'+JSON.stringify(b)}
const TX={},tl=new T.TextureLoader();
async function tex(u,alpha){const k=u+alpha;if(!TX[k]){const t=await tl.loadAsync(u);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=8;TX[k]=t}return TX[k]}
const pmrem=new T.PMREMGenerator(R);
async function load(dir){
  const J=await(await fetch(dir+'/scene.json')).json(),B=await(await fetch(dir+'/geo.bin')).arrayBuffer(),sc=new T.Scene(),geo={},mat={};
  const A=J.look.ambient;sc.background=col([.01,.012,.03]);sc.add(new T.HemisphereLight(0,0,0));{const h=new T.HemisphereLight(col([.12,.13,.2]),col([1,.85,.7]),+Q.get('bn')||.9);h.position.set(0,0,1);sc.add(h)}sc.add(new T.AmbientLight(new T.Color(A.color),A.strength*Math.PI*(+Q.get('amb')||.55)));
  const env=pmrem.fromScene(new RoomEnvironment(),.04).texture;sc.environment=env;sc.environmentIntensity=+Q.get('env')||.10;
  for(const k in J.geos){const g=J.geos[k],b=new T.BufferGeometry(),f=(a,n)=>new T.BufferAttribute(new Float32Array(B,a[0],a[1]),n);b.setAttribute('position',f(g.p,3));b.setAttribute('normal',f(g.n,3));if(g.u)b.setAttribute('uv',f(g.u,2));b.setIndex(new T.BufferAttribute(new Uint32Array(B,g.i[0],g.i[1]),1));for(const q of g.g)b.addGroup(q[0],q[1],q[2]);b.computeBoundingSphere();geo[k]=b}
  for(const k in J.mats){const fs=Object.keys(J.mats[k]).map(Number).sort((a,b)=>a-b),st=J.mats[k][fs[0]];let m;const tp=(st.a??1)<1;
    if(st.t==='e'){m=new T.MeshBasicMaterial({color:col(st.e).multiplyScalar(st.es),transparent:tp,opacity:st.a??1})}
    else{m=new T.MeshPhysicalMaterial({color:col(st.c),roughness:Math.max(.05,st.r),metalness:st.m,emissive:col(st.e),emissiveIntensity:st.es,transparent:tp,opacity:st.a,clearcoat:st.cw,clearcoatRoughness:st.cr,specularIntensity:Math.min(1,st.sp*2)});
      if(st.brick)brick(m,st.brick);else if(J.info[k])proc(m,J.info[k]);
      m.userData.maps={};for(const f of fs){const s=J.mats[k][f];if(s.map)m.userData.maps[f]=await tex(dir+'/tex/'+s.map,!!s.amap)}
      const f0=Object.keys(m.userData.maps)[0];if(f0){m.map=m.userData.maps[f0];m.color.set(0xffffff);if(st.em){m.emissiveMap=m.map;m.emissive.set(0xffffff);m.color.setScalar(.35)}if(st.amap){m.alphaTest=.5}else{ m.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <map_fragment>','diffuseColor.rgb*=texture2D(map,vMapUv).rgb;')};m.customProgramCacheKey=()=>'noalpha'}}}
    if(st.t==='p'){m.envMap=env;m.envMapIntensity=st.m>.3?(+Q.get('me')||.8):(+Q.get('env')||.12)}m.side=T.DoubleSide;if(tp)m.depthWrite=false;m.userData.f=fs;mat[k]=m}
  const def=new T.MeshPhysicalMaterial({color:0xcccccc}),ob=[];
  for(const n in J.objs){const o=J.objs[n],F=o.f,me=new T.Mesh(undefined,o.mats.length?o.mats.map(x=>x?mat[x]:def):[def]);me.matrixAutoUpdate=false;me.frustumCulled=true;const em=o.mats.some(x=>x&&J.mats[x][Object.keys(J.mats[x])[0]].t==='e');me.castShadow=o.sh&&!em;me.receiveShadow=!em;me.name=n;sc.add(me);ob.push([me,F])}
  const L=[];J.lights[0].forEach((l,i)=>{const s=l.t==='SPOT',ang=s?l.spot/2:Math.min(1.45,l.spread/2),x=new T.SpotLight(col(l.c),0,0,ang,s?l.blend:1,2);x.matrixAutoUpdate=true;x.userData={i,s,ang,tan:Math.tan(ang)};x.castShadow=l.s;x.shadow.mapSize.set(SM,SM);x.shadow.bias=-.0009;x.shadow.normalBias=+Q.get('nb')||.07;x.shadow.radius=1.5;x.shadow.camera.near=.4;x.shadow.camera.far=60;sc.add(x,x.target);L.push(x)});
  return {J,sc,geo,mat,ob,L};
}
const halton=(i,b)=>{let f=1,r=0;while(i>0){f/=b;r+=f*(i%b);i=Math.floor(i/b)}return r};
const mk=(t)=>new T.WebGLRenderTarget(W,H,{type:t,depthBuffer:true,minFilter:T.LinearFilter,magFilter:T.LinearFilter});
const rt=mk(T.HalfFloatType),acc=mk(T.FloatType),post=mk(T.HalfFloatType);const cam=new T.PerspectiveCamera(40,W/H,.3,200);cam.matrixAutoUpdate=false;
const fs=new T.Mesh(new T.PlaneGeometry(2,2)),fsS=new T.Scene();fsS.add(fs);const oc=new T.OrthographicCamera(-1,1,1,-1,0,1);fs.frustumCulled=false;
const sh=(u,f,o={})=>new T.ShaderMaterial({uniforms:u,vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'varying vec2 v;'+f,depthTest:false,depthWrite:false,...o});
const add=sh({t:{value:rt.texture},k:{value:1/NS}},'uniform sampler2D t;uniform float k;void main(){gl_FragColor=vec4(min(texture2D(t,v).rgb,vec3(40.))*k,1.);}',{blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneFactor,transparent:true});
const aoU={t:{value:acc.texture},a:{value:null},on:{value:0}},cp=sh(aoU,'uniform sampler2D t,a;uniform float on;void main(){vec3 c=texture2D(t,v).rgb;float o=mix(1.,texture2D(a,v).r,on);gl_FragColor=vec4(c*o,1.);}');
const grU={t:{value:post.texture},sat:{value:1},con:{value:0},ex:{value:+Q.get('ex')||1}},gr=sh(grU,`uniform sampler2D t;uniform float sat,con,ex;
vec3 enc(vec3 c){c=max(c,0.);return mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c));}
void main(){vec3 c=enc(texture2D(t,v).rgb*ex);float mx=max(c.r,max(c.g,c.b));c=mx-(mx-c)*sat;float a=1.+con*1.0;c=(c-.5)*a+.5;gl_FragColor=vec4(clamp(c,0.,1.),1.);}`);
const pass=(m,tg)=>{fs.material=m;R.setRenderTarget(tg);R.render(fsS,oc)};
const bloom=new UnrealBloomPass(new T.Vector2(W,H),+Q.get('bl')||.07,.35,1.0);bloom.setSize(W,H);
let ao=null;const M=new T.Matrix4(),M2=new T.Matrix4(),N0=new T.Matrix4();
const lerpM=(a,b,u,o)=>{for(let i=0;i<16;i++)o.elements[i]=a.elements[i]*(1-u)+b.elements[i]*u;return o};const rm=(a,o)=>o.set(...a);
function draw(S,f){const{J,sc}=S;if(MASK){sc.overrideMaterial=new T.MeshBasicMaterial({color:0xffffff,side:T.DoubleSide});sc.background=new T.Color(0)}const t0=performance.now(),C=CAM?{...J.cams[f-1],...CAM}:J.cams[f-1],nx=J.cams[f],hold=!nx||nx.cut!==C.cut;
  for(const k in S.mat){const m=S.mat[k],q=m.userData.maps;if(q){let b=null;for(const g in q)if(+g<=f)b=q[g];if(b&&m.map!==b)m.map=b}
    const g=m.userData.f.filter(x=>x<=f).pop();if(g&&m.userData.f.length>1&&J.mats[k][g].t==='e'){m.color.copy(col(J.mats[k][g].e)).multiplyScalar(J.mats[k][g].es);m.opacity=J.mats[k][g].a??1}}
  for(const[me,F]of S.ob){const q=F[f];me.visible=!!q&&(!ONLY||ONLY.test(me.name));if(q)me.geometry=S.geo[q[0]]}
  R.setRenderTarget(acc);R.setClearColor(0,1);R.clear();R.autoClear=true;
  for(let s=0;s<NS;s++){const u=hold?0:(s+.5)/NS*J_blur;
    for(const[me,F]of S.ob){const q=F[f],p=F[f+1];if(!q)continue;rm(q[1],M);if(u&&p){rm(p[1],M2);const dx=Math.hypot(M2.elements[12]-M.elements[12],M2.elements[13]-M.elements[13],M2.elements[14]-M.elements[14]);if(dx<3)lerpM(M,M2,u,M)}me.matrix.copy(M);me.matrixWorldNeedsUpdate=true}
    rm(C.m,M);if(u&&nx)lerpM(M,rm(nx.m,M2),u,M);
    // lens: aperture radius from focal length / f-stop (metres scaled like Blender: mm/1000)
    const r=Math.sqrt(halton(s+1,2)),th=6.2832*halton(s+1,3),ap=C.dof?C.lens/1000/C.fs/2:0,lx=ap*r*Math.cos(th),ly=ap*r*Math.sin(th);
    N0.makeTranslation(lx,ly,0);cam.matrix.copy(M).multiply(N0);cam.matrixWorld.copy(cam.matrix);cam.fov=C.fov*180/Math.PI;cam.near=.3;cam.setViewOffset(W,H,halton(s+1,2)-.5,halton(s+1,3)-.5,W,H);cam.updateProjectionMatrix();
    const n=cam.near/C.fd,e=cam.projectionMatrix.elements;e[8]+=-lx*e[0]/C.fd;e[9]+=-ly*e[5]/C.fd;cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();cam.matrixWorldInverse.copy(cam.matrixWorld).invert();
    J.lights[f-1].forEach((l,i)=>{const x=S.L[i];rm(l.m,M);const rr=(l.t==='AREA'?l.size/2:l.size)*Math.sqrt(halton(s+1,5)),a=6.2832*halton(s+1,7)+i,ox=rr*Math.cos(a),oy=rr*Math.sin(a);x.position.set(ox,oy,0).applyMatrix4(M);x.target.position.set(ox,oy,-5).applyMatrix4(M);x.color.copy(col(l.c));x.intensity=l.t==='AREA'?l.e/Math.PI*S.k:l.e/(4*Math.PI)});
    R.setRenderTarget(rt);R.setClearColor(0,1);R.render(sc,cam);R.autoClear=false;pass(add,acc);R.autoClear=true}
  if(AO){if(!ao){ao=new GTAOPass(sc,cam,W,H);ao.output=GTAOPass.OUTPUT.Denoise;ao.updateGtaoMaterial({radius:.9,distanceExponent:1,thickness:1,scale:1,samples:12});}ao.scene=sc;ao.camera=cam;cam.clearViewOffset();cam.updateProjectionMatrix();ao.renderToScreen=false;ao.render(R,post,acc,0,false);aoU.a.value=ao.pdRenderTarget.texture;aoU.on.value=+Q.get('aok')||.75}
  pass(cp,post);bloom.renderToScreen=false;bloom.render(R,null,post,0,false);
  grU.sat.value=MASK?1:J.look.sat;grU.con.value=MASK?0:J.look.contrast;pass(gr,null);R.getContext().finish();return performance.now()-t0}
// Kapak için: only=<nesne adı deseni> yalnız o nesneleri çizer, cam=x,y,z,hx,hy,hz,açı kamerayı değiştirir, mb=0 hareket bulanıklığını kapatır
const ONLY=Q.get('only')?new RegExp(Q.get('only')):null,CAM=(()=>{const q=Q.get('cam');if(!q)return null;const[x,y,z,a,b,c,v]=q.split(',').map(Number),m=new T.Matrix4().lookAt(new T.Vector3(x,y,z),new T.Vector3(a,b,c),new T.Vector3(0,0,1)).setPosition(x,y,z);return{m:m.clone().transpose().elements.slice(),fov:v*Math.PI/180,fd:Math.hypot(x-a,y-b,z-c),dof:true}})();
const MASK=Q.get('mask')==='1'; // mask=1: seçili nesneler beyaz, gerisi siyah
let J_blur=Q.get('mb')==='0'?0:.25;const SC={};
window.ready=(async()=>{for(const n of(Q.get('scenes')||'smack').split(',')){SC[n]=await load('ex/'+n);SC[n].k=+Q.get('ak')||1.0}})();
window.shot=async(n,f)=>{const t=draw(SC[n],f);return{t,url:R.domElement.toDataURL('image/png'),err:R.getContext().getError()}};
