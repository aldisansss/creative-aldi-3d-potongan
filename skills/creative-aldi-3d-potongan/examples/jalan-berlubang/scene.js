// Contoh pendek dengan topik lain: jalan aspal, bukan sumur. Semua waktu diikat ke kata lewat E.at().
export default async function(E){
 const {ss,pop,lerp,at}=E,X=.2;
 const masuk=at('masuk'),lembek=at('lembek'),mobil=at('mobil'),ambles=at('ambles'),D=E.DUR;
 const W=E.dunia({jalan:2.3,                                        // 2,3 meter terdepan tanpa rumput
  lapisan:[['aspal',-.22,{tegas:1}],['kerikil',-.62,{tegas:1}],['tanah',-2.6],['lempung',-6]],
  lubang:[{id:'bolong',x:X,lebar:.9,dalam:-.5}],air:[['resapan',-.62,-1.5,{kuat:.0}]]}),{B}=W;
 W.rumah();W.pagar(-7.4,-3);W.pagar(2.55,7);W.pohon([[-3.9,-6.5,3.4],[3.6,-6.8,3.7]]);W.bukit();
 // retakan: garis gelap tipis di permukaan potongan aspal
 const retak=[-.3,-.05,.24].map((d,i)=>{const g=W.grup(X+d,0,.004);for(let k=0;k<4;k++)W.tambah(W.kotak(.022,.16,.01),W.std(0x050505,1),(k%2?.02:-.02)+i*.004,-.07-k*.135,0,g).rotation.z=k%2?.3:-.3;return g});
 // kantong tanah lembek yang membesar di bawah retakan
 const lumpur=W.tambah(W.bola(1,40,24),W.prosedural({color:0x3b2a18,roughness:.35},'float n=fbm(p*5.);c*=.6+n*.9;',.02,10),X,-.95,-.12);
 const air=B.alir(90,{warna:0x58b8ff,besar:.024,sebar:.05,laju:.5,nyala:.3}),hujan=B.hujan(),pecah=B.sembur(0x2b2d31,60),cipratan=B.sembur(0x6b4a2a,50),mb=B.mobil(0xd8432f);mb.position.z=-.62;
 const panah=B.panah(0xf2b632,.5),papan=B.papan('TANAH LEMBEK',{latar:'#5a3d1f',w:1.3,h:.34});papan.position.set(X,-1.85,.08);
 const orang=W.tokoh({baju:0x3f8f8a}).main([[0,'tengok',-1.05,-.8,.9],[at('masalahnya'),'pikir',-1.05,-.8,.5],[at('tapi'),'tunjuk',-2.6,-1.5,.8],[mobil-.45,'diam',-1.5,-1.95,.6],[ambles+.1,'cemas',-1.5,-1.95,.7]]);
 E.kamera([[0,[-.2,1.9,8.8,-.3,.5,-.8],[0,1.5,7.6,-.15,.2,-.6]],[at('tapi'),[.5,.9,5.4,.15,-.4,0],[.45,.1,4.4,.18,-.65,0]],[at('airnya'),[.5,-.2,5.2,.2,-.95,0],[.4,-.3,4.8,.2,-1,0]],[mobil-.45,[-.3,1.6,8.6,-.2,.15,-.4],[.1,1.2,7.2,.1,0,-.3]]]);
 E.tiap(t=>{
  const basah=ss(masuk-.6,masuk,t),turun=ss(ambles-.05,ambles+.2,t),hj=ss(at('tapi')-.1,at('tapi')+.4,t)*(1-ss(mobil-.7,mobil-.45,t));
  W.cuaca(hj);hujan(t,hj,0);W.lubang.bolong.isi(-.24*turun);
  retak.forEach((g,i)=>{g.scale.setScalar(pop(t,.9+i*.25));g.position.y=-.24*turun});
  air(t,basah,retak.map((g,i)=>[[g.position.x,-.02],[g.position.x,-.55],[X+(i-1)*.5,-.95]]),masuk-.5);
  const b=ss(masuk,lembek+.2,t);lumpur.visible=b>.01;lumpur.scale.set(.2+.62*b,.1+.3*b,.16);lumpur.position.y=-.95-.05*turun;
  panah.visible=t<at('tapi');panah.position.set(X,.18+Math.abs(Math.sin(t*4))*.12,0);panah.scale.setScalar(pop(t,at('bolong')));papan.scale.setScalar(pop(t,lembek,mobil-.5));
  const u=ss(mobil-.45,ambles,t),jb=turun*(1+.12*Math.sin((t-ambles)*22)*Math.exp(-Math.max(0,t-ambles)*4));mb.visible=t>mobil-.45;mb.jalan(lerp(-6.5,X-.7,u));mb.position.y=-.02;mb.position.z=lerp(-1.1,-.5,u);mb.badan.rotation.z=-.09*jb;mb.badan.position.y=-.12*jb;mb.roda.forEach((w,i)=>{w.position.y=.23-(i>1?.2*turun:0)});
  pecah(t,[ambles],X,-.05,{lebar:.9,tinggi:1.6,z:.05});cipratan(t,[ambles+.03],X,-.2,{lebar:.7,tinggi:1.1,z:.1});
  orang.atur(t);E.guncang(ss(ambles,ambles+.05,t)*(1-ss(ambles+.2,ambles+.7,t))*.05);
 });
}
