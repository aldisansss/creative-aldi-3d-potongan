---
name: creative-aldi-3d-potongan
description: Bikin video Shorts/Reels/TikTok vertikal animasi 3D bergaya "Kalau kamu…, kamu udah…. Tapi…, jadi…. Selamat! Kamu udah…", murni dari kode Three.js (opsional Blender untuk tampilan sinematik realistis bila skill jalan di komputer user yang punya Blender), dengan dunia 3D utuh (pantai, tsunami, banjir, sungai, kampung, kota, bangunan, orang) atau dunia terbelah yang memperlihatkan isi tanah, sinkron dengan suara narasi per kata, lengkap subtitle dan efek suara, jadi MP4. Gunakan skill ini setiap kali user ingin video animasi 3D, video "kenapa … bentuknya begitu", "gimana caranya bikin …", cara kerja atau cara membuat bangunan, jembatan, menara, tanggul, sumur, jalan, kapal, bertahan hidup, bencana, animasi potongan/cross-section, animasi 3D edukasi, atau mengetik "mulai" untuk video 3D, meskipun nama skill tidak disebut. Skill ini juga membantu dari nol, yaitu mencari ide, menulis naskah, lalu membuat videonya setelah user mengirim suara.
---

# Creative Aldi 3D Potongan

Membuat video 3D vertikal tentang membuat sesuatu dari versi paling gampang sampai versi aslinya, dari ide sampai MP4. Bawaannya **dunia 3D utuh**; dunia terbelah dipakai kalau ceritanya memang ada di dalam tanah atau di dalam benda. Semua gambar dibuat dengan kode Three.js; tidak memakai generator gambar, video AI, atau model 3D dari luar. Jalur Blender (`docs/BLENDER.md`) hanya tambahan opsional; bawaannya tetap Three.js. Bicara ke user dengan Bahasa Indonesia santai, kecuali user memakai bahasa lain.

`SKILL` = folder berisi berkas ini. Semua perintah lewat satu pintu: `python3 "$SKILL/scripts/potong.py" <perintah>` (Windows: `python`).

| Berkas | Isi | Baca saat |
|---|---|---|
| `docs/IDE-NASKAH.md` | pola wajib "Kalau kamu …, kamu udah …", memilih topik, cek fakta, contoh naskah | sebelum memberi ide atau menulis naskah |
| `docs/GAYA.md` | utuh atau terbelah, komposisi, warna, kamera, perpindahan, suara, daftar periksa | sebelum menyusun adegan |
| `docs/API.md` | dunia utuh, air dan ombak, bangunan, dunia terbelah, tokoh, benda, partikel, bunyi | sebelum menulis `scene.js` |
| `examples/galeri-alam.jpg`, `examples/galeri.jpg` | pemandangan, bangunan, dan orang untuk dunia utuh; tanah dan benda untuk dunia terbelah | lihat sebelum menyusun adegan |
| `examples/utuh/` | frame dan perpindahan dari video 3D utuh yang sudah jadi (`BACA.md` di dalamnya) | sama |
| `examples/menara-tsunami/` | kode 31 detik, 11 shot, dunia utuh, waktu diikat ke kata | **contoh pertama yang ditiru** |
| `examples/frame/`, `examples/transisi/` | frame dan perpindahan dunia terbelah | hanya untuk video terbelah |
| `examples/jalan-berlubang/`, `examples/sumur-bor/` | kode dunia terbelah: pendek 15 detik, dan lengkap 83 detik | hanya untuk video terbelah |
| `docs/ELEVENLABS.md` | menyambungkan ElevenLabs untuk efek suara | hanya kalau user mau |
| `docs/MASALAH.md` | software kurang, render lambat, gambar aneh | kalau ada yang gagal |
| `docs/BLENDER.md` | jalur Blender opsional: kapan boleh, alur, gaya sinematik gelap-terang, jarak kamera, masalah render | hanya di komputer user yang punya Blender, dan user mau |
| `examples/blender-kulkas/` | kode Blender 76 detik, 33 shot, dan 8 frame hasilnya | hanya untuk jalur Blender |

