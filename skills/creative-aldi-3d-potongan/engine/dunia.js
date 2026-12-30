// Dunia 3D terbelah: tanah berlapis dengan lubang, langit, cahaya, rumah, pohon, dapur. Bidang potong ada di z=0; penonton di z positif.
import * as THREE from 'three';import {clamp,ss,rng,NOISE} from './util.js';
// warna lapisan (nilai linear). halus: 0 berpasir, 1 rapat. batu: [jumlah per meter, kecil, besar]
export const LAPIS={
 humus:{warna:[.115,.060,.030],batu:[45,.015,.045]},tanah:{warna:[.42,.185,.065],batu:[62,.02,.1]},lempung:{warna:[.235,.245,.285],halus:1,batu:[9,.02,.07]},
 pasir:{warna:[.56,.41,.22],batu:[45,.012,.04]},batu:{warna:[.085,.085,.10],batu:[45,.05,.17]},kapur:{warna:[.62,.58,.48],halus:.5,batu:[30,.03,.12]},
 lumpur:{warna:[.10,.085,.06],halus:.8,batu:[8,.02,.05]},aspal:{warna:[.045,.047,.052],halus:.3},beton:{warna:[.34,.33,.31],halus:.6},kerikil:{warna:[.26,.24,.21],batu:[420,.025,.055]}};
