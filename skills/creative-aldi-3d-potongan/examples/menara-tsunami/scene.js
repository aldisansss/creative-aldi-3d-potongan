// Contoh dunia 3D utuh: 11 shot, satu tempat yang terus dibangun. Semua waktu diikat ke kata.
export default async function(E){
 const {ss,pc,lerp,clamp,at,akhir}=E,W=E.alam(),P=W.alam,Gd=W.gedung,{B,std}=W,PI=Math.PI,F=50;
 // ---- pemandangan (sekali saja)
 P.kelapaBanyak([[-17,8],[25,-4],[23,6,1.1],[-26,4],[31,10],[-15,-8,1.05],[-22,-10,1.2],[41,5]]);P.rindang([[-13,-14.5,7],[21,-13.5,7.5],[-31,-23,8],[4,-34,8]]);P.semak([[12,3,1],[-14,3,1]]);P.bukit();P.rumput();
 {const r=E.rng(3),L=[];for(let i=0;i<36;i++)L.push([-54+(i%9)*13.4+r.a(-2,2),-29-(i/9|0)*13+r.a(-2,2),r.a(-.15,.15),[0xe9d3a6,0xcfd8c4,0xe7b98a,0x9fc3c9,0xd98f6a][r()*5|0],[0xa8492f,0x86402f,0x44709a,0x7b7f82][r()*4|0],r.a(.85,1.05)]);P.rumah(L)}
 // ---- yang dibangun dan yang merusak
 const pg=Gd.panggung(),M=Gd.menara(),perahu=P.perahu(0xf4efe2,0xb5342c,0x1f4e79,false),kabut=P.kabut(70),percik=P.percik(300,undefined,.042),serpih=B.sembur(0x8a5a30,60),konfeti=P.konfeti();M._tangga=false;
 const semprot=P.semburan([[.75,2.2],[1.5,1.3],[2.3,1.9],[2.7,.8],[1.1,.7],[1.9,2.5]]);        // titik bocor di tembok: [x,y]
 const patah=[.7,2.7].map(y=>W.tambah(W.kotak(.26,1.45,.26),Gd.bahan.kayu,-2.6,y,2));
 // ---- orang
 const aku=W.tokoh(),istri=W.tokoh({rambut:'hijab',warnaRambut:0x2f7f78,baju:0xb5455a,celana:0x7a2f45,lengan:'panjang',rok:1,tinggi:.94}),anak=W.tokoh({rambut:'pendek',baju:0xe0662b,celana:0x2b4a6f,tinggi:.62});
 const warga=[...Array(16)].map((_,i)=>{const h=i%5===1||i%5===4;return W.tokoh({rambut:h?'hijab':'pendek',warnaRambut:h?[0x7a3f8f,0x2f6f8f,0xc93a63,0x3f9a5f][i%4]:undefined,baju:[0x3f8f8a,0xd8c06a,0x4a7fc1,0xe0662b,0xf0ede4,0x7a9a4a][i%6],celana:[0x5a4630,0x2b3a55,0x6b6f45][i%3],celanaPanjang:i%3===0,lengan:h?'panjang':'',rok:h?1:0,caping:i%5===2,tinggi:i%7===3?.62:1})});
 const semua=[aku,istri,anak,...warga];
 // ---- waktu tiap shot, dari kata
 const T={rakit:0,naik:at('kamu udah')-.05,ombak:at('tapi ombaknya')-.05,tabrak:at('sekali')-.05,beton:at('jadi tiangnya')-.05,tembok:at('tapi lantai')-.05,numpuk:at('airnya numpuk')-.05,lewat:at('jadi lantai')-.05,tangga:at('tapi orang')-.05,landai:at('jadi kamu bikin')-.05,selamat:at('selamat')-.05},N=Object.keys(T),U=Object.values(T);
 const jebol=at('jebol')-.04,kena=at('nabrak')+.08;
 E.kamera([
  [T.rakit,[8,2.3,18.5,.9,3.1,0],[6,2,15.5,.6,3.4,0],0,F],
  [T.naik,[6.2,5.9,9.6,.6,4.1,.2],[4.4,5.4,9,.2,4.3,.2],0,F],
  [T.ombak,[9.5,7.8,5.5,-1.5,1.4,24],[8,6.6,4.5,-1.5,1.3,21],0,F],
  [T.tabrak,[-7.4,3.9,9.6,-1.9,2.4,1.6],[-6.6,3.7,8.4,-2.1,2.3,1.8],0,F],
  [T.beton,[10,2.2,23,0,4.9,0],[8,2.2,20.5,0,5.3,0],0,F],
  [T.tembok,[9.5,2.4,17,.2,2.6,0],[8,2,15,-.1,2.4,0],0,F],
  [T.numpuk,(u,t)=>{const j=ss(jebol-.05,jebol+.35,t);return[lerp(2.1,1.8,u),lerp(1.45,2.3,j),lerp(-3.1,-2.6,u)-j*.5,1.72,lerp(1.5,1.2,j),3.5]},null,0,56],   // dari dalam, menghadap tembok
  [T.lewat,[12,5,13,0,2.5,0],[5.5,3.5,15,0,2.3,0],0,F],
  [T.tangga,[10.8,6.4,18,3,2,4],[9.6,5.4,16,3,1.9,4.5],0,F],
  [T.landai,[-13,13.5,26,0,4.4,0],[9,12,27,0,4.9,0],0,F],
  [T.selamat,[6.4,14,12.6,0,10.4,0],[20,24,46,0,4,-8],0,F]]);
 E.tiap(t=>{
  let n=N.length-1;while(n&&t<U[n]-1e-4)n--;const s=N[n],lt=t-U[n],di=(...k)=>k.includes(s),ada=(k,o)=>{k.akar.visible=true;k.taruh(t,o)};semua.forEach(k=>k.akar.visible=false);
  // bangunan
  pg.visible=n<4;if(s==='rakit')pg.bangun(t,.15,.13);else pg.bagian.forEach(g=>{g.visible=true;g.position.y=0});M.visible=n>=4;
  if(s==='beton')M.bangun(t,T.beton+.1,3);else M.jadi(3);M._tangga=s==='tangga';M.jalan(s==='landai'?pc(T.landai+.2,akhir('landai')+.5,t)*6:s==='selamat'?6:0);
  M.tembok.visible=di('tembok','numpuk');M.dinding(t,s==='tembok'?{naik:pc(T.tembok+.2,akhir('tembok')+.1,t)}:s==='numpuk'?{retak:ss(T.numpuk+.1,jebol,t),jebol}:{});
  // air: depan = letak ujung ombak (z), banjir = tinggi air di belakangnya
  const kol=M.tiangXZ.map(q=>[...q,.42]);let a={depan:170},pk=[],kuat=0,o={},halang=[],kb=0;
  if(s==='ombak'){a={depan:lerp(34,19,lt/(T.tabrak-T.ombak)),puncak:2.1,banjir:2.6};kb=1}
  if(s==='tabrak'){a={depan:lerp(8,-16,lt/(T.beton-T.tabrak)),puncak:.8,banjir:1.75};halang=[[-2.6,2,.2],[0,2,.2],[2.6,2,.2]];pk=[[-2.6,2.2,1]];kuat=ss(kena,kena+.2,t);o={tinggi:1.5};kb=.8}
  if(s==='numpuk'){const j=ss(jebol,jebol+.5,t);a={depan:-60,banjir:1.4,ombak:.38,tumpuk:lerp(1.05,0,j),dalam:lerp(3.4,-7,ss(jebol,jebol+.75,t))}}
  if(s==='lewat'){a={depan:lerp(21,-55,pc(T.lewat,T.tangga-.5,t)),puncak:1.3,banjir:1.9};halang=kol;pk=kol.map(q=>[q[0],q[1]+.35,P.ujung(q[0],t)<q[1]?1:0]);kuat=1;o={tinggi:1,lebar:.8};kb=.8}
  if(s==='selamat'){a={depan:-130,banjir:2.3,ombak:.35};halang=kol}
  P.air(a);P.halangan(halang);kabut(t,kb,[-20,20]);percik(t,kuat,pk.length?pk:[[0,0]],o);semprot(t,s==='numpuk'?ss(T.numpuk+.1,T.numpuk+.8,t)*(1-ss(jebol,jebol+.2,t)):0);W.scene.environmentIntensity=s==='numpuk'?.9-.4*ss(jebol,jebol+.2,t):.55;
  // perahu terapung di permukaan air, lalu menabrak tiang
  perahu.visible=di('ombak','tabrak');patah.forEach(p=>p.visible=s==='tabrak'&&t>=kena);pg.ambruk(0);
  if(s==='ombak'){const z=P.ujung(-.9,t)+3.6;perahu.position.set(-.9,P.tinggiAir(-.9,z,t)+.15,z);perahu.rotation.set(Math.sin(t*3)*.12,.9,.16,'YXZ')}
  if(s==='tabrak'){const z=lerp(11.5,4.55,pc(T.tabrak,kena,t)),k=ss(kena,kena+.3,t);perahu.position.set(-2.75,P.tinggiAir(-2.7,z,t)+.12,z-1.3*k);perahu.rotation.set(0,PI/2-.12+.35*k,-.1,'YXZ');pg.bagian[1].visible=t<kena;patah[0].position.z=2-.35*k;patah[0].rotation.x=-.5*k;patah[1].rotation.set(.45*k,0,-.35*k);pg.ambruk(.1*k+.55*ss(kena+.25,T.beton,t))}
  serpih(t,[kena],-2.6,2.2,{lebar:1.5,tinggi:2.2,z:2.4});
  // akting
  if(s==='rakit')ada(aku,{pos:[4.4,0,7.6],arah:PI+.55,pose:t<1.9?'angkat':'bangga'});
  if(s==='naik'){const v=clamp(lt/(T.ombak-T.naik)),q=pg.naik(clamp(.45+v*.62));ada(aku,{pos:[-1.3,3.5,1.4],arah:.35,pose:'girang'});ada(istri,{pos:q[1]>3.4?[2.02,3.5,lerp(2.1,1.4,ss(.9,1,v))]:q,arah:PI,laju:1});ada(anak,{pos:[.6,3.5,1.5],arah:.3,pose:'girang',fase:.4})}
  if(s==='beton')ada(aku,{pos:[4.4,0,9.5],arah:PI+.4,pose:lt<1?'angkat':'bangga'});
  if(s==='tembok')ada(aku,{pos:[1.6,0,6.3],arah:PI-.25,pose:'dorong'});
  if(s==='lewat')ada(aku,{pos:[1.6,3.4,3.3],arah:.35,pose:lt<1.2?'tengok':'girang'});
  if(s==='tangga'){warga.forEach((k,i)=>{const g=Math.sin(t*3+i*1.9)*.03,q=M.jalurTangga(.06+i*.098);i<10?ada(k,{pos:[q[0]+g,q[1]+.12,q[2]],arah:-PI/2,pose:i%3?'cemas':'dorong',fase:i}):ada(k,{pos:[7.5+(i%3)+g,0,4.3+(i-10>>1)*1.2],arah:-PI/2,pose:['cemas','pikir','angkat'][i%3],fase:i})});ada(aku,{pos:[3.6,0,8.4],arah:PI-.3,pose:'pikir'})}
  if(s==='landai')[aku,istri,...warga.slice(0,9)].forEach((k,i)=>{const v=.9-i*.085+(lt-1)*.14;if(lt<1||v<.02)return;const q=M.titikLandai(v);ada(k,{pos:[q[0],q[1]+.02,q[2]+((i%3)-1)*.5],arah:q[3],laju:1,fase:i})});
  if(s==='selamat'){warga.forEach((k,i)=>ada(k,{pos:[(i%5-2)*1.5,9.8,(i/5|0)*1.6-2.6],arah:.3,pose:i%4===3?'bangga':'girang',fase:i*.6}));ada(aku,{pos:[.9,9.8,3.4],arah:.35,pose:'girang'});ada(istri,{pos:[-.4,9.8,3.4],arah:.3,pose:'girang',fase:.4});ada(anak,{pos:[-1.4,9.8,3.4],arah:.3,pose:'girang',fase:.8})}
  konfeti(t,T.selamat,[0,10.2,1.5]);
  E.guncang((s==='tabrak'?.07*ss(kena-.03,kena,t)*(1-ss(kena+.15,kena+.6,t)):0)+(s==='numpuk'?.08*ss(jebol,jebol+.04,t)*(1-ss(jebol+.15,jebol+.7,t)):0));
 });
}