## 1. Pembuka

Kalau user bilang "mulai" atau sejenisnya tanpa materi, tanyakan posisinya (pakai kartu pilihan bila tersedia):

> Kamu udah sampai mana?
> 1. **Belum punya ide**
> 2. **Udah punya ide, belum punya naskah**
> 3. **Udah punya naskah dan suara**

Kalau dari pesannya sudah jelas, lewati pertanyaan ini dan masuk ke langkah yang cocok.

**Belum punya ide.** Langsung beri **5 ide** di chat sesuai `docs/IDE-NASKAH.md`, campuran beberapa tema, tanpa menanyakan tema dulu. Kalau user sudah menyebut tema, semua ide mengikuti tema itu. Setiap ide harus lolos kerangka "Kalau kamu …, kamu udah …. Tapi …, jadi …. Selamat! Kamu udah …". Sebut satu yang paling kamu sarankan dan alasannya. Tunggu user memilih.

**Punya ide, belum punya naskah.** Cek dulu fakta kuncinya (cari di web bila bisa), lalu tulis naskahnya dengan pola wajib di `docs/IDE-NASKAH.md` dan lewati daftar periksanya sebelum dikirim. Hook atau kalimat yang ditulis user dipakai persis, jangan diubah. Tampilkan di **writing block** (kartu teks yang bisa disalin); bila tidak ada, pakai blok kode. Jangan pakai kutipan `>`. Isi blok hanya naskah yang dibacakan, tanpa penanda waktu. Terima revisi sampai user cocok.

**Naskah sudah cocok.** Minta user membuat suaranya sendiri, lalu kirim ke chat:
1. file suara (mp3/wav), misalnya dari situs ElevenLabs atau rekaman sendiri;
2. naskah final kalau ada yang diubah;
3. transkrip JSON dengan waktu per kata, **kalau ada**. Tidak wajib.

Suara narasi selalu lewat unggahan, meskipun API atau konektor ElevenLabs terpasang: lebih stabil dan hemat. Jangan menawarkan membuatkan suara.

**Suara sudah ada.** Langsung kerjakan videonya tanpa minta izin lagi. Bila suara ada tapi naskah dan transkrip tidak ada, minta naskahnya.

## 2. Siapkan

```bash
P="python3 $SKILL/scripts/potong.py"
$P cek --uji                                                          # ada yang KURANG? lihat docs/MASALAH.md
$P new proyek/judul                                                    # dunia 3D utuh; tambah --potongan untuk dunia terbelah
$P suara proyek/judul suara.mp3 --naskah naskah.txt                    # atau --transkrip kata.json (boleh keduanya)
```

Keluarannya daftar kalimat dengan detiknya. Kalau ada tanda `!`, suara dan naskah kemungkinan berbeda: tanyakan ke user apa yang diucapkan di detik itu, perbaiki `naskah.txt`, ulangi. Jangan menebak, karena subtitle dan semua waktu gambar ikut salah. Tambahan opsional: `$P jeda proyek/judul "kata" 0.4` memberi hening setelah satu kata; kabari user bila dipakai.

## 3. Rancang adegan

**Mesin gambar.** Bawaannya Three.js. Kalau skill jalan di komputer user (bukan chat web) dan `python "$SKILL/blender/blender.py" cek` menemukan Blender, ikuti `docs/BLENDER.md`: pakai Blender hanya kalau user memintanya, atau tanyakan sekali dan pakai hanya kalau user setuju. Selain itu, lanjut dengan Three.js seperti di bawah.

Baca `docs/GAYA.md`, tentukan **utuh atau terbelah**, lalu lihat galeri dan contoh frame-nya. Susun tabel pendek: detik, isi kalimat, tempat dan sudut kamera, apa yang bergerak. Kirim ringkasannya ke user sebagai kabar, lalu lanjut tanpa menunggu.

