// Bangunan di dunia utuh: panggung kayu, menara beton (tembok, tangga, jalan landai, lantai tambahan), menara baja, kota kecil.
import * as THREE from 'three';import {clamp,ss,rng,lerp,back} from './util.js';
export function pasang(W,E){
 const {std,kotak:box,tabung:cyl,bola:sph,tambah:add,grup:G,scene,bh}=W,P=W.alam,Gd=W.gedung={},r0=rng(12);
 const jatuh=(t,a,l=.42)=>1-back(clamp((t-a)/l));                    // 1 -> 0 dengan pantulan kecil
 const kayu=W.prosedural({color:0x7d5230,roughness:.8},`float n=fbm(vec3(p.x*9.,p.y*2.2,p.z*9.));c*=.55+n*.85;`,.006,18),kayuTua=W.prosedural({color:0x54331d,roughness:.85},`float n=fbm(vec3(p.x*7.,p.y*3.,p.z*7.));c*=.55+n*.85;`,.006,18);
 const beton=W.prosedural({color:0xa7a196,roughness:.92},`float n=fbm(p*1.3),f=fbm(p*9.);c*=.62+n*.5+f*.22;c=mix(c,vec3(.20,.16,.12),smoothstep(.9,.0,p.y+n*.6)*.45);`,.01,12),betonG=W.prosedural({color:0x7f7d79,roughness:.95},`float n=fbm(p*1.1),f=fbm(p*11.);c*=.65+n*.5+f*.2;`,.008,14);
 const besi=std(0xf3f4f2,.35,.25),tepi=std(0xe0662b,.5);
 Gd.bahan={kayu,beton,betonG,besi,tepi};
 // pagar di sepanjang garis-garis [a,b]
 const pagar=Gd.pagar=(L,induk,{mat=besi,h=1.05,jarak=1.05,tebal=.045,rel=[.42,.74,1.05]}={})=>{const B=[];for(const[a,b]of L){const l=Math.hypot(b[0]-a[0],b[1]-a[1],b[2]-a[2]),n=Math.max(1,Math.round(l/jarak));for(let i=0;i<=n;i++){const u=i/n,q=[lerp(a[0],b[0],u),lerp(a[1],b[1],u),lerp(a[2],b[2],u)];B.push([q,[q[0],q[1]+h,q[2]],tebal])}for(const y of rel)B.push([[a[0],a[1]+y,a[2]],[b[0],b[1]+y,b[2]],tebal*.85])}return P.batang(B,mat,induk)};
 // ---------- panggung kayu; lantai di y=3.4, denah 5.6 x 4.4, tangga di kanan depan
 Gd.panggung=(x=0,z=0,induk=scene)=>{const o=G(x,0,z,induk),H=3.4,bg=[];const bag=(f)=>{const g=G(0,0,0,o);f(g);bg.push(g);return g};
  const X=[-2.6,0,2.6],Z=[-2,2];for(const a of X)for(const b of Z)bag(g=>add(box(.26,a===0?H:6.1,.26),kayu,a,(a===0?H:6.1)/2-.1,b,g));
  bag(g=>P.batang([[[-2.6,2.5,2],[-1.6,3.3,2],.13],[[2.6,2.5,2],[1.6,3.3,2],.13],[[-2.6,2.5,-2],[-1.6,3.3,-2],.13],[[2.6,2.5,-2],[1.6,3.3,-2],.13]],kayu,g));
  bag(g=>P.batang([[[-3,H-.1,2],[3,H-.1,2],.2],[[-3,H-.1,-2],[3,H-.1,-2],.2],[[-2.6,H-.1,-2.3],[-2.6,H-.1,2.3],.2],[[2.6,H-.1,-2.3],[2.6,H-.1,2.3],.2]],kayu,g));
  bag(g=>{for(let i=0;i<17;i++)add(box(.33,.07,4.6),kayu,-2.8+i*.35,H+.05+(i%3)*.006,0,g)});
  bag(g=>pagar([[[-2.75,H+.08,2.15],[1.3,H+.08,2.15]],[[2.75,H+.08,2.15],[2.75,H+.08,-2.15]],[[2.75,H+.08,-2.15],[-2.75,H+.08,-2.15]],[[-2.75,H+.08,-2.15],[-2.75,H+.08,2.15]]],g,{mat:kayu,h:.92,jarak:.42,tebal:.07,rel:[.12,.9]}));
  bag(g=>{for(const s of[-1,1]){const q=G(0,7.05,0,g);q.rotation.x=s*.44;for(let i=0;i<20;i++)add(box(.36,.06,3.1),kayuTua,-3.4+i*.358,0,s*1.5,q)}add(box(7.3,.14,.2),kayuTua,0,7.12,0,g)});
  bag(g=>{const L=[];for(const s of[0,1.05])L.push([[1.5+s,0,4.25],[1.5+s,H+.1,2.2],.09]);for(let i=1;i<10;i++){const u=i/10;L.push([[1.45,u*H,4.25-u*2.05],[2.6,u*H,4.25-u*2.05],.08])}P.batang(L,kayu,g)});
  o.bagian=bg;o.bangun=(t,mulai,jeda=.13)=>bg.forEach((g,i)=>{const a=mulai+i*jeda;g.visible=t>a;g.position.y=jatuh(t,a)*2.2});
  o.ambruk=u=>{o.rotation.set(-.32*u,0,.16*u,'XYZ');o.position.y=-1.15*u};o.tinggi=H+.1;o.naik=u=>[2.02,u*(H+.1),4.25-u*2.05];return o};
 // puing kayu berserakan di tempat panggung
 Gd.puing=(x=0,z=0,n=34,induk=scene)=>{const r=rng(5);const L=[];for(let i=0;i<n;i++){const a=r.a(0,6.3),d=r()*3.2,X=x+Math.cos(a)*d,Z=z+Math.sin(a)*d*.8,l=r.a(.7,2.2),y=.1+r()*.75*(1-d/3.4),b=r.a(0,6.3),e=r.a(-.25,.35);L.push([[X-Math.cos(b)*l/2,Math.max(.06,y-e*l/2),Z-Math.sin(b)*l/2],[X+Math.cos(b)*l/2,Math.max(.06,y+e*l/2),Z+Math.sin(b)*l/2],r.a(.08,.22),r.a(.05,.2)])}return P.batang(L,kayu,induk)};
 // ---------- menara beton: tiang 3x3, lantai di 3.4 / 6.6 / 9.8 / 13
 Gd.menara=(induk=scene)=>{const o=G(0,0,0,induk),F=o.lantaiY=[3.4,6.6,9.8,13],K=[-3.5,0,3.5],hs=4.35;o.tiangXZ=K.flatMap(a=>K.map(b=>[a,b]));
  o.lantai=F.map((y,i)=>{const g=G(0,0,0,o),a=i?F[i-1]:0,tg=G(0,0,0,g),pl=G(0,0,0,g);g.tiang=o.tiangXZ.map(([x,z])=>{const m=add(cyl(i?.3:.36,i?.3:.38,y-a,22),beton,x,(y-a)/2,z,tg);m.geometry.translate(0,0,0);return m});tg.position.y=a;
   add(box(hs*2,.26,hs*2),beton,0,y-.13,0,pl);for(const k of K){add(box(hs*2-.5,.34,.34),betonG,0,y-.42,k,pl);add(box(.34,.34,hs*2-.5),betonG,k,y-.42,0,pl)}for(const s of[-1,1]){add(box(hs*2+.12,.32,.1),tepi,0,y-.13,s*(hs+.02),pl);add(box(.1,.32,hs*2+.12),tepi,s*(hs+.02),y-.13,0,pl)}
   const q=hs-.12;pagar(i===0?[[[-q,y,q],[-1.2,y,q]],[[.4,y,q],[q,y,q]],[[q,y,q],[q,y,-q]],[[q,y,-q],[-q,y,-q]],[[-q,y,-q],[-q,y,q]]]:[[[-q,y,q],[q,y,q]],[[q,y,q],[q,y,-q]],[[q-1.7,y,-q],[-q,y,-q]],[[-q,y,-q],[-q,y,q]]],pl);g.pelat=pl;g.kaki=tg;return g});
  // muncul: tiang tumbuh dari tanah lalu pelat jatuh ke tempatnya
  o.bangun=(t,mulai,n=3)=>o.lantai.forEach((g,i)=>{const a=mulai+i*.5;g.visible=i<n&&t>a;g.kaki.scale.y=Math.max(.001,ss(a,a+.42,t));g.pelat.visible=t>a+.3;g.pelat.position.y=jatuh(t,a+.3,.4)*3});
  o.jadi=(n=3)=>o.lantai.forEach((g,i)=>{g.visible=i<n;g.kaki.scale.y=1;g.pelat.visible=true;g.pelat.position.y=0});
  o.tambah=(t,mulai,i=3)=>{const g=o.lantai[i],a=mulai;g.visible=t>a;g.kaki.scale.y=Math.max(.001,ss(a,a+.35,t));g.pelat.visible=t>a+.15;g.pelat.position.y=jatuh(t,a+.15,.5)*4};
  // ---- tembok lantai dasar: 8 petak, tiap petak 6x7 balok
  const nb=6,nt=7,PT=[];for(const s of[0,1,2,3])for(const k of[-1,1])PT.push([s,k]);const N=PT.length*nb*nt,geo=box(1,1,1),tm=W.prosedural({color:0xffffff,roughness:.95},`float n=fbm(p*2.1),f=fbm(p*13.);c*=.72+n*.4+f*.16;`,.012,16),bl=new THREE.InstancedMesh(geo,tm,N);bl.castShadow=bl.receiveShadow=true;bl.frustumCulled=false;o.add(bl);o.tembok=bl;
  const M=new THREE.Matrix4(),M2=new THREE.Matrix4(),Q=new THREE.Quaternion(),V=new THREE.Vector3(),S=new THREE.Vector3(),Eu=new THREE.Euler(),C=new THREE.Color(),w=2.78/nb,h=2.86/nt,ac=[...Array(N)].map(()=>[r0(),r0.a(-1,1),r0(),r0.a(-1,1)]);
  for(let i=0;i<N;i++){const j=Math.floor((i%(nb*nt))/nb);bl.setColorAt(i,j<2?C.setHex(0x2f7f78).multiplyScalar(.85+.2*ac[i][0]):C.setHSL(.085,.42,.44+.1*ac[i][0]))}
  // naik 0..1 = tersusun dari bawah; jebol = detik air menjebolnya; lepas = detik petak direbahkan ke luar; retak 0..1 = menggembung
  o.dinding=(t,{naik=1,jebol=1e9,lepas=1e9,retak=0}={})=>{for(let i=0;i<N;i++){const p=Math.floor(i/(nb*nt)),[sd,k]=PT[p],q=i%(nb*nt),a=q%nb,b=Math.floor(q/nb),d=ac[i];let x=k*1.75+(a-(nb-1)/2)*w,y=(b+.5)*h,z=3.5,rx=0,ry=0,rz=0,s=1;const u=(b+a*.12)/nt;const mk=ss(u*.82,u*.82+.16,naik);if(mk<=0)s=0;else{y+=(1-mk)*1.1;s=mk}
    if(sd===0&&retak){const e=Math.exp(-((a-(nb-1)/2)**2)/6-((b-2.6)**2)/7);z-=retak*(.34*e+.05*d[1]);rx=retak*d[1]*.12;rz=retak*d[3]*.12}
    const tj=t-jebol-(sd===0?d[0]*.12:sd===2?.42+d[0]*.15:.22+d[0]*.2);if(tj>0){const v=(sd===0?5.5:sd===2?-3.5:2.5)*(.6+d[2]*.8),vx=d[1]*2.2;x+=vx*tj*Math.exp(-tj*.5);z-=v*tj*Math.exp(-tj*.35);y=Math.max(.22,y+(1.4+d[2]*2.2)*tj-5.2*tj*tj);rx+=d[3]*7*Math.min(tj,1);ry+=d[1]*6*Math.min(tj,1);rz+=d[0]*5*Math.min(tj,1)}
    M.compose(V.set(x,y,z),Q.setFromEuler(Eu.set(rx,ry,rz)),S.set(w*.985*s,h*.97*s,.26*s));
    const tl=t-lepas-p*.13;if(tl>0){const g=Math.min(1.5,tl*tl*4.2);M2.makeRotationX(g);M2.setPosition(0,0,3.5);M.premultiply(new THREE.Matrix4().makeTranslation(0,0,-3.5)).premultiply(M2);const k2=ss(1.05,1.5,tl);if(k2>0){M.premultiply(new THREE.Matrix4().makeTranslation(0,-k2*.5,k2*.6))}}
    M2.makeRotationY([0,Math.PI/2,Math.PI,-Math.PI/2][sd]);M.premultiply(M2);bl.setMatrixAt(i,M)}bl.instanceMatrix.needsUpdate=true};
  // ---- tangga sempit di depan, dari (6.4,0,5) naik ke kiri sampai lantai 1
  {const g=o.tangga=G(0,0,0,o),n=17,L=[];for(let i=0;i<n;i++)add(box(.46,.07,1.05),betonG,6.2-i*.385,(i+1)*3.4/n-.04,4.95,g);P.batang([[[6.35,0,4.42],[-.3,3.4,4.42],.12,.26],[[6.35,0,5.48],[-.3,3.4,5.48],.12,.26]],betonG,g);pagar([[[6.3,.1,5.48],[-.3,3.45,5.48]]],g,{jarak:.8});add(box(1.7,.16,1.2),beton,-.5,3.32,4.95,g);pagar([[[-1.3,3.4,5.5],[.2,3.4,5.5]]],g);o.jalurTangga=u=>[6.35-u*6.55,u*3.4,4.95]}
  // ---- jalan landai memutar: 8 sisi, naik 1.6333 per sisi, mulai pojok kiri depan
  const c=5.85,wd=2.2,T8=[[-c,c],[c,c],[c,-c],[-c,-c]],naik=9.8/6;const sudut=i=>[T8[i%4][0],naik*i,T8[i%4][1]];o.landai=[];const geser=(L,H,Wd,m)=>{const g=box(L,H,Wd),a=g.attributes.position;for(let i=0;i<a.count;i++)a.setY(i,a.getY(i)+a.getX(i)*m);g.computeVertexNormals();return g};
  for(let i=0;i<8;i++){const g=G(0,0,0,o),a=sudut(i),b=sudut(i+1),dx=Math.sign(b[0]-a[0]),dz=Math.sign(b[2]-a[2]),l=2*c-wd,rot=dx?(dx>0?0:Math.PI):(dz>0?-Math.PI/2:Math.PI/2);const q=G((a[0]+b[0])/2,(a[1]+b[1])/2-.12,(a[2]+b[2])/2,g);q.rotation.y=rot;add(geser(l,.24,wd,naik/l),betonG,0,0,0,q);
   const L2=[[[-l/2,-naik/2+.12,wd/2-.08],[l/2,naik/2+.12,wd/2-.08]],[[-l/2,-naik/2+.12,-wd/2+.08],[l/2,naik/2+.12,-wd/2+.08]]];pagar(L2,q,{jarak:1.2});
   add(box(wd,.24,wd),betonG,b[0],b[1]-.12,b[2],g);const sx=Math.sign(b[0]),sz=Math.sign(b[2]),e=wd/2-.08;pagar([[[b[0]+sx*e,b[1],b[2]-e],[b[0]+sx*e,b[1],b[2]+e]],[[b[0]-e,b[1],b[2]+sz*e],[b[0]+e,b[1],b[2]+sz*e]]],g,{jarak:1.1});o.landai.push(g)}
  o.tiangLuar=[];for(const[x,z]of[[-7.05,7.05],[7.05,7.05],[7.05,-7.05],[-7.05,-7.05],[-2.4,7.05],[2.4,7.05],[7.05,2.4],[7.05,-2.4],[2.4,-7.05],[-2.4,-7.05],[-7.05,-2.4],[-7.05,2.4]]){const m=add(box(.42,1,.42),betonG,x,0,z,o);m.geometry.translate(0,.5,0);o.tiangLuar.push(m)}
  // jembatan dari jalan landai ke atap
  o.jembatan=[0,1].map(i=>{const g=G(0,0,0,o),y=[9.8,13.07][i],p=i?[-4.6,4.9]:[4.6,-4.9];add(box(1.7,.2,1.5),beton,p[0]*.88,y-.1,p[1],g);return g});
  // n = jumlah sisi yang ada, bisa pecahan saat dibangun
  o.jalan=(n,atap=n)=>{o.landai.forEach((g,i)=>{const u=clamp(n-i);g.visible=u>0;g.position.y=(1-back(u))*-1.6;g.scale.setScalar(1);if(u<1)g.scale.y=Math.max(.01,u)});o.tiangLuar.forEach((m,i)=>{const u=ss(0,1,(n>0?n*1.6:0)-i*.12);m.visible=u>0;m.scale.y=Math.max(.01,u*(n>6?14.2:11)*(1));if(n>6)m.scale.y=11+3.2*ss(6,7.5,n)});o.jembatan[0].visible=n>=6&&n<7.99&&atap<=6;o.jembatan[1].visible=n>=7.95;o.tangga.visible=n<=0&&o._tangga!==false};
  o.titikLandai=s=>{const i=Math.min(7,Math.floor(s)),u=s-i,a=sudut(i),b=sudut(i+1),k=(wd/2)/(2*c),v=clamp((u-k)/(1-2*k));return[lerp(a[0],b[0],u),lerp(a[1],b[1],v),lerp(a[2],b[2],u),Math.atan2(b[0]-a[0],b[2]-a[2])]};
  return o};
 // ---------- tiang pancang untuk adegan tanah terbelah; pancang(u) 0..1
 Gd.pancang=(induk=scene)=>{const o=G(0,0,3.5,induk),L=[];for(const x of[-3.5,0,3.5]){add(box(1.9,.7,.5),betonG,x,-.35,-.1,o);for(const d of[-.55,.55]){const g=box(.36,1,.3);g.translate(0,-.5,0);const m=add(g,beton,x+d,-.6,.04,o),u=add(new THREE.ConeGeometry(.24,.42,4),W.bh('besi'),x+d,-.6,.04,o);u.rotation.set(Math.PI,Math.PI/4,0);L.push([m,u])}}o.turun=(u)=>L.forEach(([m,k],i)=>{const v=clamp(u*1.0-(i%2)*.0),l=.1+v*6.6;m.scale.y=l;k.position.y=-.6-l-.2});return o};
 // ---------- menara baja bergaya kota pantai Jepang
 Gd.menaraBaja=(induk=scene)=>{const o=G(0,0,0,induk),pt=std(0xe9edf0,.32,.35),lt=std(0xaeb6bb,.6,.2);const X=[-3.4,3.4],Z=[-2.6,2.6],Y=[4.2,7.6];for(const x of X)for(const z of Z)add(cyl(.27,.27,8.6,24),pt,x,4.3,z,o);for(const y of Y){add(box(8.4,.18,6.8),lt,0,y,0,o);for(const z of Z)add(box(8.2,.34,.22),pt,0,y-.26,z,o);for(const x of X)add(box(.22,.34,6.6),pt,x,y-.26,0,o);const a=4.15,b=3.35,yy=y+.09;pagar([[[-a,yy,b],[a,yy,b]],[[a,yy,b],[a,yy,-b]],[[a,yy,-b],[-a,yy,-b]],[[-a,yy,-b],[-a,yy,b]]],o,{mat:pt,jarak:.22,tebal:.035,rel:[.1,1.1],h:1.1})}
  P.batang([[[-3.4,1,2.6],[3.4,3.8,2.6],.12],[[3.4,1,-2.6],[-3.4,3.8,-2.6],.12]],pt,o,true);for(let k=0;k<2;k++){const y0=k?Y[0]:0,y1=Y[k],n=16;for(let i=0;i<n;i++)add(box(.42,.05,1.2),lt,(k?-1:1)*(-3.6+i*.42)+5.2*(k?1:0)-.6,lerp(y0,y1,(i+1)/n),4.3,o);const a=[(k?-1:1)*-3.8+5.2*k-.6,y0,4.9],b=[(k?-1:1)*(-3.6+n*.42)+5.2*k-.6,y1,4.9];pagar([[a,b]],o,{mat:pt,jarak:.3,tebal:.035,rel:[.1,1.05]});P.batang([[a,b,.08,.28]],pt,o)}
  add(cyl(.05,.05,2.6,10),pt,-3.7,9.9,2.9,o);add(box(.9,.05,.5),std(0x1d2c44,.2,.5),-3.7,11.2,2.9,o).rotation.x=.4;return o};
 // banyak menara kecil untuk pemandangan kota: [x,z]; muncul(i) mengembalikan 0..1
 Gd.menaraMini=(L,induk=scene)=>{const a=[];const S=2.1;for(const x of[-1,1])for(const z of[-1,1])a.push([cyl(.16,.16,7.4,8),new THREE.Matrix4().makeTranslation(x*1.7,3.7,z*1.3),0xf2f4f5]);for(const y of[4.2,7.4])a.push([box(4.6,.28,3.6),new THREE.Matrix4().makeTranslation(0,y,0),y>5?0x2fae62:0xf2f4f5]);for(const z of[-1.75,1.75])a.push([box(4.6,.75,.08),new THREE.Matrix4().makeTranslation(0,7.95,z),0x2fae62]);for(const x of[-2.25,2.25])a.push([box(.08,.75,3.5),new THREE.Matrix4().makeTranslation(x,7.95,0),0x2fae62]);const g=P.gabung(a),o=new THREE.InstancedMesh(g,new THREE.MeshStandardMaterial({vertexColors:true,roughness:.5}),L.length),M=new THREE.Matrix4();o.castShadow=o.receiveShadow=true;o.frustumCulled=false;induk.add(o);o.muncul=f=>{L.forEach(([x,z,k=1.25],i)=>{const u=f(i);if(u<=0)M.makeScale(0,0,0);else{const b=back(clamp(u))*k;M.makeScale(k,Math.max(.01,b),k);M.setPosition(x,0,z)}o.setMatrixAt(i,M)});o.instanceMatrix.needsUpdate=true};return o};
 return Gd}
