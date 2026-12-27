# Creative Aldi 3D Potongan

Skill Claude untuk membuat video Shorts animasi 3D "dunia terbelah": tanah, pipa, dan rumah dipotong sampai isi dalamnya kelihatan, lalu ceritanya jalan dari "kalau kamu…" sampai "selamat, kamu berhasil bikin…". Semuanya dari kode, sinkron dengan suara narasi, jadi MP4 lengkap dengan subtitle dan efek suara.

![Contoh hasil](docs-assets/contoh.jpg)

> **Untuk AI:** kalau user mengunggah zip repo ini atau minta dipasangkan, ikuti [INSTALL_FOR_AI.md](INSTALL_FOR_AI.md). Di Claude web, kirim berkas `creative-aldi-3d-potongan.zip` yang sudah ada di dalam repo ini apa adanya. **Jangan membuat berkas `.skill` dan jangan mengemas ulang.**

## Cara pasang

1. Di halaman ini klik **Code > Download ZIP**.
2. Kirim zip itu ke Claude, lalu tulis: **pasang skill ini**.

**Kalau kamu di Claude web:** Claude akan memberikan berkas `creative-aldi-3d-potongan.zip`. Unduh, buka menu **[Plugins](https://claude.ai/plugins)**, klik **Add / Tambahkan**, pilih **Upload skill**, lalu unggah berkas itu. Selesai.

Mau lebih cepat? Unduh langsung [creative-aldi-3d-potongan.zip](creative-aldi-3d-potongan.zip) dari repo ini, lalu unggah lewat menu yang sama.

**Kalau kamu di Claude Code (desktop):** Claude akan mengecek software yang belum ada, minta izin, lalu memasang semuanya. Three.js sudah termasuk.

## Cara pakai

Ketik **mulai bikin video potongan 3D**. Kamu akan ditanya sudah sampai mana:

1. **Belum punya ide.** Kamu dapat 5 ide sesuai tema yang kamu mau: rumah, air, jalan, bangunan, bertahan hidup.
2. **Udah punya ide.** Naskahnya dibuatkan, kamu tinggal revisi.
3. **Udah punya naskah dan suara.** Kirim keduanya, videonya langsung dibuat.

Suaranya kamu buat sendiri (misalnya di situs ElevenLabs atau rekam sendiri), lalu unggah bersama naskahnya. Transkrip JSON boleh disertakan, tapi tidak wajib.

Render memakan waktu: tanpa kartu grafis, video 30 detik kira-kira 10 sampai 15 menit.

## Tokoh dan benda bawaan

![Tokoh dan benda](docs-assets/galeri.jpg)

Lima gaya tokoh dengan 15 pose, tanah berlapis yang bisa digali, rumah kampung, sumur, mesin bor, pipa, pompa, keran, ember, septic tank, toren, mobil, dapur, hujan, asap, debu, dan air. Benda lain bisa kamu minta.

## Efek suara lebih hidup (opsional)

Efek suara bawaan sudah lengkap. Kalau mau yang lebih nyata, sambungkan ElevenLabs di [claude.ai/customize/connectors](https://claude.ai/customize/connectors), pakai API key di Claude Code, atau kirim berkas suaramu sendiri. Tidak wajib, dan narasi tetap dari suara yang kamu unggah.

## Isi repo

| | |
|---|---|
| `creative-aldi-3d-potongan.zip` | skill siap pasang |
| `skills/creative-aldi-3d-potongan/` | sumber skill: engine, tokoh, benda, panduan, contoh frame dan transisi |
| `install.py` | pemasang untuk Claude Code |
| `build_zip.py` | membuat ulang zip setelah isi skill diubah |

Lisensi: [Creative Aldi Software License](LICENSE). Video yang kamu buat bebas dipakai dan dimonetisasi. Sumber pihak ketiga ada di [SUMBER.md](skills/creative-aldi-3d-potongan/SUMBER.md).
