// Dipakai perintah `galeri`: satu shot per detik, dunia pantai utuh.
export default async function(E){
 const W=E.alam(),P=W.alam,Gd=W.gedung,{THREE}=E;
 const kp=P.kelapa(-6.5,2);P.kelapaBanyak([[-17,8],[17,9],[23,6,1.1],[-26,4],[-15,-8],[41,5]]);P.rindang([[-13,-14.5,7],[21,-13.5,7.5],[4,-36,8]]);P.semak([[10,3,1],[-13,3,1]]);P.bukit();P.rumput();
 P.rumah([[-26,-30,.1,0xe9d3a6,0xa8492f,1],[-12,-31,0,0x9fc3c9,0x44709a,1],[2,-30,-.1,0xd98f6a,0x86402f,1],[15,-31,.1,0xcfd8c4,0xa8492f,1],[29,-30,0,0xe7b98a,0x7b7f82,1]]);
 const pg=Gd.panggung(),M=Gd.menara(),pan=Gd.pancang(),mb=Gd.menaraBaja(),bt=P.perahu(),kab=P.kabut(50),pc=P.percik(200);
 const O=[W.tokoh(),W.tokoh({rambut:'hijab',warnaRambut:0xd67f9c,baju:0x8f7fb5,celana:0x5c4a78,lengan:'panjang',rok:1,tongkat:1,tinggi:.86}),W.tokoh({rambut:'hijab',warnaRambut:0xc93a63,baju:0x3f6fa8,celana:0x2b3f66,lengan:'panjang',rok:1,gendong:0xf2b632}),W.tokoh({rambut:'pendek',caping:1,baju:0xd8c06a}),W.tokoh({rambut:'pendek',baju:0xe0662b,tinggi:.62}),W.tokoh({rambut:'panjang',baju:0xf2a9c4,celana:0x8a5fa8,tinggi:.55})];
 const F=50,sama=(i,p,f=F)=>[i,p,p,0,f];
 E.kamera([sama(0,[4,2.6,-3,.5,1.4,22]),sama(1,[.4,1.9,4,.4,3.4,40]),sama(2,[6.4,2.2,15.5,.4,3.3,0]),sama(3,[9,4.6,16.5,0,3.2,0]),sama(4,[-13,3,30,0,7.2,0]),sama(5,[.3,-2.6,17,.1,-3.6,3.5])]);
 E.tiap(t=>{const n=t|0;O.forEach(k=>k.akar.visible=false);const ada=(k,o)=>{k.akar.visible=true;k.taruh(t,o)};
  pg.visible=n===2;M.visible=n>2;mb.visible=false;M.jadi(n===4?4:3);M.jalan(n===4?8:0);M._tangga=n===3;M.jalan(n===4?8:0);M.tembok.visible=n===3;M.dinding(t,{naik:.62});P.belah(n===5);pan.visible=n===5;pan.turun(1);kp.visible=n!==4;
  P.air(n===1?{depan:56,banjir:5,puncak:5,lebar:6}:{});P.halangan([]);kab(t,0,[-9,9]);pc(t,0,[[0,0,1]]);bt.visible=n===0;bt.position.set(1.6,P.tinggiAir(1.6,19,t)+.15,19);bt.rotation.y=.5;
  if(n===0){ada(O[0],{pos:[1.1,-.03,10.6],arah:.4,pose:'tunjuk'});ada(O[4],{pos:[.1,0,9.4],arah:.2,pose:'girang'})}
  if(n===1)ada(O[0],{pos:[.7,0,8.4],arah:0,pose:'cemas'});
  if(n===2)ada(O[0],{pos:[-1,3.5,1.4],arah:.3,pose:'girang'});
  if(n===3)ada(O[0],{pos:[1.6,0,6.3],arah:Math.PI-.3,pose:'dorong'});
  if(n===4)O.forEach((k,i)=>ada(k,{pos:[-4+i*1.5,P.tanahY(13),13],arah:i%2?1.5:-1.5,laju:1,fase:i,pose:i===1?'pegang':'diam'}));
  if(n===5)ada(O[0],{pos:[1.75,0,2.9],arah:.2,pose:'tengok'});
 });
}