export function buat(E,o={}){
 const {ren,G}=E,scene=E.scene,W={THREE,scene,G},C=new THREE.Color(),M=new THREE.Matrix4(),Q=new THREE.Quaternion(),Eu=new THREE.Euler(),V=new THREE.Vector3(),S3=new THREE.Vector3();
 const v3=a=>`vec3(${a.map(x=>x.toFixed(4)).join(',')})`;
 // ---------- bahan
 const std=W.std=(c,r=.6,m=0,x={})=>new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:m,...x});
 W.prosedural=(opts,kode,tonjol=.006,skala=20,U={})=>{const m=new THREE.MeshStandardMaterial(opts),dekl=Object.keys(U).map(k=>`uniform float ${k};`).join('');
  m.onBeforeCompile=s=>{Object.assign(s.uniforms,{uT:G.uT,uKering:G.uKering},U);
   s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vW;').replace('#include <project_vertex>',`#include <project_vertex>
   {vec4 q=vec4(transformed,1.);
   #ifdef USE_INSTANCING
   q=instanceMatrix*q;
   #endif
   vW=(modelMatrix*q).xyz;}`);
   s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vW;uniform float uT,uKering;'+dekl+'float gRough=1.;\n'+NOISE)
   .replace('#include <color_fragment>','#include <color_fragment>\n{vec3 p=vW;vec3 c=diffuseColor.rgb;'+kode+' diffuseColor.rgb=c;}')
   .replace('#include <roughnessmap_fragment>','#include <roughnessmap_fragment>\nroughnessFactor*=gRough;')
   .replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
   {float hh=fbm(vW*${skala.toFixed(2)})*${tonjol.toFixed(4)};vec3 dx=dFdx(-vViewPosition),dy=dFdy(-vViewPosition);vec3 r1=cross(dy,normal),r2=cross(normal,dx);float det=dot(dx,r1);
   vec3 g=sign(det)*(dFdx(hh)*r1+dFdy(hh)*r2);normal=normalize(abs(det)*normal-g);}`)};m.customProgramCacheKey=()=>kode+tonjol+skala;return m};
 const P=W.prosedural;W.bahan={
  tembok:(c=0xe9d3a6)=>P({color:c,roughness:.95},`float n=fbm(p*2.2),f=fbm(p*22.);c*=.80+.28*n;c*=.93+.12*f;float d=smoothstep(.75,.05,p.y+n*.35);c=mix(c,vec3(.33,.24,.15),d*.5);`,.006,26),
  kayu:(c=0x7a4a26)=>P({color:c,roughness:.75},`float n=fbm(vec3(p.x*18.,p.y*1.6,p.z*18.));c*=.55+n*.9;`,.006,20),
  bambu:(c=0xb99a4e)=>P({color:c,roughness:.7},`float n=fbm(p*6.);c*=.6+n*.8;c*=1.-.35*smoothstep(.93,1.,abs(sin(p.y*7.)));`,.003,12),
  genteng:(c=0xc4532a)=>P({color:c,roughness:.8,side:2},`float n=fbm(p*3.),f=fbm(p*30.),k=h31(floor(p*vec3(5.5,4.,4.)));c*=.55+n*.5+k*.28;c*=.85+f*.3;`,.008,24),
  beton:(c=0xa9a59c)=>P({color:c,roughness:.95},`float n=fbm(p*4.),f=fbm(p*28.);c*=.65+n*.45+f*.2;`,.008,22),
  aspal:()=>P({color:0x3c3e42,roughness:.95},`float n=fbm(p*3.),f=h31(floor(p*70.));c*=.7+n*.4+f*.35;`,.008,40),
  air:(c=0x2f8fe6,arah=-1)=>{const m=P({color:c,roughness:.12,transparent:true,opacity:.93,emissive:0x0b4f9e,emissiveIntensity:.35},`float n=fbm(vec3(p.x*9.,p.y*3.${arah<0?'-':'+'}uT*7.,p.z*9.));c=mix(c,c*1.7+.12,smoothstep(.55,.72,n)*.75);`,.004,9),k=[c===0x2f8fe6?0x3a9bf0:c,0x6b4220,0x0b4f9e,0x2a1505].map(h=>new THREE.Color(h));m.keruh=u=>{m.color.copy(k[0]).lerp(k[1],u);m.emissive.copy(k[2]).lerp(k[3],u)};return m},
  baja:()=>std(0xc9ced3,.2,1),kuningan:()=>std(0xd2a24a,.22,1),besi:()=>std(0x4a5058,.45,.7),pvc:()=>std(0xcfd3d4,.5,0,{side:2,envMapIntensity:.55}),kaca:()=>std(0xe6f6ff,.03,0,{transparent:true,opacity:.28,side:2,envMapIntensity:1.6})};
 // ---------- bentuk
 W.kotak=(w,h,d)=>new THREE.BoxGeometry(w,h,d);W.tabung=(a,b,h,n=20,...k)=>new THREE.CylinderGeometry(a,b,h,n,1,...k);W.bola=(r,a=24,b=18)=>new THREE.SphereGeometry(r,a,b);W.kapsul=(r,l)=>new THREE.CapsuleGeometry(r,l,8,18);W.cincin=(r,t,busur=Math.PI*2)=>new THREE.TorusGeometry(r,t,10,40,busur);
 const {kotak,tabung,bola}=W;
 W.tambah=(geo,mat,x=0,y=0,z=0,p=scene,sh=true)=>{const m=new THREE.Mesh(geo,mat);m.position.set(x,y,z);m.castShadow=sh;m.receiveShadow=true;p.add(m);return m};
 W.grup=(x=0,y=0,z=0,p=scene)=>{const g=new THREE.Group();g.position.set(x,y,z);p.add(g);return g};
 W.setengah=(r,mat,n=36)=>{const g=tabung(r,r,1,n,true,Math.PI/2,Math.PI);g.translate(0,-.5,0);mat.side=2;const m=new THREE.Mesh(g,mat);m.receiveShadow=true;return m}; // tabung terbelah, terbuka ke penonton, atasnya di y=0 tinggi 1 ke bawah
 const add=W.tambah,grp=W.grup;
 W.banyak=(geo,mat,n,fn,sh=true)=>{const m=new THREE.InstancedMesh(geo,mat,n);for(let i=0;i<n;i++){const a=fn(i);Eu.set(...(a.r||[0,0,0]));Q.setFromEuler(Eu);M.compose(V.set(...a.p),Q,S3.set(...a.s));m.setMatrixAt(i,M);if(a.c)m.setColorAt(i,C.setHSL(...a.c))}m.castShadow=sh;m.receiveShadow=true;m.frustumCulled=false;scene.add(m);return m};
 // ---------- langit dan cahaya
 const uG={value:0},skyM=new THREE.ShaderMaterial({side:2,depthWrite:false,fog:false,uniforms:{uT:G.uT,uG},vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:NOISE+`varying vec3 d;uniform float uT,uG;void main(){vec3 v=normalize(d);float h=clamp(v.y,0.,1.);vec3 c=mix(vec3(.60,.80,.95),vec3(.10,.33,.74),pow(h,.55));
 vec2 q=v.xz/(v.y+.22);float n=fbm(vec3(q*1.7+vec2(uT*.008,0.),2.)),m=smoothstep(.50,.72,n);float s=fbm(vec3(q*1.7+vec2(.10,.08),2.));
 c=mix(c,mix(vec3(.72,.78,.86),vec3(1.),smoothstep(.75,.45,s)),m*smoothstep(.0,.10,v.y));c=mix(c,mix(vec3(.36,.41,.46),vec3(.62,.67,.71),fbm(vec3(q*1.1,uT*.05)))*.8,uG*.9);if(v.y<0.)c=${o.jauh?'mix(vec3(.55,.76,.92),vec3(.30,.27,.2),smoothstep(-.03,-.2,v.y))':'vec3(.30,.27,.2)'};gl_FragColor=vec4(c,1.);
 #include <colorspace_fragment>
 }`});
 const sky=new THREE.Mesh(bola(o.jauh||90,48,32),skyM);scene.add(sky);scene.fog=o.jauh?new THREE.Fog(0xbfdcf2,o.jauh*.22,o.jauh*.98):new THREE.Fog(0xbfdcf2,22,70);W.langit=sky;
 {const e=new THREE.Scene();e.add(new THREE.Mesh(bola(20,32,16),skyM));scene.environment=new THREE.PMREMGenerator(ren).fromScene(e,.02).texture;scene.environmentIntensity=.55}
 const sun=new THREE.DirectionalLight(0xffeccb,3.3);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{near:1,far:40});sun.shadow.bias=-.0004;sun.shadow.normalBias=.025;sun.shadow.radius=3;scene.add(sun,sun.target);W.matahari=sun;
 const hemi=new THREE.HemisphereLight(0xbfdcff,0x8a6a45,.55);scene.add(hemi);
 W.cuaca=(mendung=0,panas=0)=>{uG.value=mendung;sun.intensity=3.3*(1-.72*mendung)+panas;sun.color.setHex(0xffeccb).lerp(C.setHex(0xffc27a),panas*.6);hemi.intensity=.55+mendung*.35;scene.fog.color.setHex(0xbfdcf2).lerp(C.setHex(0x8b98a3),mendung)};
 W._ikut=(cam,tx,ty)=>{sky.position.copy(cam.position);const w=Math.max(1,(cam.position.z-6)/9);Object.assign(sun.shadow.camera,{left:-6*w,right:6*w,top:6*w,bottom:-6*w});sun.shadow.camera.updateProjectionMatrix();sun.target.position.set(tx,Math.min(.3,ty),-1);sun.position.set(tx-7,Math.min(.3,ty)+10,8)};
 // ---------- tanah
 const jl=o.jalan||0,L=(o.lapisan||[['humus',-.9],['tanah',-3.16],['lempung',-4.96],['pasir',-7.25],['batu',-11]]).map(([n,s,x])=>({nama:n,sampai:s,...LAPIS[n],...x})),dasar=Math.min(L.at(-1).sampai,-11),lub=(o.lubang||[]).map(h=>({atas:0,...h}));W.lubang={};
 W.sorot={};W.airTanah={};const U={};let k='float w=(fbm(vec3(p.x*.7,p.z*.7,3.))-.5)*.4*smoothstep(-.15,-.7,p.y),y=p.y+w,n=fbm(p*3.5),f=fbm(p*17.),hl=0.,q;vec3 e=vec3(0.);c='+v3(L[0].warna)+';hl='+(L[0].halus||0).toFixed(2)+';';
 L.forEach((l,i)=>{const at=i?L[i-1].sampai:9,u='uS'+i;U[u]=W.sorot[l.nama]={value:0};const tepi=l.tegas||L[i-1]?.tegas?.02:.05;if(i)k+=`q=smoothstep(${(at+tepi).toFixed(3)},${(at-tepi).toFixed(3)},y);c=mix(c,${v3(l.warna)}*(${(l.halus||0)>.7?'.9+.12*sin(y*22.+n*5.)':'1.'}),q);hl=mix(hl,${(l.halus||0).toFixed(2)},q);`;
  k+=`e+=vec3(.10,.16,.26)*${u}*smoothstep(${(at+.04).toFixed(3)},${(at-.04).toFixed(3)},y)*smoothstep(${(l.sampai-.04).toFixed(3)},${(l.sampai+.04).toFixed(3)},y);`});
 k+='c*=mix(.62+n*.75,.86+n*.28,hl);c*=mix(.75+f*.5,.92+f*.16,hl);c+=e;float ca=pow(1.-abs(fbm(vec3(p.x*2.2+uT*.12,p.y*2.6-uT*.05,uT*.22))*2.-1.),5.),bs=0.;';
 (o.air||[]).forEach(([nm,atas,bawah,x={}],i)=>{const a='uA'+i,m='uM'+i,kt=(x.kuat??.76).toFixed(2);W.airTanah[nm]={atas:U[a]={value:atas},keruh:U[m]={value:0}};
  k+=`q=smoothstep(${a}+.05,${a}-.05,y)*smoothstep(${(bawah-.04).toFixed(3)},${(bawah+.04).toFixed(3)},y);c=mix(c,mix(vec3(.02,.17,.42),vec3(.17,.10,.04),${m})*(.7+f*.6)+mix(vec3(.25,.6,.85),vec3(.3,.2,.1),${m})*ca*.36,q*${kt});bs=max(bs,q);`});
 k+=`gRough=mix(1.,.28,bs);${o.rumput===false?'':`if(p.y>-.004${jl?`&&p.z<${(-jl).toFixed(3)}`:''}){float g=fbm(vec3(p.x*.9,1.,p.z*.9));c=mix(vec3(.10,.17,.035),vec3(.30,.22,.10),clamp(smoothstep(.52,.68,g)+uKering*.8,0.,1.))*(.6+f*.8);}`}`;
 const soil=W.bahanTanah=P({color:0xffffff,roughness:1},k,.035,9,U),soil2=P({color:0xffffff,roughness:1,side:2},k+' ',.035,9,U);W.bahanTanah2=soil2;
 if(!o.polos){const T=.6,urut=[...lub].sort((a,b)=>a.x-b.x);let x=-20;const bx=(a,b,t,l,z0=0,z1=-T)=>b-a>.001&&t-l>.001&&add(kotak(b-a,t-l,z0-z1),soil,(a+b)/2,(t+l)/2,(z0+z1)/2);
  for(const h of urut){const a=h.x-h.lebar/2,b=h.x+h.lebar/2;bx(x,a,0,dasar);bx(a,b,h.dalam,dasar);if(h.atas<0)bx(a,b,0,h.atas);x=b}bx(x,28,0,dasar);bx(-20,28,0,dasar,-T,-34)}
 for(const h of lub){const r=W.lubang[h.id]={...h};if(h.bulat){const s=W.setengah(h.lebar/2-.01,soil2);s.position.set(h.x,h.atas,h.z||0);s.scale.y=h.atas-h.dalam;scene.add(s);r.dinding=s}
  if(h.tutup!==false){const g=kotak(h.lebar,1,.6);g.translate(0,-.5,0);const p=add(g,soil,h.x,0,-.3);r.isi=y=>{p.visible=y>h.dalam+.02;p.position.y=y;p.scale.y=Math.max(.001,y-h.dalam);if(r.dinding)r.dinding.visible=y<-.02};r.isi(0)}else r.isi=()=>{}}
 const hindar=W.hindar=(x,lbh=.12)=>{for(const h of lub){const d=h.lebar/2+lbh;if(Math.abs(x-h.x)<d)return h.x+(x<h.x?-1:1)*(d+Math.abs(x-h.x)*.4)}return x};
 const bt=rng(11),ba=[];L.forEach((l,i)=>{const at=i?L[i-1].sampai:0,b=l.batu;if(!b)return;const n=Math.min(1600,Math.round(b[0]*(at-Math.max(l.sampai,-10))*3));for(let j=0;j<n;j++){const s=bt.a(b[1],b[2]);ba.push({p:[hindar(bt.a(-7,11)),bt.a(Math.max(l.sampai,-10)+s,at-s-.08),-s*.35],r:[bt.a(0,6),bt.a(0,6),bt.a(0,6)],s:[s*bt.a(1,1.5),s*bt.a(.7,1),s*.8],c:[.08,bt.a(.03,.16),bt.a(.3,.62)]})}});
 if(ba.length&&!o.polos)W.banyak(new THREE.IcosahedronGeometry(1,1),std(0xffffff,.9),ba.length,i=>ba[i]);
 const kebun=o.rumput!==false&&!o.polos,gd=o.gundul||[];
 if(kebun)if(!jl){const r=rng(5);for(let i=0;i<16;i++){const pts=[];let a=hindar(r.a(-4,8),.3),b=-.02;for(let j=0;j<6;j++){pts.push(new THREE.Vector3(a,b,.005));a+=r.a(-.1,.1);b-=r.a(.06,.15)}add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),16,.011,5),std(0x9b7a50,1))}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute([-.016,0,0,.016,0,0,-.011,.5,.05,.011,.5,.05,0,1,.2],3));g.setIndex([0,1,2,2,1,3,2,3,4]);g.computeVertexNormals();
  const m=P({color:0xffffff,roughness:.85,side:2},`c=mix(c,vec3(.50,.37,.13)*(.7+.5*h31(floor(p*9.))),uKering);`,.0001,1),r2=rng(9);
  const buang=(x,z)=>(jl&&z>-jl)||(z>-.72&&lub.some(h=>h.atas===0&&Math.abs(x-h.x)<h.lebar/2+.14))||gd.some(([a,b,c,d])=>x>a&&x<b&&z>c&&z<d);
  W.banyak(g,m,17000,i=>{const e=i<5200;let x,z,n=0;do{x=r2.a(-7,11);z=e?r2.a(-.24,-.01):-Math.pow(r2(),1.4)*9-.1}while(buang(x,z)&&n++<12&&(n<12||e||r2()<.9));const s=buang(x,z)?0:e?r2.a(.08,.2):r2.a(.07,.2);return{p:[x,-.01,z],r:[r2.a(-.35,.35),r2.a(0,6.3),r2.a(-.35,.35)],s:[1,s,1],c:[r2.a(.2,.29),r2.a(.5,.75),r2.a(.16,.33)]}})}
 // ---------- pemandangan
 const B={},bh=n=>B[n]||(B[n]=W.bahan[n]());W.bh=bh;W._tiap=[];
 W.rumah=(HX=-.5,HZ=-4.6,{tembok=0xe9d3a6,pintu=0x2f7f78,genteng=0xc4532a}={})=>{const wl=W.bahan.tembok(tembok),kayu=bh('kayu'),tl=W.bahan.genteng(genteng),FZ=HZ+1.5;add(kotak(5,2.4,3),wl,HX,1.2,HZ);add(kotak(5.3,.16,3.4),bh('beton'),HX,.06,HZ);
  const sl=.62,l=2.25;for(const sd of[1,-1]){const g=grp(HX,3.62,HZ);g.rotation.x=sd*sl;add(kotak(5.7,.05,l),kayu,0,-.04,sd*l/2,g)}
  const tg=new THREE.CylinderGeometry(.105,.12,.36,10,1,true,0,Math.PI);tg.rotateX(Math.PI/2);tg.rotateZ(Math.PI/2);W.banyak(tg,tl,224,i=>{const c=i%28,d=.16+((i/28)|0)*.28;return{p:[HX-2.75+c*.204,3.66-Math.sin(sl)*d,HZ+Math.cos(sl)*d],r:[sl-.05,0,0],s:[1,1,1]}});
  add(tabung(.13,.13,5.75,12),tl,HX,3.68,HZ).rotation.z=Math.PI/2;const gs=new THREE.Shape([new THREE.Vector2(-1.5,0),new THREE.Vector2(1.5,0),new THREE.Vector2(0,1.12)]);for(const s of[-1,1])add(new THREE.ShapeGeometry(gs),std(0xcdb88d,.9,0,{side:2}),HX+s*2.49,2.4,HZ).rotation.y=Math.PI/2;
  add(kotak(.95,1.9,.1),kayu,HX-.95,1.05,FZ+.02);add(kotak(.78,1.74,.08),std(pintu,.6),HX-.95,1.03,FZ+.06);add(bola(.04),std(0xd9b45a,.25,1),HX-.67,1,FZ+.13);
  for(const x of[HX+.75,HX+1.75]){add(kotak(.85,1.05,.1),kayu,x,1.35,FZ+.02);add(kotak(.7,.9,.06),std(0x1b2b33,.08,.3),x,1.35,FZ+.06);for(let j=0;j<5;j++)add(kotak(.7,.025,.04),std(0xf2ead8,.6),x,1+j*.175,FZ+.1)}};
 W.pagar=(x0,x1,z=-3.3)=>{const n=Math.round((x1-x0)/.15),r=rng(x0*10+50);W.banyak(tabung(.04,.045,1.25,8),bh('bambu'),n,i=>({p:[x0+i*.15,.58+r.a(-.06,.06),z],r:[r.a(-.03,.03),0,r.a(-.04,.04)],s:[1,1,1]}));for(const y of[.35,.9])add(tabung(.03,.03,x1-x0,8),bh('bambu'),(x0+x1)/2,y,z+.04).rotation.z=Math.PI/2};
 W.jemuran=(x=2.72,z=-2.1)=>{for(const s of[-.97,.98])add(tabung(.035,.04,1.7,8),bh('bambu'),x+s,.85,z);add(tabung(.008,.008,1.95,5),std(0xeeeeee),x,1.62,z).rotation.z=Math.PI/2;const kn=[];[[-.62,0xf4f0e6,.5,.6],[0,0xb5342c,.55,.85],[.58,0x2a5f9e,.42,.55]].forEach(([d,c,w,h])=>{const g=new THREE.PlaneGeometry(w,h,12,12);g.translate(0,-h/2,0);const m=add(g,std(c,.9,0,{side:2}),x+d,1.62,z);m.userData.b=g.attributes.position.array.slice();kn.push(m)});
  W._tiap.push(t=>kn.forEach((m,j)=>{const a=m.geometry.attributes.position,b=m.userData.b,g=uG.value;for(let i=0;i<a.count;i++){const y=b[i*3+1];a.setZ(i,-y*(.22+g*.25)*Math.sin(t*2.1+j+b[i*3]*5+y*3))}a.needsUpdate=true;m.geometry.computeVertexNormals()}))};
 W.pohon=(daftar)=>{const r=rng(21),lg=new THREE.BufferGeometry();lg.setAttribute('position',new THREE.Float32BufferAttribute([0,0,0,.5,.55,.1,0,1.2,0,-.5,.55,.1],3));lg.setIndex([0,1,2,0,2,3]);lg.computeVertexNormals();for(const[x,z,h]of daftar){add(tabung(.09,.18,h,9),bh('kayu'),x,h/2,z);for(let j=0;j<4;j++)add(tabung(.03,.07,1.4,6),bh('kayu'),x+Math.cos(j*1.7)*.4,h*.86,z+Math.sin(j*1.7)*.4).rotation.set(Math.sin(j*1.7)*.7,0,-Math.cos(j*1.7)*.7)}
  W.banyak(lg,std(0xffffff,.75,0,{side:2}),1300*daftar.length,i=>{const[x,z,h]=daftar[i%daftar.length],a=r.a(0,6.28),u=r.a(-1,1),R=Math.cbrt(r())*1.45,q=Math.sqrt(1-u*u),s=r.a(.13,.26);return{p:[x+Math.cos(a)*q*R*1.15,h+.35+u*R*.75,z+Math.sin(a)*q*R],r:[r.a(0,6),r.a(0,6),r.a(0,6)],s:[s*.7,s,s],c:[r.a(.24,.31),r.a(.5,.7),r.a(.13,.3)]}})};
 W.bukit=(warna=0x4d7a35)=>{const h=P({color:warna,roughness:1},`float n=fbm(p*1.1),f=fbm(p*5.);c*=.35+n*.7+f*.55;`,.5,1.6);for(const[x,z,r,t]of[[-14,-34,15,5.5],[6,-38,18,7.5],[22,-33,13,5]])add(bola(1,48,24),h,x,-.5,z,scene,false).scale.set(r,t,8)};
 W.pisang=(x=-2.75,z=-2.5)=>{for(let j=0;j<8;j++){const g=new THREE.PlaneGeometry(.34,1.5,4,12),a=g.attributes.position;for(let i=0;i<a.count;i++){const y=a.getY(i)+.75,X=a.getX(i);a.setXYZ(i,X*Math.sin(Math.min(1,y/1.5*.94+.06)*Math.PI),y*.92-y*y*.22,y*y*.36+Math.abs(X)*.35)}g.computeVertexNormals();add(g,std(j%2?0x4f9a35:0x3c7f2b,.5,0,{side:2}),x,.75,z).rotation.y=j*.79}add(tabung(.08,.11,.9,10),std(0x7d9a4b,.8),x,.42,z)};
 W.kampung=()=>{W.rumah();W.pagar(-7.4,-3);W.pagar(2.55,7);W.jemuran();W.pohon([[-3.9,-6.5,3.4],[3.6,-6.8,3.7],[6.3,-9,4.2],[-7.2,-9.5,4.4]]);W.bukit();W.pisang()};
 // panggung terpisah jauh di kanan: dapur/meja kerja untuk adegan dekat. Meja setinggi .845
 W.meja=(X=40,lebar=18)=>{add(kotak(lebar,.12,5),std(0xb9835a,.8),X+lebar/2-5,-.03,-.4);add(kotak(lebar,6,.2),P({color:0xe9dcc0,roughness:.9},`float n=fbm(p*1.5);c*=.88+n*.2;if(p.y<1.75){vec2 q=fract(p.xy*3.2);float g=step(.05,q.x)*step(.05,q.y);c=mix(vec3(.75,.72,.65),vec3(.16,.42,.42)*(.85+.3*h31(floor(vec3(p.xy*3.2,1.)))),g);gRough=.35;}`,.001,9),X+lebar/2-5,3,-2.3);add(kotak(lebar,.09,1.3),bh('kayu'),X+lebar/2-5,.8,.15);for(let i=0;i<lebar/2.4;i++)add(kotak(.1,.8,.1),bh('kayu'),X-3+i*2.4,.4,.6);
  for(let x=X-.95;x<X+lebar-6;x+=4.05){add(kotak(.95,.05,.3),bh('kayu'),x,2.35,-2.05);for(let j=0;j<3;j++)add(tabung(.08,.07,.22,18),std([0xd8432f,0xf2b632,0xf3eee0][j],.4),x-.3+j*.3,2.48,-2.05)}return X};
 return W}
