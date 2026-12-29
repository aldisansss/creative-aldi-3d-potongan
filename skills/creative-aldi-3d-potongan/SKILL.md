---
name: creative-aldi-3d-potongan
description: Bikin video Shorts/Reels/TikTok vertikal animasi 3D "dunia terbelah" (tanah, rumah, pipa, dan benda dipotong sehingga isi dalamnya kelihatan) dengan pola "kalau kamu… tapi… jadi… selamat, kamu berhasil bikin…", murni dari kode Three.js, sinkron dengan suara narasi per kata, lengkap subtitle dan efek suara, jadi MP4. Gunakan skill ini setiap kali user ingin animasi potongan/cross-section, video "gimana caranya bikin …", cara membuat atau cara kerja sumur, shower, septic tank, toren, pondasi, jalan, bangunan, bertahan hidup, animasi 3D edukasi, atau mengetik "mulai" untuk video dunia terbelah, meskipun nama skill tidak disebut. Skill ini juga membantu dari nol, yaitu mencari ide, menulis naskah, lalu membuat videonya setelah user mengirim suara.
---

# Creative Aldi 3D Potongan

Membuat video 3D vertikal yang memperlihatkan isi dalam sesuatu, dari ide sampai MP4. Semua gambar dibuat dengan kode Three.js; tidak memakai generator gambar, video AI, atau model 3D dari luar. Bicara ke user dengan Bahasa Indonesia santai, kecuali user memakai bahasa lain.

`SKILL` = folder berisi berkas ini. Semua perintah lewat satu pintu: `python3 "$SKILL/scripts/potong.py" <perintah>` (Windows: `python`).

| Berkas | Isi | Baca saat |
|---|---|---|
| `docs/IDE-NASKAH.md` | aturan inti (membuat sesuatu), pola cerita, topik kuat, cek fakta, contoh naskah | sebelum memberi ide atau menulis naskah |
| `docs/GAYA.md` | aturan gambar, warna, kamera, potongan, suara, daftar periksa | sebelum menyusun adegan |
| `docs/API.md` | dunia, lapisan tanah, tokoh, benda, partikel, bunyi | sebelum menulis `scene.js` |
| `examples/galeri.jpg` | tokoh, tanah, dan benda bawaan | lihat sebelum menyusun adegan |
| `examples/frame/`, `examples/transisi/` | frame hasil jadi dan urutan tiap perpindahan (`BACA.md` di dalamnya) | sama |
| `examples/sumur-bor/` | kode lengkap video 83 detik, 28 shot | saat butuh contoh lengkap |
| `examples/jalan-berlubang/` | kode pendek 15 detik, waktu diikat ke kata | contoh awal yang paling enak ditiru |
| `docs/ELEVENLABS.md` | menyambungkan ElevenLabs untuk efek suara | hanya kalau user mau |
| `docs/MASALAH.md` | software kurang, render lambat, gambar aneh | kalau ada yang gagal |

## 1. Pembuka

Kalau user bilang "mulai" atau sejenisnya tanpa materi, tanyakan posisinya (pakai kartu pilihan bila tersedia):

> Kamu udah sampai mana?
> 1. **Belum punya ide**
> 2. **Udah punya ide, belum punya naskah**
> 3. **Udah punya naskah dan suara**

Kalau dari pesannya sudah jelas, lewati pertanyaan ini dan masuk ke langkah yang cocok.

**Belum punya ide.** Tanya singkat mau tema apa (rumah, air, jalan, bertahan hidup, bangunan, bebas), kecuali user sudah menyebutnya. Lalu beri **5 ide** sesuai `docs/IDE-NASKAH.md`. Semua idenya tentang membuat sesuatu: dibuka hook, baru masalah, dan setiap masalah adalah alasan bendanya belum jadi. Sebut satu yang paling kamu sarankan dan alasannya. Tunggu user memilih.

