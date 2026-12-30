# API

`scene.js` mengekspor satu fungsi. Semua waktu dalam detik; satuan panjang kira-kira 1 = 1 meter (tokoh setinggi 1,8).

```js
export default async function(E){
 const {ss,pc,pop,kf,lerp,clamp,at}=E;
 const W=E.alam(), P=W.alam, Gd=W.gedung;                  // dunia 3D utuh, pantai. Darat: E.alam({laut:false})
 P.bukit();P.rumput();P.kelapaBanyak([[-17,8],[23,6]]);
 const orang=W.tokoh(), pg=Gd.panggung();
 const datang=at('ombaknya');
 E.kamera([[0,[8,2.3,18,.9,3.1,0],[6,2,15,.6,3.4,0],0,50],[datang,[12,6.8,17,0,2.4,1],[10,6,15,0,2.2,1],0,50]]);
 E.tiap(t=>{
  P.air(t<datang?{}:{depan:lerp(34,-10,pc(datang,at('patah'),t))});
  pg.bangun(t,at('panggung'));
  orang.akar.visible=t<datang;orang.taruh(t,{pos:[4.4,0,7.6],arah:Math.PI+.5,pose:'angkat'});
 });
}
```

Dua jenis dunia: **`E.alam()`** = utuh (bawaan), **`E.dunia()`** = terbelah di `z=0` seperti maket. Tokoh, bahan, papan, partikel, dan bunyi sama untuk keduanya. Pilihannya di `docs/GAYA.md`.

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

`E.kamera([[mulai, [px,py,pz, tx,ty,tz], [px,py,pz, tx,ty,tz], lurus?, fov?], …])`: posisi lalu sasaran, awal lalu akhir. `fov` bawaan 35 (cocok untuk dunia terbelah); dunia utuh pakai 50. Untuk gerak khusus (mengikuti orang, memutar), isi awal dengan fungsi dan akhir dengan `null`: `[mulai, (u,t)=>[px,py,pz,tx,ty,tz], null, 0, 50]`, `u` 0..1 sepanjang shot. Tiap shot berakhir saat shot berikutnya mulai. Sambungan mulus: samakan akhir shot dengan awal shot berikutnya. `E.guncang(v)` dipanggil di dalam `tiap`; .006 getaran mesin, .05 benturan.

## Dunia utuh: `W = E.alam({...})`

| Opsi | Isi |
|---|---|
| `laut` | `true` (bawaan) = pantai: laut di `z` positif, garis pantai `z=16`, tanah datar untuk `z<9`, daratan ke arah `z` negatif. `false` = daratan datar berumput |
| `sungai` | `{z, lebar, dalam}`: alur sungai searah sumbu x, airnya langsung terisi |
| `jalan` | letak `z` jalan aspal (bawaan -19, dengan sungai -24); `false` = tanpa jalan |

Bangun pusat cerita di titik (0,0). `W.cuaca(mendung,terik)`, `W.tokoh`, `W.B` (papan, mobil, hujan, asap, debu, …), dan perakitan benda di bawah juga berlaku di sini. `W.scene.environmentIntensity` (.55) dinaikkan ke sekitar 1 untuk shot di bawah atap. `P = W.alam`:

| Pemandangan (sekali saja) | |
|---|---|
| `bukit(warna?, gugur?)` | bukit berhutan di belakang; `gugur` .4 = banyak daun kuning |
| `rumput(induk?, n?, kosong?)` | rumput di sekitar pusat; `kosong` `[x0,x1,z0,z1]` = petak tanpa rumput |
| `rindang([[x,z,tinggi]])`, `semak([[x,z,besar]])`, `kelapaBanyak([[x,z,skala]])` | |
| `kelapa(x,z,tinggi)` | satu kelapa untuk adegan; `.titik(0..1)` = titik di sepanjang batang |
| `rumah([[x,z,putar,warnaTembok,warnaAtap,skala]], induk?, jepang?)` | ukuran 7 x 5,4; beri jarak minimal 11 |
| `kota([[x,z,lebar,lantai,dalam,warna]])` | gedung bertingkat dengan jendela |
| `perahu(bawah,atas,garis,tiang?)` | mengembalikan benda; atur `.position` tiap frame |

Semua fungsi di atas menerima `induk`, jadi sekelompok pemandangan bisa disembunyikan sekaligus (`const kp=W.grup(0,0,0)`, lalu `kp.visible=false`), misalnya untuk pindah kota.

**Air**, tiap frame: `P.air({laut, depan, banjir, puncak, lebar, ombak, keruh, tumpuk, dalam})`. Tanpa isi = laut tenang.

| | |
|---|---|
| `depan` | letak `z` ujung ombak yang datang dari laut: 160 jauh di laut, 20 sampai pantai, 0 di pusat, -90 sudah lewat kampung |
| `banjir`, `puncak`, `lebar` | tinggi air di belakang ujung ombak, tambahan tinggi di puncaknya, landainya muka ombak |
| `laut` | tinggi laut biasa (-.55). Turunkan ke -3.6 = laut surut, dasar laut kelihatan |
| `ombak`, `keruh` | besar gelombang (.3), 0..1 warna cokelat |
| `tumpuk`, `dalam` | air menumpuk di depan bangunan di pusat; bagian dalam 7 x 7 kering bila `dalam:3.4`, terisi bila turun ke -7 |

