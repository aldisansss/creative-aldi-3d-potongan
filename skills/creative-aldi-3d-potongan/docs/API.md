# API

`scene.js` mengekspor satu fungsi. Semua waktu dalam detik; satuan panjang kira-kira 1 = 1 meter (tokoh setinggi 1,8).

```js
export default async function(E){
 const {ss,pc,pop,kf,lerp,clamp,at}=E;
 const W=E.dunia({ lubang:[{id:'sumur',x:-1.1,lebar:1,dalam:-3,bulat:true}] }), {B}=W;
 W.kampung();
 const orang=W.tokoh().main([[0,'diam',-2,-.6,.8],[at('gali'),'gali',-2,-.6,.95]]);
 E.kamera([[0,[-.1,2,10.6,-.85,.95,-1],[-.35,1.7,9.2,-.95,.6,-.6]]]);
 E.tiap(t=>{ W.lubang.sumur.isi(-3*ss(at('gali'),at('gali')+2,t)); orang.atur(t,{gali:[at('gali')+.5]}); });
}
```

Adegan harus murni fungsi dari `t`: jangan menyimpan keadaan antar frame dan jangan pakai `Math.random()`, karena frame dirender terpisah dan tidak berurutan.

## Waktu

| | |
|---|---|
| `E.at('kata', ke=0)` | detik kata (atau frasa) mulai diucapkan; `ke` = kemunculan ke berapa, dari 0 |
| `E.akhir('kata', ke=0)` | detik selesai diucapkan |
| `ss(a,b,t)` / `pc(a,b,t)` | 0→1 halus / lurus antara a dan b |
| `pop(t,a,b?)` | skala: muncul memantul di a, hilang di b |
| `kf(t,[[t0,v0],[t1,v1],…])` | keyframe halus |
| `E.DUR` | durasi video |

## Kamera

`E.kamera([[mulai, [px,py,pz, tx,ty,tz], [px,py,pz, tx,ty,tz], lurus?], …])`: posisi lalu sasaran, awal lalu akhir. Tiap shot berakhir saat shot berikutnya mulai. Sambungan mulus: samakan akhir shot dengan awal shot berikutnya. `E.guncang(v)` dipanggil di dalam `tiap`; .006 getaran mesin, .05 benturan.

## Dunia: `W = E.dunia({...})`

| Opsi | Isi |
|---|---|
| `lapisan` | `[['humus',-.9],['tanah',-3.16],['lempung',-4.96],['pasir',-7.25],['batu',-11]]` (bawaan): nama dan batas bawah. Nama lain: `kapur`, `lumpur`, `aspal`, `beton`, `kerikil`. Argumen ketiga menimpa sifatnya: `{warna:[r,g,b], halus:0..1, batu:[jumlah,kecil,besar], tegas:1}`; `tegas` = garis batas lurus |
| `lubang` | `[{id, x, lebar, dalam, z?, bulat?, atas?, tutup?}]`. `bulat` memberi dinding melengkung (z -.2 untuk pipa). `atas:-.3` = ruang tertutup di bawah tanah. `tutup:false` = kosong sejak awal |
| `air` | `[[nama, atas, bawah, {kuat}]]`: tanah yang jenuh air |
| `gundul` | `[[x0,x1,z0,z1]]`: petak tanpa rumput |
| `jalan` | lebar (meter) bagian depan tanpa rumput, untuk jalan atau lantai. `rumput:false` = tanpa rumput sama sekali |

Per frame: `W.lubang.id.isi(y)` isi tanah sampai ketinggian y (0 penuh, `dalam` kosong); `W.airTanah.nama.atas.value` dan `.keruh.value`; `W.sorot.lempung.value` 0..1 menyalakan satu lapisan; `W.cuaca(mendung 0..1, terik 0..1)`; `W.kering(0..1)` rumput menguning. `W.hindar(x, jarak)` menggeser x supaya tidak jatuh di lubang.

Pemandangan (panggil sekali): `W.kampung()` = semuanya, atau satu per satu `W.rumah(x,z,{tembok,pintu,genteng})`, `W.pagar(x0,x1)`, `W.jemuran(x,z)`, `W.pohon([[x,z,tinggi]])`, `W.bukit()`, `W.pisang(x,z)`. `W.meja(40)` membuat dapur terpisah di x=40; permukaan mejanya di y=.845, tokoh berdiri di z=-.75 dengan `tambahY:.03`.

## Merakit benda sendiri

`W.tambah(bentuk, bahan, x,y,z, induk?, bayangan?)`, `W.grup(x,y,z,induk?)`, `W.kotak(p,t,l)`, `W.tabung(rAtas,rBawah,tinggi)`, `W.bola(r)`, `W.kapsul(r,p)`, `W.cincin(r,tebal,busur?)`, `W.setengah(r,bahan)` (tabung terbelah, atas di y=0, panjang = `scale.y`), `W.banyak(bentuk,bahan,n,i=>({p,r,s,c}))` untuk ratusan benda. `E.THREE` tersedia untuk bentuk lain.

Bahan: `W.std(warna,kasar,logam,{...})`, `W.bh('kayu'|'bambu'|'beton'|'aspal'|'baja'|'kuningan'|'besi'|'pvc'|'kaca')`, `W.bahan.tembok(warna)`, `W.bahan.genteng(warna)`, `W.bahan.air(warna,arah)` (`arah` 1 = mengalir turun; `.keruh(0..1)`), `W.bahanTanah2`, dan `W.prosedural({color,roughness}, 'c*=.7+fbm(p*4.)*.6;', tonjolan, skala)`: GLSL dengan `p` posisi dunia, `c` warna, `fbm`, `h31`, `uT`.

