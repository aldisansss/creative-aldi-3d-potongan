# Gaya

Lihat `examples/utuh/` (dunia utuh), `examples/frame/` dan `examples/transisi/` (dunia terbelah) dulu; aturan di bawah menjelaskan kenapa gambarnya begitu.

## Utuh atau terbelah?

**Bawaannya dunia 3D utuh.** Yang membuat orang menonton adalah kejadiannya: ombak datang, tiang patah, tembok jebol, orang lari. Potongan tanah hanyalah satu alat.

| Pertanyaan | Pilih |
|---|---|
| Kejadiannya di atas tanah, melibatkan orang, air, bangunan, tempat | utuh: `E.alam()` |
| Utuh, tapi satu dua kalimat membahas isi tanah (pondasi, pancang, akar) | utuh, lalu `P.belah(true)` hanya di shot itu |
| Hampir seluruh cerita terjadi di bawah tanah (sumur, septic tank, terowongan, pipa) | terbelah: `E.dunia()` |

Jangan membelah sesuatu hanya karena bisa. Dalam video utuh, potongan paling banyak seperempat dari jumlah shot.

## Komposisi

- Subtitle ada di 65,6% tinggi layar. Jangan taruh papan, wajah, atau kejadian di antara 62% dan 70%.
- Sisakan 15% terbawah dan sisi kanan bawah dari hal penting, karena tertutup tombol aplikasi.
- Satu pusat perhatian per shot. Yang tidak dipakai disembunyikan.
- Utuh: pusat kejadian di 30 sampai 58% dari atas. Ada tiga lapis: sesuatu di depan, kejadian di tengah, pemandangan di belakang (bukit, rumah, laut). Layar tidak boleh separuhnya hanya air atau pasir kosong; isi dengan puing, perahu, orang, atau dekatkan kamera.
- Terbelah: permukaan tanah di 35 sampai 45% dari atas. Bagian atas kehidupan sehari-hari, bagian bawah rahasianya.

## Dunia utuh

- **Satu tempat untuk seluruh video.** Bangun di titik (0,0); versi berikutnya berdiri di tempat versi sebelumnya, jadi penonton melihatnya naik kelas.
- **Bahaya terlihat besar dari mata tokoh.** Tampilkan ancaman bersama punggung atau kepala tokoh supaya ukurannya terasa.
- **Kegagalan dilihat dari sisi yang paling parah**: tiang patah dari dekat, tembok jebol dari dalam dengan pecahan ke arah kamera.
- **Orang selamat.** Saat sesuatu runtuh atau tersapu, tidak ada orang di situ. Setelahnya baru tampilkan mereka berdiri menatap puingnya.
- **Angka jadi benda.** "Dari 50 jadi 500" = menara kecil bermunculan. "Lebih tinggi 30%" = papan di meteran.
- **Orang beragam**: anak, nenek bertongkat, ibu menggendong, caping, hijab. Kerumunan 12 sampai 22 orang sudah terasa sekampung.

## Dunia terbelah

- Bidang potong ada di `z=0`. Benda bawah tanah duduk di `z` negatif sedikit dan dipotong setengah (`W.setengah`, `B.pipa`), sehingga isinya terlihat.
- Lapisan tanah harus berbeda warna **dan** tekstur. Bahan rapat halus, bahan berpori kasar.
- Lubang berubah kedalaman bersamaan dengan gerakan tokoh atau alat, jangan muncul begitu saja.

## Warna sebagai arti

| Warna | Arti |
|---|---|
| biru | air bersih, laut tenang |
| cokelat | kotor, tanah, lumpur, banjir |
| hijau | aman, berhasil |
| merah | bahaya, berat, gagal |
| kuning | tokoh, penunjuk, ukuran |

Pakai artinya konsisten.

## Gerak

