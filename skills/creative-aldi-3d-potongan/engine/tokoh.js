// Tokoh orisinal: tubuh kapsul, kepala bulat, mata besar. Digerakkan lewat daftar adegan: [detik, 'pose', x, z, arah, lamaJalan?]
import * as THREE from 'three';import {clamp,ss,rng} from './util.js';
// condong badan, tunduk kepala, toleh kepala, lengan kiri [x,z,siku], lengan kanan [x,z,siku], suasana hati -1..1
export const POSE={
 diam:[0,.05,.15,-.1,-.16,-.25,-.1,.16,-.25,.2],sedih:[.12,.36,.2,-.05,-.12,-.15,-.05,.12,-.15,-1],pikir:[.05,.15,.2,-.1,-.16,-.25,-2.35,.12,-2.15,-1],
 gali:[.3,.3,0,-1,.34,-.1,-1,-.34,-.1,.1],pegang:[.08,.1,0,-1.25,.12,-.45,-1.25,-.12,-.45,.2],girang:[-.05,-.1,0,-.1,-2.5,-.3,-.1,2.5,-.3,1],
 tengok:[.38,.45,0,-.3,-.2,-.3,-.3,.2,-.3,-.6],angkat:[-.08,-.3,0,-2.5,-.15,-.3,-2.5,.15,-.3,.2],tuang:[.22,.3,0,-1.15,.02,-.5,-1.15,-.02,-.5,.1],
 tunjuk:[0,.05,.3,-.1,-.16,-.25,-1.45,.35,-.1,.3],pasrah:[0,-.05,.1,-.5,-.5,-1.3,-.5,.5,-1.3,.6],cemas:[.1,.3,.25,-.9,.1,-1.5,-.9,-.1,-1.5,-1],bangga:[-.05,-.05,.15,-.3,-.75,-1.5,-.3,.75,-1.5,.8],
 dorong:[.35,.1,0,-1.4,.1,-.15,-1.4,-.1,-.15,.1],jongkok:[.35,.35,.1,-.9,.1,-.5,-.9,-.1,-.5,.1]};