## Tokoh

`W.tokoh({baju,celana,kulit,warnaRambut,rambut,lengan,celanaPanjang,tinggi})`; `rambut`: `keriting` (bawaan), `pendek`, `panjang`, `hijab`, `helm`; `lengan:'panjang'`; `tinggi:.7` untuk anak.

`.main([[detik, pose, x, z, arah, lamaJalan?], …])`. Arah: 0 menghadap penonton, positif menoleh ke kanan layar. Pindah kurang dari .35 meluncur halus; lebih jauh langsung pindah (samakan dengan potongan kamera) atau berjalan bila `lamaJalan` diisi. Pose: `diam sedih pikir gali pegang girang tengok angkat tuang tunjuk pasrah cemas bangga dorong jongkok`.

`.atur(t,{gali:[detik tiap cangkulan], alat:'cangkul'|'baskom', getar, gemetar, tambahY})` tiap frame. Alat baru: `orang.alat.palu = W.grup(0,.5,0,orang.badan)`, isi, lalu `alat:'palu'`. `orang.akar.visible=false` menyembunyikan.

## Benda: `W.B`

| Buat | Per frame |
|---|---|
| `papan(teks\|[baris],{latar,tulis,w,h,ukuran,tiang})` | `.position`, `.scale.setScalar(pop(...))` |
| `meteran(x0,x1,y)` | `m(0..1)` |
| `panah(warna,panjang)`, `tanda(true\|false)` | `.position`, `.visible` |
| `pipa({x,z,r})` | `.atur(atas,bawah)`; `.celah(y,n,jarak)` daftar celah; `.air()` → `.atur(bawah,atas)`, `.keruh(u)` |
| `kerikil({x,z,dalam,luar,bawah,tinggi})` | `k(t, mulai, lama)` |
| `semen({x,z,dalam,luar,dasar})` | `.atur(0..1)` |
| `cincinSumur(x,n)`, `timba(x)`, `airSumur(x,dasar)` | `[i].position.y`, `.turun(y)`, `.atur(tinggi,keruh)` |
| `mesinBor(x,z)` | `.atur(t, y ujung bor, nyala, turun 0..1)` |
| `pompa(x,z)`, `pompaCelup(x,z)` | `.atur(t,nyala,berat)`, `.atur(y,ujungKabel)` |
| `keran(x,z)`, `ember(x,z)`, `pancuran(bahan)` | `.gagang.rotation.y`, `.isi(t,0..1,mengucur)`, `.atur(x,y,z,tinggi,u)`; `keran.ujung` = titik keluarnya air |
| `septicTank(x)` (lubang lebar 1.5, atas -.3, dalam -1.75, tutup:false), `toren(x,z,kaki)` | diam |
| `mobil(warna)` | `.jalan(x)` memutar roda; `.badan`, `.roda` |
| `gelas(x)`, `kacaPembesar(kuman)`, `stripUji(x)`, `kompor(x)` | `.hidup(t,mulai)`, `.didih(t,0..1)` |

Partikel, semuanya dipanggil tiap frame dengan `kuat` 0..1 (0 = hilang):

`hujan()(t,kuat,x)`, `asap(warna)(t,kuat,x,y,z)`, `debu(warna)(t,kuat,x,y,z,{lebar,tinggi})`, `sembur(warna)(t,[detik],x,y,{lebar,tinggi,z})` sekali per detik di daftar, `kilau()(t,kuat,x,y)`, `konfeti()(t,mulai)`, `alir(n,{warna,besar,sebar,laju,nyala,bentuk})(t,kuat,jalur|[jalur],mulai)` butir yang menyusuri titik `[x,y,z]` (rembesan, arus, udara). Untuk gerak khusus: `butiran(n,bahan,bentuk,warna)` → `.taruh(i,x,y,z,skala)` lalu `.kirim()`; angka acak tetapnya di `B.acak[i]`.

## `proyek.json`

`subtitle`: `{pakai, posisi:.656, ukuran:82, kata:3, huruf:19, huruf_kecil:true}`. `volume_sfx` mengatur semua efek sekaligus. `ekor` = hening setelah narasi (detik).

## `sfx.json`

```json
[{"bunyi":"gali","t":{"kata":"gali","geser":0.1},"keras":0.5},
 {"bunyi":"hujan","t":"hujan","sampai":{"kata":"kering","geser":-0.2},"keras":0.12},
 {"berkas":"air.mp3","t":12.5,"keras":0.3}]
```

`t`/`sampai`: angka, `"kata"`, atau `{"kata","ke","akhir":true,"geser"}`. Sifat lain: `d`, `nada`, `jumlah`, `jarak`, `kasar`, `keras`, `pan` -1..1, `gema`, `masuk`, `keluar`, `rendah`/`tinggi` (filter Hz).

- Sekali: `debuk butir gali pop pop_naik desir lonceng berhasil runtuh petir surut bip letup benturan ketuk`
- Panjang: `hujan air mesin siang seret`
- `hening` + `sampai`: semua efek mati di rentang itu

Kekerasan yang biasa: benturan .4-.55, pop .28, air .2, mesin .1-.17, hujan .12, siang .06.
