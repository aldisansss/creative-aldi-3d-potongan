// "Kenapa Sumur Bor Airnya Lebih Jernih?" 83 detik, 22 shot. Angka detik di sini sudah pas dengan kata_asli.json contoh ini.
// Untuk naskah baru, pakai E.at('kata') supaya waktunya selalu ikut suara.
export default async function(E){
 const {ss,pc,pop,clamp,THREE}=E,WX=-1.1,WB=-3.05,PX=1.05,PZ=-.2,R=.15,BOT=-6.4,KX=40;
 const W=E.dunia({lubang:[{id:'gali',x:WX,lebar:1,dalam:WB,bulat:true},{id:'bor',x:PX,z:PZ,lebar:.56,dalam:BOT-.35,bulat:true},{id:'septik',x:6.15,lebar:1.5,atas:-.3,dalam:-1.75,tutup:false}],
  air:[['dangkal',-2.25,-3.16,{kuat:.72}],['dalam',-5.2,-7.25]],gundul:[[-1.9,1.6,-2.4,-.3]]}),{B,std,tambah:add,grup:grp}=W;
 W.kampung();W.meja(KX);
 // ---- benda
 const sumur=B.airSumur(WX,WB),cincin=B.cincinSumur(WX),timba=B.timba(WX),gundukan=add(W.bola(1,28,14),W.bahanTanah2,-2.45,0,-1.1);
 const hujan=B.hujan(),rembes=B.alir(150,{warna:[0x5fb2ee,0xe9eef0,0x3f6b2f],besar:.024,sebar:.16,laju:.42}),kotorTurun=B.alir(110,{warna:0x3a2715,besar:.036,sebar:.03,laju:.42});
 const cucian=B.pancuran(std(0xc4ccd1,.15,0,{transparent:true,opacity:.85}),.045),comber=grp(.72,.004,-.36);{const d=add(new THREE.CircleGeometry(.36,30),std(0x26331a,.12),0,.004,0,comber,false);d.rotation.x=-Math.PI/2;d.scale.set(1.15,.8,1);add(W.tabung(.06,.06,.9,16),W.bh('pvc'),.12,.16,-.42,comber).rotation.x=1.35}
 const bor=B.mesinBor(PX,PZ),debu=B.debu(),debuGali=B.sembur(),kotor=B.butiran(110,std(0x5a3d1f,.35)),kilau=B.kilau(),puing=B.butiran(70,std(0x9b6a3b,1),new THREE.IcosahedronGeometry(1,0)),kabut=B.debu(0x8a5a30);
 const pipa=B.pipa({x:PX,z:PZ,r:R}),celah=pipa.celah(BOT+.2),air=pipa.air(),kerikil=B.kerikil({x:PX,z:PZ,bawah:BOT-.32}),masuk=B.alir(70,{warna:0x58b8ff,besar:.025,sebar:.05,laju:.62,nyala:.45}),pasir=B.butiran(60,std(0xe0b465,.9),new THREE.IcosahedronGeometry(1,0)),gelembung=B.butiran(24,std(0xe8f7ff,.1,0,{transparent:true,opacity:.8}));
 const semen=B.semen({x:PX,z:PZ}),tuang=[-1,1].map(()=>B.pancuran(W.bh('beton'),.035)),emberSemen=grp(PX,1.55,-.1);add(new THREE.CylinderGeometry(.2,.15,.3,26,1,true),std(0x30343a,.6,0,{side:2}),0,0,0,emberSemen);
 B.septicTank(6.15);const papanS=B.papan('SEPTIC TANK',{latar:'#f4efe2',tulis:'#3a2c20',w:1.35,h:.42,ukuran:92,tiang:true});papanS.position.set(6.15,.75,-.75);
 const papan10=B.papan('10 METER',{ukuran:120}),papanL=B.papan('LEMPUNG',{latar:'#2b3a55',w:.95,h:.3,ukuran:104}),meter=B.meteran(PX+.32,5.4,.16);papan10.position.set((PX+5.4)/2,.72,.05);papanL.position.set(-.35,-4.1,.06);
 const keran=B.keran(PX,PZ),pompa=B.pompa(PX,PZ),celup=B.pompaCelup(PX,PZ),asap=B.asap(0x4e5358,26,.75),ember=B.ember(PX-.78,PZ-.02),kucur=B.pancuran(ember.airnya);
 B.gelas(KX+.18);B.gelas(KX+4.02);const kaca=B.kacaPembesar(),strip=B.stripUji(KX+4.02),kompor=B.kompor(KX+8.15),cek=B.papan(['HASIL CEK','AMAN ✓'],{latar:'#f7f4ea',tulis:'#1f7a43',w:.66,h:.48,ukuran:112});cek.position.set(KX+4.55,1.13,.2);cek.rotation.y=-.18;const pesta=B.konfeti();
 // ---- akting: detik, pose, x, z, arah
 const orang=W.tokoh().main([[0,'sedih',-2,-.6,.95],[1.95,'gali',-2,-.6,.95],[5.8,'tengok',-2,-.6,1.05],[6.6,'girang',-2,-.6,.6],[7.5,'bangga',-2,-.75,.5],[9.3,'diam',-.05,-.8,-.4],[10.6,'cemas',-.05,-.8,-.6],[12.1,'pegang',-.1,-.75,.35],[13.9,'tuang',-.1,-.75,.35],[15.2,'diam',-.1,-.75,.35],[16.6,'cemas',-.1,-.75,-.4],[18.2,'tengok',-.15,-.7,-1],[19.6,'pikir',-.15,-.7,-.4],[20.8,'pegang',.35,-.42,1],[33,'diam',.2,-.6,.6],[36,'angkat',.32,-.5,1],[46.2,'cemas',.1,-.7,.6],[50.6,'tunjuk',.1,-.75,.8],[53.5,'bangga',.1,-.8,.4],[56.8,'tunjuk',-.3,-.8,.6],[58.7,'diam',-.3,-.8,.6],[60.7,'pikir',-.3,-.8,.5],[62.8,'tunjuk',-.3,-.8,.7],[65,'diam',-.3,-.8,.6],[67.6,'cemas',-.3,-.8,.6],[70.3,'diam',-.3,-.8,.6],[71.4,'girang',-.3,-.8,.4],[72.5,'cemas',39.45,-.75,.45],[75.1,'tunjuk',43.3,-.75,.35],[76.8,'bangga',47.3,-.75,.4],[78.2,'girang',-.3,-.8,.25],[81.4,'pasrah',-.3,-.8,.15]]);
 // ---- kamera: detik mulai, [posisi, sasaran] awal, [posisi, sasaran] akhir
 E.kamera([[0,[-.1,2,10.6,-.85,.95,-1],[-.35,1.7,9.2,-.95,.6,-.6]],[2.1,[-.35,1.7,9.2,-.95,.6,-.6],[-.5,.6,10.2,-1.1,-.65,0]],[5.7,[-.5,.6,10.2,-1.1,-.65,0],[-.4,.9,9.7,-1.15,-.5,0]],
  [9.2,[.5,1.2,9.4,-.6,-.1,-.4],[.2,.9,8.9,-.65,-.35,-.3]],[12.1,[.5,.6,9.6,-.4,-.4,0],[0,0,9.3,-.5,-.65,0]],[18.2,[-.6,1.2,9.8,-.75,-.5,0],[-.8,.9,9.3,-.8,-.65,0]],
  [20.8,[1.6,1.5,8.6,.75,.9,-.3],[1.6,-.2,7.6,.9,-.5,0]],[22.8,[1.6,-.2,7.6,.9,-.5,0],[1.6,-5.7,6.4,1,-5.8,0],1],[27.9,[.6,-3.1,9.2,.2,-3.7,0],[.4,-3.5,8,.15,-4,0]],[33.1,[1.5,-3.3,6.4,1.05,-4,0],[1.4,-3.8,5.8,1.05,-4.4,0]],
  [36,[1.7,1.5,8.4,.7,.85,-.3],[1.6,1.1,7.8,.75,.45,-.3]],[37.9,[1.6,-5.3,4.1,1.05,-5.75,-.1],[1.35,-5.4,3.6,1.05,-5.8,-.1]],[43.3,[1.35,-5.4,3.6,1.05,-5.8,-.1],[1.2,-5.5,3.9,1.05,-5.85,-.1]],[46.2,[1.7,1,8.6,.65,.1,0],[1.5,-.5,6,.95,-1.2,0]],[50.5,[1.8,.9,6.2,.85,.15,0],[1.7,.6,5.8,.85,-.15,0]],
  [53.5,[5.9,.9,9.5,5.6,-.1,-.3],[3.8,2,21.5,3.6,-.2,-.5]],[56.8,[1.5,1.3,7.4,.45,.6,-.3],[1.3,1.1,6.9,.45,.5,-.3]],[59.2,[1.6,-3.2,6.4,1.05,-3.7,0],[1.5,-3.4,5.8,1.05,-3.8,0]],[60.7,[1.3,1.2,6.6,.4,.6,-.3],[1.2,1.1,6.2,.4,.6,-.3]],[62.75,[1.6,1.3,7,.55,.65,-.3],[1.6,1.1,6.8,.6,.4,-.2]],[63.7,[1.6,1.1,6.8,.6,.4,-.2],[1.6,-5,5.6,1.05,-5.4,0]],[65.5,[1.6,-5,5.6,1.05,-5.4,0],[1.3,1,6.8,.4,.45,-.3]],[67.5,[1.3,1,6.8,.4,.45,-.3],[1,1,6.1,.3,.5,-.35]],
  [72.5,[40.5,1.75,4.4,40,1.15,0],[40.4,1.6,3.9,40.02,1.12,0]],[75.1,[44.4,1.75,5.1,44.1,1.15,0],[44.3,1.65,4.8,44.13,1.13,0]],[76.8,[48.3,1.8,4.5,47.8,1.2,0],[48.2,1.7,4.2,47.85,1.2,0]],[78.2,[1,1.2,7.2,.15,.55,-.4],[.9,1.3,7.8,.1,.5,-.4]],[80.4,[.9,1.3,7.8,.1,.5,-.4],[2.2,2.2,26,.7,-2,0]]]);
 const cangkul=[2.55,3.15,3.75,4.35,4.95,5.45],D=B.acak;
 E.tiap(t=>{
  // cuaca, air tanah
  const hj=ss(9.2,9.7,t)*(1-ss(17.6,18.2,t))+.7*ss(46.2,46.5,t)*(1-ss(50.1,50.5,t));W.cuaca(hj,ss(18.2,18.6,t)*(1-ss(20.7,20.8,t)));W.kering(ss(18.4,19.6,t)*(1-ss(33,36,t)));hujan(t,hj,t<30?-.4:1);
  const keruh=ss(10.5,11.8,t);W.airTanah.dangkal.keruh.value=keruh;W.airTanah.dangkal.atas.value=-2.25+ss(9.5,12,t)*.25-ss(18.4,20,t)*1.1+ss(46,48,t)*.5;W.sorot.lempung.value=.55*ss(28.2,28.7,t)*(1-ss(32.6,33.1,t))*(.75+.25*Math.sin(t*5));
  // sumur gali
  const dl=cangkul.reduce((s,g)=>s+ss(g,g+.22,t),0)*-WB/6;W.lubang.gali.isi(-dl);debuGali(t,cangkul,WX,-dl);sumur.atur(t<12?ss(5.95,7,t)*.8+ss(9.6,12,t)*.25:1.05*(1-ss(18.4,19.9,t)),keruh);
  gundukan.visible=dl>.05&&t<33;gundukan.scale.set(.62*(dl/3.05+.001)**.4,.5*dl/3.05+.001,.42*(dl/3.05+.001)**.4);cincin.forEach((g,i)=>{const a=7.35+(5-i)*.13;g.visible=t>a;g.position.y=g.userData.y+(1-ss(a,a+.35,t))*(2.2+i*.3)});timba.scale.setScalar(pop(t,8.3));timba.turun(t<18.2?.95+.03*Math.sin(t*2):.95-ss(18.5,19.6,t)*3.7);
  // air hujan, cucian, comberan merembes ke sumur
  const j=(x,s)=>[[x,-.06],[x+(WX+s*.47-x)*.35,-1.1],[WX+s*.47,-2.3]];rembes(t,t<18.2?ss(12.3,12.8,t):0,[j(-1.9,-1),j(.42,1),j(.72,1)],12.3);cucian.atur(.14,.98,-.06,.98,ss(14.15,14.35,t)*(1-ss(15,15.2,t)));comber.visible=t>12&&t<20.8;
  // bor
  const on=t>20.8&&t<27.95,dep=t<20.8?0:-(ss(21.3,22.6,t)*.9+pc(22.6,27.5,t)*(-BOT-.9)),run=ss(34.45,35.5,t)*(1-ss(36.3,37.5,t));bor.visible=on;bor.atur(t,dep,t>21.3,ss(21.3,27.5,t));W.lubang.bor.isi(t<20.8?0:t<27.95?dep-.36*ss(21.3,21.8,t):BOT-.34+run*2.3);
  debu.warna(dep>-3.1?0x8a5a30:dep>-4.9?0x6a6f7d:0xc89a55);debu(t,on?ss(21.3,21.6,t):0,PX,dep-.05);kabut(t,t>34.4&&t<36?1-ss(35.4,36,t):0,PX,-3.6,.03,{lebar:.35,tinggi:.8});
  for(let i=0;i<70;i++){const d=D[i],a=34.35+d[0]*.9,p=(t-a)/.42,v=t>a&&t<36;puing.taruh(i,PX+d[1]*.24,v?Math.max(BOT-.3+run*2.3+d[2]*.12,-2.2-d[4]*1.6-Math.max(0,p)**2*4.2):0,-.08-d[2]*.25,v?.035+.05*d[4]:0,undefined,undefined,[p*3+i,p*2,i])}puing.kirim();
  // kotoran tertahan lempung
  for(let i=0;i<110;i++){const d=D[i+100],p=(t-28.5-d[0]*3.2)/(1.1*d[3]);const x=W.hindar(.15+d[1]*1.5,.1),y=p<1?-1.4-1.72*p:-3.12+.02*d[2]+(p<2?Math.abs(Math.sin((p-1)*3.1))*.12:0);kotor.taruh(i,x+(p>1?(d[4]-.5)*.2*Math.min(1,p-1):0),y,.03,p>0&&t<33.1?.026+.016*d[2]:0)}kotor.kirim();kilau(t,t>31.2&&t<33.1?1:0,.15,-5.55);
  kotorTurun(t,t>46.2&&t<51?1:0,[[[PX-.22,0,-.03],[PX-.22,-4.2,-.03]],[[PX+.22,0,-.03],[PX+.22,-4.2,-.03]]],46.6);
  // pipa, celah, kerikil, air
  const tip=2.75-ss(36.15,37.75,t)*(2.75-BOT),atas=t<37.85?Math.max(Math.max(0,tip)+.38,Math.min(tip+6.75,4.6)):.38;pipa.visible=t>36;pipa.atur(t<56.95?atas:0,tip);celah.forEach((o,i)=>{const s=pop(t,38.9+i*.12);o.visible=t>38.9+i*.12;o.scale.set(1,s,1)});kerikil(t,41.5);
  masuk(t,ss(43.4,43.8,t)*(1-ss(46,46.2,t)),[-1,1].flatMap(s=>[-6.1,-5.85,-5.6,-5.35].map(y=>[[PX+s*1.15,y,.02],[PX+s*.3,y,-.02],[PX+s*.09,y+.1,-.1],[PX+s*.05,y+.35,-.1]])),43.4);
  for(let i=0;i<60;i++){const d=D[i+80],s=i%2?1:-1,p=pc(44.3+d[0]*.5,45.2+d[0]*.6,t);pasir.taruh(i,PX+s*(1.1-(.78-d[4]*.1)*p),BOT+.2+d[2]*1.05,.025,t>43.9&&t<46.2?.021+.012*d[1]*d[1]:0,undefined,undefined,[i,t*2*(1-p),0])}pasir.kirim();
  let wt=t>43.9?ss(43.9,45.8,t)*1.15:0;if(t>57.9)wt=1.15+ss(57.9,59.9,t)*1.75-ss(60.1,60.7,t)*.35+(t>59.7&&t<62.7?Math.sin(t*16)*.045:0);if(t>62.75)wt=1.15;if(t>65.6)wt=1.15+ss(65.6,67.3,t)*(-BOT-1.15);air.atur(BOT,BOT+wt);air.keruh(t>65.6?1-ss(69.6,71.6,t):0);for(let i=0;i<24;i++){const d=D[i],p=(t*.8*d[3]+d[0])%1;gelembung.taruh(i,PX+d[1]*R*.5,BOT+p*wt,PZ+R*.74,wt>.4?.009+.007*d[2]:0)}gelembung.kirim();
  // semen, jarak septic tank, papan
  const cm=ss(51,52.7,t),cu=t>50.75&&t<52.85;semen.atur(cm);tuang.forEach((o,i)=>o.atur(PX+(i?1:-1)*.21,1.42,-.13,cu?1.42+1.7*(1-cm):0,ss(50.75,51,t)));emberSemen.scale.setScalar(pop(t,50.55,53));emberSemen.rotation.z=Math.sin(t*3)*.05;meter(t<56.8?ss(54.1,55.3,t):0);papan10.scale.setScalar(pop(t,54.7,56.9)*1.15);papanL.scale.setScalar(pop(t,28.45,33));
  // pompa atas kehabisan tenaga, lalu pompa celup
  const berat=ss(59.6,60.6,t)*(1-ss(62.6,62.8,t));keran.visible=t>56.95;keran.scale.setScalar(pop(t,56.95));pompa.atur(t,t>57.7&&t<62.8,berat);pompa.scale.setScalar(pop(t,57.05,63.1));asap(t,t>60.6?berat:0,PX,1.2,PZ);keran.gagang.rotation.y=ss(67.2,67.5,t)*1.57;
  const sy=t<63.2?2.3-ss(62.8,63.3,t)*.75:t<65.4?1.55-ss(63.3,65.45,t)*(1.55-BOT-1):BOT+1;celup.visible=t>62.85;celup.atur(sy,t<65?3.4:.9);
  // keran dan ember
  const mulai=clamp((t-67.6)/.18),penuh=ss(67.75,69.9,t);ember.visible=t<9.2||t>56.8;ember.airnya.keruh(1-ss(70,72,t));ember.isi(t,penuh,mulai>=1);kucur.atur(...keran.ujung,.78-.03-penuh*.355,mulai);
  // dapur
  kaca.position.set(KX+.2+(1-ss(72.7,73.2,t))*1.2,1.07+Math.sin(t*2)*.012,.72);kaca.hidup(t,73.15);strip.position.y=1.62-ss(75.2,75.6,t)*.38;cek.scale.setScalar(pop(t,75.95));kompor.didih(t,t>76.5&&t<78.3?1:0);
  pesta(t,78.35);orang.atur(t,{gali:cangkul,alat:t>12.1&&t<15.25?'baskom':'',getar:on&&t>21.3?1:0,gemetar:t>10.6&&t<12?1:0,tambahY:t>72.4&&t<78.2?.03:0});
  E.guncang(ss(34.4,34.6,t)*(1-ss(35.3,35.9,t))*.05+(on&&t>21.3?.006:0));
 });
}