export function buat(W,o={}){
 const {std,kotak:box,tabung:cyl,bola:sph,kapsul:cap,tambah:add,grup:G}=W,r=rng(77);
 const skin=std(o.kulit??0xc98a5e,.55),shirt=std(o.baju??0xf2b632,.75),short=std(o.celana??0x2e6b57,.85),hair=std(o.warnaRambut??0x2a1a14,.95),dark=std(0x16110f,.35),wht=std(0xffffff,.3);
 const ch=G(),K={akar:ch},ts=o.tinggi??1;ch.scale.setScalar(.94*ts);const body=G(0,.72,0,ch);add(cap(.2,.32),shirt,0,.33,0,body).scale.set(1.08,1,.82);add(cap(.185,.05),short,0,.03,0,body).scale.set(1.1,1,.85);
 const hd=G(0,.83,0,body);add(cyl(.07,.08,.14,16),skin,0,-.08,0,hd);add(sph(.245,32,24),skin,0,.17,0,hd).scale.set(1,1.04,.95);const gaya=o.rambut||'keriting';
 if(gaya==='keriting'||gaya==='panjang')for(let i=0;i<46;i++){const u=1-i/46*1.05,q=Math.sqrt(Math.max(0,1-u*u)),a=i*2.4,z=Math.sin(a)*q;if(z>.45&&u<.55)continue;add(sph(r.a(.06,.085),10,8),hair,Math.cos(a)*q*.225,.2+u*.215,z*.215-.02,hd)}
 if(gaya==='panjang'){add(cap(.15,.3),hair,0,-.02,-.17,hd).scale.set(1.35,1,.6)}
 if(gaya==='pendek')add(new THREE.SphereGeometry(.262,32,18,0,6.29,0,1.25),hair,0,.18,-.02,hd).rotation.x=-.28;
 if(gaya==='hijab'){const k=std(o.warnaRambut??0x7a3f8f,.85,0,{side:2});add(new THREE.SphereGeometry(.275,36,24,Math.PI*.5+.82,Math.PI*2-1.64),k,0,.17,-.012,hd);add(cap(.17,.05),k,0,-.1,.0,hd).scale.set(1.25,.8,1.1);add(new THREE.SphereGeometry(.277,32,12,0,6.29,0,.78),k,0,.17,-.012,hd)}
 if(gaya==='helm'){const k=std(o.warnaRambut??0xf4c430,.35);add(new THREE.SphereGeometry(.3,36,18,0,Math.PI*2,0,1.45),k,0,.215,-.01,hd);add(cyl(.335,.335,.022,36),k,0,.255,.035,hd);add(new THREE.TorusGeometry(.3,.02,8,30,Math.PI*.8),k,0,.215,-.01,hd).rotation.set(0,Math.PI/2,Math.PI*.1,'YXZ')}
 if(gaya!=='hijab')for(const s of[-1,1])add(sph(.05,14,10),skin,s*.24,.15,0,hd);
 const mata=[-1,1].map(s=>{const e=G(s*.088,.185,.212,hd);add(sph(.043,16,12),wht,0,0,0,e).scale.z=.5;e.userData.p=add(sph(.024,12,10),dark,0,0,.021,e);return e}),alis=[-1,1].map(s=>{const b=add(cap(.013,.075),std(0x2a1a14,.95),s*.09,.27,.222,hd);b.rotation.z=Math.PI/2;return b});add(sph(.036,14,10),skin,0,.125,.245,hd);
 const mulut=add(new THREE.TorusGeometry(.055,.011,8,20,Math.PI),dark,0,.05,.222,hd,false),mO=G(0,.075,.232,hd);add(new THREE.CircleGeometry(.075,24,Math.PI,Math.PI),std(0x7a1f1f,.6,0,{side:2}),0,0,0,mO,false);add(box(.11,.018,.006),wht,0,-.012,.004,mO,false);mO.rotation.x=-.12;
 const limb=(px,py,q,l1,l2,m1,m2,kaki)=>{const a=G(px,py,0,body);add(cap(q,l1-.05),m1,0,-l1/2,0,a);const b=G(0,-l1,0,a);add(cap(q*.86,l2-.05),m2,0,-l2/2,0,b);if(kaki)add(cap(.055,.12),std(0x7a4b2b,.7),0,-l2-.03,.05,b).rotation.x=Math.PI/2;else add(sph(.066,16,12),skin,0,-l2-.02,0,b);return[a,b]};
 const panjang=o.lengan==='panjang'?shirt:skin,aL=limb(-.25,.5,.066,.25,.24,shirt,panjang),aR=limb(.25,.5,.066,.25,.24,shirt,panjang),kk=o.celanaPanjang||gaya==='hijab'?short:skin,lL=limb(-.1,-.03,.08,.3,.32,short,kk,1),lR=limb(.1,-.03,.08,.3,.32,short,kk,1);
 // alat yang dipegang; tampilkan lewat atur(t,{alat:'cangkul'}) . alat sendiri: K.alat.nama = grup di dalam K.badan
 K.badan=body;K.kepala=hd;K.alat={};{const g=K.alat.cangkul=G(0,.5,0,body);add(cyl(.02,.024,1.15,10),W.bh('kayu'),0,-.78,0,g);add(box(.2,.24,.025),W.bh('baja'),0,-1.33,.1,g).rotation.x=1}
 {const g=K.alat.baskom=G(0,.34,.44,body),m=std(0xe58fb0,.45,0,{side:2});add(new THREE.CylinderGeometry(.3,.22,.15,32,1,true),m,0,0,0,g);add(cyl(.22,.22,.015,32),m,0,-.07,0,g);add(cyl(.27,.27,.02,32),std(0xaab4bb,.2),0,.03,0,g);for(let i=0;i<14;i++)add(sph(r.a(.03,.06),10,8),std(0xffffff,.4),r.a(-.19,.19),.05,r.a(-.19,.19),g)}
 let ACT=[[0,'diam',0,-.7,0]];K.main=a=>{for(const x of a)if(!POSE[x[1]])throw Error(`pose '${x[1]}' tidak ada. Pilihan: ${Object.keys(POSE).join(', ')}`);ACT=a.sort((p,q)=>p[0]-q[0]);return K};
 // opsi per frame: gali=[detik tiap cangkulan], alat, getar 0..1, gemetar 0..1, hadap (tambahan toleh)
 K.atur=(t,{gali=[],alat='',getar=0,gemetar=0,tambahY=0}={})=>{let i=0;while(i<ACT.length-1&&t>=ACT[i+1][0])i++;const A=ACT[i],B=ACT[Math.max(0,i-1)],u=ss(0,.38,t-A[0]),pa=POSE[A[1]],pb=POSE[B[1]],q=pa.map((v,j)=>pb[j]+(v-pb[j])*u),nm=A[1],jl=A[5]||0;
  const dekat=Math.hypot(A[2]-B[2],A[3]-B[3])<.35,w=jl?ss(0,jl,t-A[0]):dekat?u:1,ayun=jl&&t-A[0]<jl?Math.sin(t*11)*Math.sin(Math.PI*clamp((t-A[0])/jl))**.4:0;const girang=nm==='girang',lb=girang?Math.sin(t*9)*.22*u:0,hop=girang?Math.abs(Math.sin((t-A[0])*6))*.1*u:0,jk=(pa===POSE.jongkok?u:pb===POSE.jongkok?1-u:0);
  ch.position.set(B[2]+(A[2]-B[2])*w,hop-jk*.3*ts+tambahY,B[3]+(A[3]-B[3])*w);ch.rotation.y=B[4]+(A[4]-B[4])*(dekat||jl?u:1);let d=0;
  if(nm==='gali'&&gali.length){const n=gali.find(s=>t<s+.12)??gali.at(-1),pr=clamp((t-(n-.42))/.42);d=pr<1?-1.5*ss(0,.65,pr)+1.75*ss(.72,1,pr):.25}
  const gt=getar*Math.sin(t*70)*.02+gemetar*Math.sin(t*40)*.03;body.scale.y=1+Math.sin(t*2.4)*.012;body.rotation.x=q[0]+(nm==='gali'?d*.12:0);hd.rotation.set(q[1]+Math.sin(t*1.3)*.03,q[2]+.1*Math.sin(t*.9),Math.sin(t*1.1)*.05);
  aL[0].rotation.set(q[3]+d+gt+ayun*.6,0,q[4]+lb);aL[1].rotation.set(q[5],0,0);aR[0].rotation.set(q[6]+d+gt-ayun*.6,0,q[7]+lb);aR[1].rotation.set(q[8]+(nm==='pikir'?Math.sin(t*13)*.14:0),0,0);if(nm==='diam'||nm==='bangga'){aL[0].rotation.x+=Math.sin(t*1.7)*.05;aR[0].rotation.x+=Math.sin(t*1.7+1)*.05}
  for(const k in K.alat)K.alat[k].visible=alat?k===alat:nm==='gali'&&k==='cangkul';K.alat.cangkul.rotation.x=q[3]+d;K.alat.cangkul.position.z=.02;K.alat.baskom.rotation.x=nm==='tuang'?u*1.15:0;
  lL[0].rotation.set(-hop*3-ayun*.7-jk*1.5,0,-.05);lL[1].rotation.x=hop*6+Math.max(0,ayun)*.8+jk*1.9;lR[0].rotation.set(-hop*3+ayun*.7-jk*1.5,0,.05);lR[1].rotation.x=hop*6+Math.max(0,-ayun)*.8+jk*1.9;
  const m=q[9],sd=clamp(-m),sn=clamp((m-.4)/.5),kd=t%3.1<.12?.1:1;mata.forEach(e=>{e.scale.y=kd;e.userData.p.position.y=-.012*sd});alis.forEach((b,k)=>{b.position.y=.27+sn*.025-.004*sd;b.rotation.z=Math.PI/2-(k?-1:1)*(-.35*sd+.12*sn)});mulut.visible=sn<.4;mulut.rotation.z=sd>.45?0:Math.PI;mulut.position.y=sd>.45?.035:.075;mO.visible=sn>=.4;mO.scale.setScalar(.85+sn*.15);return K};
 return K}
