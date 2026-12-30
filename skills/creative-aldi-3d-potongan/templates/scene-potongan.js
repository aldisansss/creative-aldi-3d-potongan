// Adegan awal. Ganti isinya sesuai naskah; lihat docs/API.md dan examples/.
// Semua waktu dalam detik. E.at('kata') = detik kata itu diucapkan. t = detik video.
export default async function(E){
 const {ss,pop}=E;
 const W=E.dunia({lubang:[{id:'sumur',x:-1.1,lebar:1,dalam:-3.05,bulat:true}],air:[['dangkal',-2.25,-3.2]]});
 W.kampung();
 const orang=W.tokoh().main([[0,'diam',-2,-.6,.8],[.6,'gali',-2,-.6,.95],[3.6,'girang',-2,-.6,.5]]);
 const gali=[1.2,1.9,2.6,3.3],tanah=W.B.sembur(),papan=W.B.papan('3 METER',{w:1.1,h:.4});papan.position.set(.3,-1.6,.06);
 E.kamera([[0,[-.1,2,10.6,-.85,.95,-1],[-.35,1.7,9.2,-.95,.6,-.6]],[2,[-.35,1.7,9.2,-.95,.6,-.6],[-.5,.6,10.2,-1.1,-.65,0]]]);
 E.tiap(t=>{
  const d=-gali.reduce((s,g)=>s+ss(g,g+.22,t),0)*3.05/4;
  W.lubang.sumur.isi(d);tanah(t,gali,-1.1,d);papan.scale.setScalar(pop(t,3.7));orang.atur(t,{gali});
 });
}
