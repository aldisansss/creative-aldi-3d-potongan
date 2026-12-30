# Creative Aldi 3D Potongan

Skill Claude untuk membuat video Shorts animasi 3D tentang membuat sesuatu, dari versi paling gampang sampai versi aslinya. Semuanya dari kode, sinkron dengan suara narasi, jadi MP4 lengkap dengan subtitle dan efek suara.

Ada dua jenis gambar, dan satu video bisa memakai keduanya:

- **Dunia 3D utuh**: pantai, tsunami, banjir, sungai, kampung, kota, bangunan, dan orang-orangnya.
- **Dunia terbelah**: tanah, pipa, dan rumah dipotong sampai isi dalamnya kelihatan.

![Contoh hasil](docs-assets/contoh.jpg)

> **Untuk AI:** kalau user mengunggah zip repo ini atau minta dipasangkan, ikuti [INSTALL_FOR_AI.md](INSTALL_FOR_AI.md). Di Claude web, kirim berkas `creative-aldi-3d-potongan.zip` yang sudah ada di dalam repo ini apa adanya. **Jangan membuat berkas `.skill` dan jangan mengemas ulang.**

## Cara pasang

1. Di halaman ini klik **Code > Download ZIP**.
2. Kirim zip itu ke Claude, lalu tulis: **pasang skill ini**.

**Kalau kamu di Claude web:** Claude akan memberikan berkas `creative-aldi-3d-potongan.zip`. Unduh, buka menu **Plugins**, klik **Add / Tambahkan**, pilih **Upload skill**, lalu unggah berkas itu. Selesai.

Mau lebih cepat? Unduh langsung [creative-aldi-3d-potongan.zip](creative-aldi-3d-potongan.zip) dari repo ini, lalu unggah lewat menu yang sama.

**Kalau kamu di Claude Code (desktop):** Claude akan mengecek software yang belum ada, minta izin, lalu memasang semuanya. Three.js sudah termasuk.

## Cara pakai

Ketik **mulai bikin video 3D**. Kamu akan ditanya sudah sampai mana:

1. **Belum punya ide.** Kamu langsung dapat 5 ide. Mau tema tertentu? Sebut saja, misalnya rumah, air, jalan, bangunan, atau bertahan hidup.
2. **Udah punya ide.** Naskahnya dibuatkan, kamu tinggal revisi.
3. **Udah punya naskah dan suara.** Kirim keduanya, videonya langsung dibuat.

Suaranya kamu buat sendiri (misalnya di situs ElevenLabs atau rekam sendiri), lalu unggah bersama naskahnya. Transkrip JSON boleh disertakan, tapi tidak wajib.

Render memakan waktu: tanpa kartu grafis, video 30 detik kira-kira 10 sampai 25 menit, video 80 detik 30 sampai 70 menit.

## Pola ceritanya

```
Kalau kamu …, kamu udah ….
Tapi …, jadi ….
Tapi …, jadi ….
Selamat! Kamu udah ….
```

Topiknya bebas, asal versi gampangnya sudah bisa disebut punya bendanya. Misalnya: "Kalau kamu rebahin batang pohon di atas sungai, kamu udah punya jembatan."

## Yang sudah tersedia

**Dunia 3D utuh**

![Dunia utuh](docs-assets/galeri-alam.jpg)

Pantai, laut yang bisa jadi tsunami atau surut, banjir, sungai, kelapa, bukit, kampung, kota, perahu, panggung kayu, menara beton dengan tangga dan jalan landai, serta orang-orang yang bisa berjalan, berlari, memanjat, dan duduk.

**Dunia terbelah**

![Tokoh dan benda](docs-assets/galeri.jpg)

Tanah berlapis yang bisa digali, rumah kampung, sumur, mesin bor, pipa, pompa, keran, ember, septic tank, toren, mobil, dapur, hujan, asap, debu, dan air.

Benda lain bisa kamu minta; Claude merakitnya dari kode.

**Pilihan Blender (sinematik)**

![Contoh Blender](skills/creative-aldi-3d-potongan/examples/blender-kulkas/frame/08-penutup-hasil-jadi.jpg)

Bawaannya tetap Three.js. Kalau kamu memakai Claude Code dan komputermu punya [Blender](https://www.blender.org/download/), kamu bisa memilih Blender untuk tampilan yang lebih realistis: cahaya gelap-terang, kayu, logam, kaca, dan benda di dalam ruangan. Claude akan bertanya dulu sebelum memakainya. Render Blender jauh lebih lama (video 76 detik sekitar 2,5 jam dengan kartu grafis RTX 3060). Contohnya ada di `skills/creative-aldi-3d-potongan/examples/blender-kulkas/`.

## Efek suara lebih hidup (opsional)

Efek suara bawaan sudah lengkap. Kalau mau yang lebih nyata, sambungkan ElevenLabs di [claude.ai/customize/connectors](https://claude.ai/customize/connectors), pakai API key di Claude Code, atau kirim berkas suaramu sendiri. Tidak wajib, dan narasi tetap dari suara yang kamu unggah.

## Isi repo

| | |
|---|---|
| `creative-aldi-3d-potongan.zip` | skill siap pasang |
| `skills/creative-aldi-3d-potongan/` | sumber skill: engine, dunia, tokoh, benda, panduan, contoh frame, transisi, dan kode; folder `blender/` untuk jalur Blender opsional |
| `install.py` | pemasang untuk Claude Code |
| `build_zip.py` | membuat ulang zip setelah isi skill diubah |

Lisensi: [Creative Aldi Software License](LICENSE). Video yang kamu buat bebas dipakai dan dimonetisasi. Sumber pihak ketiga ada di [SUMBER.md](skills/creative-aldi-3d-potongan/SUMBER.md).