- Tiap 2 sampai 4 detik ada perubahan yang terlihat. Tidak ada layar diam lebih dari 2 detik.
- Kejadian mulai 0,05 sampai 0,1 detik sebelum katanya.
- Bangunan terakit bagian demi bagian sambil disebut: tiang tumbuh, lantai jatuh ke tempatnya, pagar menyusul.
- Benda berat jatuh lalu berhenti dengan debu dan `E.guncang`; papan muncul memantul dengan `pop`.
- Pose tokoh berganti tiap klausa dan ekspresinya mengikuti: `sedih`, `pikir`, `cemas`, lalu `girang`, `bangga`. Tokoh harus menghadap benda yang dibahas.

## Kamera dan perpindahan

Kamera selalu bergerak pelan, jangan pernah benar-benar diam. Potongan langsung adalah bawaan; tidak ada wipe, putaran, atau efek blur. Shot rata-rata 2 sampai 3 detik di dunia utuh, 2,5 sampai 4 detik di dunia terbelah, paling lama sekitar 6.

Dunia utuh memakai bidang pandang lebar (`fov` 50; wajah 42; di dalam ruangan 54 sampai 58). Contoh di `examples/utuh/transisi/`:

| Situasi | Cara | Contoh |
|---|---|---|
| Buka video | ancaman atau tindakan gampangnya langsung di detik 0, dari belakang tokoh | 01 |
| Bahaya datang | lewat dekat kamera, atau dari udara lalu ke mata tokoh | 02, 05 |
| "Tapi" | potong ke orang atau bagian yang kena akibatnya | 03, 06 |
| "Jadi" | bendanya terakit, kamera mendekat atau memutar | 04, 11 |
| Mirip dengan sesuatu | bingkai sama persis, benda berganti | 09 |
| Banyak orang | kerumunan, lalu satu wajah | 10 |
| Lari atau berjalan | kamera sejajar, tiang dan pagar lewat di depan | 13 |
| Penutup | rayakan dari dekat, lalu mundur 50 sampai 90 meter | 14 |

Dunia terbelah, contoh di `examples/transisi/` (jarak kamera: lebar 9-11, sedang 6-8, dekat 3,5-5, penutup 20-26):

| Situasi | Cara | Contoh |
|---|---|---|
| Buka video | mulai lebar, turun pelan ke bawah tanah | 01 |
| Menembus lapisan | kamera ikut benda dengan laju tetap (`lurus`=1) | 04, 08 |
| Detail kecil | potong langsung dari lebar ke dekat, objek tetap di tengah | 06 |
| Sebab di atas, akibat di bawah | potong atas, bawah, atas | 07 |
| Cuaca atau waktu berubah | posisi mirip, cahaya dan warna berganti | 03 |
| Pindah tempat | potong langsung ke `W.meja` | 10 |

## Suara

- Setiap benda yang bergerak punya bunyi; tidak perlu semua sama keras. Benturan dan ambrol paling jelas, partikel paling pelan.
- Bunyi panjang (ombak, hujan, mesin, air) berhenti saat shotnya berganti.
- Perintah `video` mencetak selisih narasi dan efek. Targetnya 7 dB ke atas.

## Daftar periksa sebelum render

1. Kepala tokoh tidak terpotong, tidak ada tokoh setengah badan tanpa sengaja, dan tidak ada pohon atau tiang yang menutupi kejadian.
2. Subtitle tidak menutupi benda penting dan papan tidak berada di jalurnya.
3. Kaki tokoh menyentuh tanah (pantai menurun: pakai `P.tanahY(z)`), tangannya kena alat.
4. Kamera tidak masuk ke dalam air, tanah, atau tembok; muka air di shot itu lebih rendah dari kamera.
5. Air berada di tempatnya dan warnanya sesuai cerita.
6. Benda yang belum disebut belum muncul; yang sudah selesai tidak hilang tanpa alasan.
7. Label di papan ejaannya benar dan terbaca di layar ponsel.
8. Angka dan urutan kerja sama dengan sumbernya.
