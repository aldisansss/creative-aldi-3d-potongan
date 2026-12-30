// Inti: memuat proyek, menjalankan scene.js, kamera, subtitle per kata, dan memotret frame.
import * as THREE from 'three';import * as U from './util.js';import {buat as dunia} from './dunia.js';import {pasang} from './benda.js';import {buat as tokoh} from './tokoh.js';import {pasang as alam} from './alam.js';import {pasang as gedung} from './gedung.js';
export async function mulai(){
 const js=async(f,d)=>{const r=await fetch(f);if(!r.ok){if(d!==undefined)return d;throw Error('file tidak ada: '+f)}return r.json()};
 const PJ=await js('/proyek.json'),KT=await js('/kata.json',{kata:[]}),FPS=PJ.fps||30,DUR=PJ.durasi||10,LB=PJ.lebar||1080,TG=PJ.tinggi||1920;
 const ft=new FontFace('Poppins','url(/assets/fonts/Poppins-Bold.woff2)',{weight:700});await ft.load();document.fonts.add(ft);
 const ren=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});ren.setPixelRatio(1);ren.setSize(LB,TG,false);ren.shadowMap.enabled=true;ren.shadowMap.type=THREE.PCFSoftShadowMap;ren.toneMapping=THREE.ACESFilmicToneMapping;ren.toneMappingExposure=1.02;ren.autoClear=false;document.body.appendChild(ren.domElement);
 const scene=new THREE.Scene(),cam=new THREE.PerspectiveCamera(35,LB/TG,.1,900),G={uT:{value:0},uKering:{value:0}};
 const bersih=s=>s.toLowerCase().replace(/[^\p{L}\p{N}-]/gu,'');
 const cari=(s,n=0)=>{const A=s.split(/\s+/).map(bersih),K=KT.kata.map(w=>bersih(w.t));for(let i=0;i<=K.length-A.length;i++)if(A.every((a,j)=>K[i+j]===a)&&n--===0)return[i,i+A.length-1];throw Error(`"${s}" tidak ada di suara (kemunculan ke-${n+1})`)};
 let W=null,SH=[],guncang=0;const TI=[];
 const E={...U,THREE,scene,cam,ren,G,DUR,FPS,kata:KT.kata,at:(s,n)=>KT.kata[cari(s,n)[0]].a,akhir:(s,n)=>KT.kata[cari(s,n)[1]].b,
  dunia:o=>{W=dunia(E,o);pasang(W,E);W.tokoh=p=>tokoh(W,p);W.kering=u=>{G.uKering.value=u};return W},
  // dunia 3D utuh: E.alam({laut,sungai:{z,lebar,dalam},jalan}) -> W dengan W.alam (tanah, laut, kampung, kota) dan W.gedung (panggung, menara)
  alam:({laut=true,sungai=null,jalan,...o}={})=>{E.dunia({polos:true,jauh:430,lapisan:[['pasir',-1.5],['tanah',-6.2],['batu',-14]],...o});alam(W,E,{laut,sungai,jalan:jalan??(sungai?-24:-19)});gedung(W,E);return W},pantai:o=>E.alam(o),
  // [[mulai, [px,py,pz, tx,ty,tz], [px,py,pz, tx,ty,tz], lurus?], ...] ; tiap shot berakhir saat shot berikutnya mulai
  kamera:a=>{SH=[...a].sort((p,q)=>p[0]-q[0]);if(SH[0][0]>.05)throw Error('shot kamera pertama harus mulai di detik 0');for(const s of SH)if(typeof s[1]!=='function')for(const k of[1,2])if(s[k].length!==6||s[k].some(v=>!Number.isFinite(v)))throw Error('shot kamera butuh 6 angka: posisi x,y,z lalu sasaran x,y,z (detik '+s[0]+')')},
  tiap:f=>TI.push(f),guncang:v=>{guncang+=v}};
 await(await import('/scene.js')).default(E);if(!W)throw Error('scene.js harus memanggil E.alam({...}) atau E.dunia({...})');if(!SH.length)throw Error('scene.js harus memanggil E.kamera([...])');
 // ---- subtitle per kata: 1 sampai 4 kata per kelompok, dipotong di tanda baca
 const O=PJ.subtitle||{},kecil=O.huruf_kecil!==false?s=>s.toLowerCase():s=>s,GR=[];if(O.pakai!==false&&KT.kata.length){const mk=O.kata||3,mh=O.huruf||19;let c=[];const tutup=()=>{if(c.length)GR.push(c);c=[]};KT.kata.forEach(w=>{const n=c.reduce((s,q)=>s+q.t.length+1,0);if(c.length&&(c.length>=mk||n+w.t.length>mh))tutup();c.push(w);if(/[.,?!:;…]["”]?$/.test(w.t))tutup()});tutup()}
 const SB=GR.map((g,i)=>({a:Math.max(0,g[0].a-.04),b:Math.min(g.at(-1).b+.45,GR[i+1]?GR[i+1][0].a-.04:1e9),k:g.map(w=>[kecil(w.t.replace(/[.,:;!…"“”]/g,'')),w.a])}));
 const cc=document.createElement('canvas');cc.width=1080;cc.height=220;const x=cc.getContext('2d'),ct=new THREE.CanvasTexture(cc);ct.colorSpace=THREE.SRGBColorSpace;const hud=new THREE.Scene(),oc=new THREE.OrthographicCamera(-540,540,960,-960,-1,1),cp=new THREE.Mesh(new THREE.PlaneGeometry(1080,220),new THREE.MeshBasicMaterial({map:ct,transparent:true,toneMapped:false,depthTest:false}));cp.position.y=960-(O.posisi||.656)*1920;hud.add(cp);let akhir=null;
 const tulis=t=>{const g=SB.find(g=>t>=g.a&&t<g.b),s=g?g.k.filter(q=>t>=q[1]-.04).map(q=>q[0]).join(' '):'',p=g?g.k.map(q=>q[0]).join(' '):'';if(s===akhir)return;akhir=s;x.clearRect(0,0,1080,220);let u=O.ukuran||82;x.font=`700 ${u}px Poppins`;let w=x.measureText(p).width;if(w>930){u=Math.floor(u*930/w);x.font=`700 ${u}px Poppins`;w=x.measureText(p).width}x.textBaseline='middle';x.shadowColor='rgba(0,0,0,.65)';x.shadowBlur=16;x.shadowOffsetY=5;x.fillStyle='#fff';x.fillText(s,540-w/2,110);ct.needsUpdate=true};
 const gambar=t=>{G.uT.value=t;guncang=0;for(const f of W._tiap)f(t);for(const f of TI)f(t);let i=SH.length-1;while(i&&t<SH[i][0]-1e-4)i--;const s=SH[i],z=SH[i+1]?.[0]??DUR;let u=U.clamp((t-s[0])/Math.max(.01,z-s[0]));const fx=typeof s[1]==='function';u=s[3]||fx?u:u*.3+U.ss(0,1,u)*.7;const k=fx?s[1](u,t):s[1].map((v,j)=>v+(s[2][j]-v)*u),fv=fx?k[6]||s[4]||35:s[4]||35;if(cam.fov!==fv){cam.fov=fv;cam.updateProjectionMatrix()}const gx=Math.sin(t*71)*guncang,gy=Math.sin(t*83+1)*guncang;
  cam.position.set(k[0]+gx,k[1]+gy,k[2]);cam.lookAt(k[3]+gx,k[4]+gy,k[5]);cam.updateMatrixWorld();W._ikut(cam,k[3],k[4],k[5]);tulis(t);ren.clear();ren.render(scene,cam);ren.clearDepth();ren.render(hud,oc);const e=ren.getContext().getError();if(e)throw Error('WebGL error '+e)};
 gambar(0);
 window.shot=(f,q=.94)=>{gambar(f/FPS);return ren.domElement.toDataURL('image/jpeg',q)};
 window.SUBTITLE=SB.map(g=>g.k.map(q=>q[0]).join(' '));window.ADEGAN=SH.map(s=>s[0]);window.TOTAL=Math.round(DUR*FPS);window.siap=true}