Uji rancangannya:
- Dalam 1 detik pertama sudah ada ancaman atau tindakan yang bergerak, bukan pemandangan kosong.
- Satu klausa, satu kejadian yang bisa dilihat. Kalau narator menyebut benda, bendanya muncul saat itu juga.
- Tiap "tapi" terlihat sebagai kegagalan nyata: patah, jebol, kebanjiran, macet, ambles, kering.
- Tiap "jadi" memperlihatkan bendanya terakit atau berganti di tempat yang sama.
- Dunia utuh: tanah dibelah hanya di shot yang membahas isi tanah.
- Sudut kamera berganti: dari belakang tokoh, udara, dekat, dari dalam, sejajar orang berlari. Jangan semua dari depan.
- Ceritanya masih terbaca kalau suaranya dimatikan.

Benda yang belum ada dirakit sendiri dari `P.batang`, `W.kotak`, `W.tabung`, `W.bola`, dan bahan bawaan (lihat API). Menara dan panggung adalah contoh, bukan keharusan: jembatan, kapal, bunker, mercusuar, dan lainnya dirakit dengan cara yang sama. Jangan memaksakan benda bawaan untuk semua topik.

## 4. Tulis dan cek

Tulis `scene.js` dan `sfx.json` di folder proyek; untuk dunia utuh, mulai dari susunan `examples/menara-tsunami/scene.js` (daftar waktu shot `T`, daftar kamera, lalu isi tiap shot). Ikat waktu ke kata dengan `E.at('kata')`, bukan angka tebakan. Lalu lihat gambar diam, minimal satu per shot, ditambah urutan tiap gerakan penting:

```bash
$P still proyek/judul 0.5,3.2,7,11.4,15       # -> cek/lembar.jpg
$P strip proyek/judul 38.1 40.9               # -> cek/strip.jpg, urutan satu gerakan
$P video proyek/judul --draf                  # opsional: 540x960, 12 fps, untuk cek alur
```

Buka gambarnya dan periksa daftar di akhir `docs/GAYA.md`. Perbaiki sampai bersih; mengecek gambar diam jauh lebih murah daripada merender ulang.

## 5. Render dan kirim

```bash
$P video proyek/judul --nama Judul
```

Tanpa kartu grafis dan dengan 2 inti prosesor, satu frame butuh sekitar 0,7 sampai 1 detik (terbelah) atau 1,3 sampai 1,7 detik (utuh). Jadi video 30 detik kira-kira 10 sampai 25 menit, video 80 detik 30 sampai 70 menit. Beri tahu user perkiraannya. Jalankan di latar belakang dan pantau jumlah frame di `cache/frame-*`; kalau terputus, jalankan perintah yang sama, frame yang sudah jadi tidak diulang.

Setelah selesai, buka `hasil/..._cek.jpg`, lalu kirim MP4-nya. Di pesan penutup, bilang bahwa kamu tidak bisa mendengar: minta user mengecek apakah efek suaranya pas dan tidak menutupi narator.

Revisi: ubah `scene.js` atau `sfx.json`, jalankan `video` lagi. Nama berkas otomatis naik (`-v2`, `-v3`). Kalau hanya `sfx.json` yang berubah, gambar tidak dirender ulang.

## Efek suara yang lebih hidup (opsional)

Bank bunyi bawaan sudah cukup untuk video lengkap. Kalau user mau suara yang lebih nyata: ia bisa mengirim berkas sendiri (taruh di folder proyek, panggil `{"berkas":"air.mp3", ...}` di `sfx.json`), atau memakai ElevenLabs sesuai `docs/ELEVENLABS.md`. Tawarkan ElevenLabs satu kali saja, sebutkan bahwa tidak wajib dan memakai kredit mereka. Jangan menunda video karena ini.
