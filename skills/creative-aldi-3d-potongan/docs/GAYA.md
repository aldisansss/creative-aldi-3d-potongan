# Gaya

Lihat `examples/frame/` dan `examples/transisi/` dulu; aturan di bawah menjelaskan kenapa gambarnya begitu.

## Komposisi

- Permukaan tanah kira-kira di 35 sampai 45% dari atas layar. Bagian atas kehidupan sehari-hari, bagian bawah rahasianya.
- Subtitle ada di 65,6% tinggi layar. Jangan taruh papan, benda penting, atau kejadian di antara 62% dan 70%.
- Sisakan 15% terbawah dan sisi kanan bawah dari hal penting, karena tertutup tombol aplikasi.
- Satu pusat perhatian per shot. Yang tidak dipakai disembunyikan.

## Dunia terbelah

- Bidang potong ada di `z=0`. Benda bawah tanah duduk di `z` negatif sedikit dan dipotong setengah (`W.setengah`, `B.pipa`), sehingga isinya terlihat.
- Lapisan tanah harus berbeda warna **dan** tekstur. Bahan rapat halus, bahan berpori kasar.
- Lubang berubah kedalaman bersamaan dengan gerakan tokoh atau alat, jangan muncul begitu saja.

## Warna sebagai arti

| Warna | Arti |
|---|---|
| biru | air bersih |
| cokelat | kotor, tanah, lumpur |
| hijau | aman, berhasil |
| merah | bahaya, berat, gagal |
| kuning | tokoh, penunjuk, ukuran |

Pakai artinya konsisten. Air yang berubah dari cokelat ke biru sudah bercerita tanpa kata.

## Gerak

- Tiap 2 sampai 4 detik ada perubahan yang terlihat. Tidak ada layar diam lebih dari 2 detik.
- Kejadian mulai 0,05 sampai 0,1 detik sebelum katanya.
- Benda muncul dengan `pop` (memantul), benda berat jatuh lalu berhenti, mesin bergetar.
- Pose tokoh berganti tiap klausa dan ekspresinya mengikuti: `sedih`, `pikir`, `cemas`, lalu `girang`, `bangga`. Tokoh harus menghadap benda yang dibahas.

## Kamera dan perpindahan

| Situasi | Cara | Contoh |
|---|---|---|
| Buka video | mulai lebar, turun pelan ke bawah tanah | transisi 01 |
| Menembus lapisan | kamera ikut benda dengan laju tetap (`lurus`=1) | transisi 04, 08 |
| Detail kecil | potong langsung dari lebar ke dekat, objek tetap di tengah | transisi 06 |
| Sebab di atas, akibat di bawah | potong atas, bawah, atas | transisi 07 |
| Cuaca atau waktu berubah | posisi mirip, cahaya dan warna berganti | transisi 03 |
| Pindah tempat | potong langsung ke `W.meja` | transisi 10 |
| Penutup | mundur sampai semua yang dibangun kelihatan | transisi 11 |

Potongan langsung adalah bawaan. Tidak ada wipe, putaran, atau efek blur. Jarak kamera: lebar 9-11, sedang 6-8, dekat 3,5-5, penutup 20-26. Shot rata-rata 2,5 sampai 4 detik, paling lama sekitar 6.

## Suara

- Setiap benda yang bergerak punya bunyi; tidak perlu semua sama keras. Benturan dan ambrol paling jelas, partikel paling pelan.
- Bunyi panjang (hujan, mesin, air) berhenti saat shotnya berganti.
- Perintah `video` mencetak selisih narasi dan efek. Targetnya 7 dB ke atas.

## Daftar periksa sebelum render

1. Kepala tokoh tidak terpotong, dan tidak ada tokoh yang tampil setengah badan tanpa sengaja.
2. Subtitle tidak menutupi benda penting dan papan tidak berada di jalurnya.
3. Tokoh tidak melayang, tidak berdiri di dalam lubang, tangannya kena alat.
4. Air berada di dalam wadahnya dan warnanya sesuai cerita.
5. Benda yang belum disebut belum muncul; yang sudah selesai tidak hilang tanpa alasan.
6. Label di papan ejaannya benar dan terbaca di layar ponsel.
7. Angka dan urutan kerja sama dengan sumbernya.