**Punya ide, belum punya naskah.** Cek dulu fakta kuncinya (cari di web bila bisa), lalu tulis naskahnya sesuai `docs/IDE-NASKAH.md` dan lewati daftar periksanya sebelum dikirim. Tampilkan di **writing block** (kartu teks yang bisa disalin); bila tidak ada, pakai blok kode. Jangan pakai kutipan `>`. Isi blok hanya naskah yang dibacakan, tanpa penanda waktu. Terima revisi sampai user cocok.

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
$P new proyek/judul
$P suara proyek/judul suara.mp3 --naskah naskah.txt                    # atau --transkrip kata.json (boleh keduanya)
```

Keluarannya daftar kalimat dengan detiknya. Kalau ada tanda `!`, suara dan naskah kemungkinan berbeda: tanyakan ke user apa yang diucapkan di detik itu, perbaiki `naskah.txt`, ulangi. Jangan menebak, karena subtitle dan semua waktu gambar ikut salah. Tambahan opsional: `$P jeda proyek/judul "kata" 0.4` memberi hening setelah satu kata; kabari user bila dipakai.

## 3. Rancang adegan

Baca `docs/GAYA.md`, lihat `examples/galeri.jpg` dan contoh frame. Susun tabel pendek: detik, isi kalimat, apa yang bergerak, apa yang terbelah. Kirim ringkasannya ke user sebagai kabar, lalu lanjut tanpa menunggu.

Uji rancangannya:
- Bagian dalam yang terbelah sudah kelihatan dalam 3 detik pertama.
- Satu klausa, satu kejadian yang bisa dilihat. Kalau narator menyebut benda, bendanya muncul saat itu juga.
- Tiap "tapi" menunjukkan kenapa bendanya belum jadi, dan terlihat sebagai kegagalan nyata: ambrol, kering, keruh, berasap.
- Semua kejadian menumpuk di dunia yang sama, jadi shot penutup memperlihatkan semua yang sudah dibangun.
- Ceritanya masih terbaca kalau suaranya dimatikan.

Benda yang belum ada dirakit sendiri dari `W.kotak`, `W.tabung`, `W.bola`, dan bahan bawaan (lihat API). Jangan memaksakan sumur dan rumah untuk semua topik.

## 4. Tulis dan cek

Tulis `scene.js` dan `sfx.json` di folder proyek. Ikat waktu ke kata dengan `E.at('kata')`, bukan angka tebakan. Lalu lihat gambar diam, minimal satu per shot, ditambah urutan tiap gerakan penting:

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

Tanpa kartu grafis dan dengan 2 inti prosesor, satu frame butuh sekitar 0,7 sampai 1 detik. Jadi video 30 detik kira-kira 10 sampai 15 menit, video 80 detik 30 sampai 40 menit. Beri tahu user perkiraannya. Jalankan di latar belakang dan pantau jumlah frame di `cache/frame-*`; kalau terputus, jalankan perintah yang sama, frame yang sudah jadi tidak diulang.

Setelah selesai, buka `hasil/..._cek.jpg`, lalu kirim MP4-nya. Di pesan penutup, bilang bahwa kamu tidak bisa mendengar: minta user mengecek apakah efek suaranya pas dan tidak menutupi narator.

Revisi: ubah `scene.js` atau `sfx.json`, jalankan `video` lagi. Nama berkas otomatis naik (`-v2`, `-v3`). Kalau hanya `sfx.json` yang berubah, gambar tidak dirender ulang.

## Efek suara yang lebih hidup (opsional)

Bank bunyi bawaan sudah cukup untuk video lengkap. Kalau user mau suara yang lebih nyata: ia bisa mengirim berkas sendiri (taruh di folder proyek, panggil `{"berkas":"air.mp3", ...}` di `sfx.json`), atau memakai ElevenLabs sesuai `docs/ELEVENLABS.md`. Tawarkan ElevenLabs satu kali saja, sebutkan bahwa tidak wajib dan memakai kredit mereka. Jangan menunda video karena ini.
