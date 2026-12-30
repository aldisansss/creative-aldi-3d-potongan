// Adegan awal: dunia 3D utuh. Ganti isinya sesuai naskah; lihat docs/API.md dan examples/. (Dunia terbelah: scene-potongan.js)
// Semua waktu dalam detik. E.at('kata') = detik kata itu diucapkan. t = detik video.
export default async function(E){
 const {ss,pc,lerp}=E,W=E.alam({laut:false,sungai:{z:0,lebar:6,dalam:1.7}}),P=W.alam;
 P.bukit();P.rumput(undefined,9000,[-2.4,2.4,-14,30]);P.rindang([[-9,-9,7],[10,-12,8],[-17,-15,8],[20,-8,7]]);P.semak([[-5,-5,1],[6,-5.4,1.2],[-6.5,5,1]]);P.rumah([[-11,-33,.1,0xe9d3a6,0xa8492f,1],[4,-34,-.1,0x9fc3c9,0x44709a,1],[19,-33,.05,0xd98f6a,0x86402f,1]]);
 const batang=W.tambah(W.tabung(.3,.38,9.4,22),W.bh('kayu'),0,.12,0);batang.rotation.x=Math.PI/2;
 const orang=W.tokoh(),debu=W.B.debu(0xb39a74,60);
 E.kamera([[0,[10,3.6,12.5,.5,1.7,1.6],[8.6,3.0,10.6,.4,1.2,1.4],0,50],[2.6,[-5.5,2.4,6.4,.2,1.1,1.5],[-4.4,2.2,3.4,.1,1.2,-1.4],0,50]]);
 E.tiap(t=>{
  const u=ss(.5,1.3,t);batang.rotation.x=lerp(.05,Math.PI/2,u*u);batang.position.set(0,lerp(4.7,.12,u*u),lerp(4.2,0,u*u));     // batang rebah ke seberang
  debu(t,ss(1.2,1.3,t)*(1-ss(1.9,2.4,t)),0,.1,-4.4,{lebar:1.6,tinggi:.8});
  const v=pc(2.6,5.8,t);orang.taruh(t,t<2.6?{pos:[1.3,0,5.6],arah:Math.PI+.2,pose:t<1.4?'dorong':'bangga'}:{pos:[0,.5,lerp(3.6,-3.4,v)],arah:Math.PI,laju:1});
 });
}