Ombak raksasa di cakrawala: `{depan:60,banjir:5,puncak:5,lebar:6}`. Banjir kampung: `{depan:-120,banjir:1.2,ombak:.2}`, juga jalan di darat. `P.tinggiAir(x,z,t)` = tinggi muka air (untuk benda terapung), `P.ujung(x,t)` = letak ujung ombak di x, `P.tanahY(z,x)` = tinggi tanah, `P.basah(y)` = pasir basah sampai ketinggian y, `P.halangan([[x,z,jari],…])` = buih di sekeliling tiang, paling banyak 9.

**Efek air**, dibuat sekali lalu dipanggil tiap frame: `kabut(n)(t,kuat,[x0,x1],{besar,naik,geser,z})` uap di ujung ombak; `percik(n,warna,besar)(t,kuat,[[x,z,kuat,dy]],{tinggi,lebar})`; `semburan([[x,y]],z)(t,kuat)` air menyembur dari tembok bocor; `konfeti()(t,mulai,[x,y,z])`.

**Membelah sesaat**: `P.belah(true, z=3.5)` memotong dunia di bidang `z` dan memperlihatkan tanah berlapis di bawahnya; `P.belah(false)` kembali utuh. Panggil tiap frame. Kamera menghadap lurus dari depan, sekitar `[0,-3,17, 0,-4,3.5]`. Lapisannya diatur lewat `lapisan` seperti di bawah.

**Merakit rangka**: `P.batang([[a,b,tebal,tebal2?],…], bahan, induk?, bulat?)` batang lurus dari titik `a` ke `b`; `P.sebar(bentuk,bahan,n,i=>({p,r,s,c}),induk?)` ratusan benda.

### Bangunan: `Gd = W.gedung`

| Buat | Per frame |
|---|---|
| `panggung(x,z,induk?)` panggung kayu beratap, lantai 3,5 | `.bangun(t,mulai,jeda)` terakit, `.ambruk(0..1)`, `.naik(0..1)` titik di tangganya, `.bagian[i].visible` |
| `puing(x,z,n)` tumpukan kayu patah | |
| `menara()` di pusat; lantai 3,4 / 6,6 / 9,8 / 13 | `.bangun(t,mulai,n)` atau `.jadi(n)` lantai yang ada; `.tambah(t,mulai,3)` lantai keempat jatuh; `.jalan(0..8)` jalan landai memutar (6 = sampai lantai 9,8; 8 = 13); tangga sempit di depan tampil selama `.jalan(0)`, sembunyikan dengan `._tangga=false` sebelum memanggilnya; `.titikLandai(0..8)` → `[x,y,z,arah]`; `.jalurTangga(0..1)`; `.tiangXZ` |
| tembok lantai dasar menara | `.tembok.visible`, `.dinding(t,{naik:0..1, retak:0..1, jebol:detik, lepas:detik})` tersusun, menggembung, jebol ke dalam, atau dibongkar rebah ke luar |
| `pancang()` tiang pancang di bidang `P.belah` | `.turun(0..1)` |
| `menaraBaja()`, `menaraMini([[x,z,skala]])` | `.muncul(i=>0..1)` untuk menara mini |
| `pagar([[a,b],…],induk,{h,jarak,tebal,mat})` | |

`Gd.bahan`: `kayu beton betonG besi tepi`. Bangunan lain dirakit dari `P.batang`, `W.kotak`, dan bahan ini.

## Dunia terbelah: `W = E.dunia({...})`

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

`W.tokoh({baju,celana,kulit,warnaRambut,rambut,lengan,celanaPanjang,tinggi})`; `rambut`: `keriting` (bawaan), `pendek`, `panjang`, `hijab`, `helm`; `lengan:'panjang'`; `tinggi:.7` untuk anak. Tambahan: `rok:1`, `caping:1`, `tongkat:1` (pakai pose `pegang`, `bungkuk:.3`), `gendong:warna` (bayi, pose `pegang`).

**Bergerak bebas** (cara utama di dunia utuh), tiap frame: `.taruh(t,{pos:[x,y,z], arah, pose, laju, fase, bungkuk, panjat, duduk, gemetar, alat})`. `laju` 0 diam, 1 berjalan, 2 berlari (kaki mengayun; `pos` tetap kamu yang menggerakkan). `panjat:15` memeluk dan memanjat batang, `duduk:1` bersila, `fase` berbeda untuk tiap orang supaya kerumunan tidak seragam. Orang yang tidak dipakai: `akar.visible=false`.

**Jadwal pose** (cocok untuk dunia terbelah):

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
- Panjang: `hujan air ombak mesin siang seret` (`ombak` dengan `nada` .7 dalam, 1.2 berdesis)
- `hening` + `sampai`: semua efek mati di rentang itu

Kekerasan yang biasa: benturan .4-.55, pop .28, air .2, mesin .1-.17, hujan .12, ombak .15-.24, siang .06.
