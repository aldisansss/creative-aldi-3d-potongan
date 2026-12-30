// Dipakai perintah `galeri`: satu shot per detik, daratan utuh: orang, sungai, kampung, kota, banjir.
export default async function(E){
 const W=E.alam({laut:false,sungai:{z:22,lebar:6,dalam:1.7}}),P=W.alam,{B}=W;
 const ds=W.grup(0,0,0),kt=W.grup(0,0,0);P.bukit(undefined,.12);P.rumput(ds,9000,[-1,1,-1,1]);P.rindang([[-12,-9,7],[11,-10,7.5],[-22,-14,8],[24,-12,7],[9,9,6]],ds);P.semak([[-6,-4,1.1],[7,-3,1]],ds);
 {const r=E.rng(4),L=[];for(let i=0;i<24;i++){const b=i/8|0;L.push([-46+(i%8)*13.2+r.a(-2,2),-29-b*13+r.a(-2,2),r.a(-.12,.12),[0xe9d3a6,0xcfd8c4,0xe7b98a,0x9fc3c9,0xd98f6a][r()*5|0],[0xa8492f,0x86402f,0x44709a,0x7b7f82][r()*4|0],r.a(.9,1.05)])}P.rumah(L,ds)}
 {const r=E.rng(9),L=[];for(let i=0;i<44;i++){const b=i/11|0;L.push([-60+(i%11)*12+r.a(-1.5,1.5),-32-b*14,r.a(7,10),4+(r()*r()*16|0)+b*2,r.a(7,9),[0xd8cfc0,0xb9c3c9,0xc9a88a,0xa9b3a0,0xe4ded2][r()*5|0]])}P.kota(L,kt)}
 const hj=B.hujan(),bt=W.tambah(W.tabung(.3,.38,9.4,22),W.bh('kayu'),0,.12,22);bt.rotation.x=Math.PI/2;const mb=B.mobil(0xd8432f);
 const O=[W.tokoh(),W.tokoh({rambut:'hijab',warnaRambut:0xd67f9c,baju:0x8f7fb5,celana:0x5c4a78,lengan:'panjang',rok:1,tongkat:1,tinggi:.86}),W.tokoh({rambut:'hijab',warnaRambut:0xc93a63,baju:0x3f6fa8,celana:0x2b3f66,lengan:'panjang',rok:1,gendong:0xf2b632}),W.tokoh({rambut:'pendek',caping:1,baju:0xd8c06a}),W.tokoh({rambut:'pendek',baju:0xe0662b,tinggi:.62}),W.tokoh({rambut:'panjang',baju:0xf2a9c4,celana:0x8a5fa8,tinggi:.55}),W.tokoh({rambut:'helm',baju:0x3f8f8a,celanaPanjang:true})];
 const F=50,sama=(i,p,f=F)=>[i,p,p,0,f];
 E.kamera([sama(0,[0,1.6,8.6,0,1.1,0],42),sama(1,[0,1.6,8.6,0,1.1,0],42),sama(2,[7.5,3,31,.3,1,21.5]),sama(3,[3,3.4,-5,-1,2.2,-28]),sama(4,[4,2.2,2,-2,6,-30]),sama(5,[3,5.5,6,-1,2,-20])]);
 E.tiap(t=>{const n=t|0;O.forEach(k=>k.akar.visible=false);const ada=(k,o)=>{k.akar.visible=true;k.taruh(t,o)};
  ds.visible=n!==4;kt.visible=n===4;mb.visible=n===4;mb.position.set(-1.5,0,-18);mb.jalan(-1.5);W.cuaca(n===5?1:0);hj(t,n===5?1:0,0);bt.visible=n===2;
  P.air(n===5?{laut:-.55,depan:-120,banjir:1.1,ombak:.18}:{keruh:0,ombak:.2});
  if(n===0)[2,1,0,3,4].forEach((j,i)=>ada(O[j],{pos:[-1.5+i*.75,0,-(i%2)*.25],arah:.1*(2-i),pose:['pegang','pegang','bangga','tunjuk','girang'][i],bungkuk:j===1?.3:0}));
  if(n===1){ada(O[0],{pos:[-1.35,0,0],arah:1.2,laju:2});ada(O[6],{pos:[-.35,0,-.2],arah:.8,laju:1});ada(O[2],{pos:[.55,0,0],arah:.1,duduk:1});ada(O[5],{pos:[1.4,0,-.2],arah:-.2,pose:'girang'})}
  if(n===3){ada(O[3],{pos:[2.1,0,-11.5],arah:-1.2,laju:1});ada(O[4],{pos:[.4,0,-13],arah:-1.2,laju:2});ada(O[1],{pos:[-1.2,0,-14.5],arah:.3,laju:.6,bungkuk:.3})}
  if(n===2)ada(O[0],{pos:[0,.5,21],arah:Math.PI,laju:1});
  if(n===4)ada(O[0],{pos:[1.2,0,-5],arah:Math.PI-.4,pose:'tunjuk'});
 });
}
