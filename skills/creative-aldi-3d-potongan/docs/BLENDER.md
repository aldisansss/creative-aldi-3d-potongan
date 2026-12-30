# Jalur Blender (opsional)

Bawaan skill ini tetap **Three.js**. Blender hanya jalur tambahan untuk tampilan sinematik yang realistis: cahaya gelap-terang, bahan nyata (kayu, gabus, logam, kaca), dan benda sehari-hari di dalam ruangan. Aturan di file ini hanya berlaku untuk jalur Blender; video Three.js tetap mengikuti `GAYA.md`.

## Kapan boleh dipakai

Semua syarat ini harus terpenuhi:

1. Skill berjalan di **Claude Code** pada komputer user, bukan di chat web atau aplikasi. Di chat web tidak ada Blender, jadi jangan menawarkannya di sana.
2. `python "$SKILL/blender/blender.py" cek` menemukan Blender (versi 4.2 ke atas; contoh dibuat dengan 5.3).
3. User memintanya, **atau** kamu sudah bertanya dan user setuju.

Kalau user tidak menyebut Blender tetapi syarat 1 dan 2 terpenuhi, tanyakan satu kali di langkah rancang adegan (pakai kartu pilihan bila ada), lalu ikuti jawabannya:

> Komputermu punya Blender. Mau pakai yang mana?
> 1. **Three.js (bawaan)**: lebih cepat, cocok untuk dunia luas, banyak orang, tsunami, kota.
> 2. **Blender**: lebih sinematik dan realistis, cocok untuk benda dan ruangan, tapi rendernya jauh lebih lama (video 76 detik sekitar 2,5 jam dengan RTX 3060).

Kalau user tidak menjawab atau ragu, pakai Three.js.

## Alur

Langkah 1 dan 2 di `SKILL.md` sama persis: `new`, lalu `suara`, sehingga folder proyek berisi `proyek.json`, `kata.json`, dan `sfx.json`. Bedanya hanya di gambar: adegan ditulis sebagai `build.py` (Python untuk Blender), bukan `scene.js`.

```bash
B="python3 $SKILL/blender/blender.py"
$B cek                                               # lokasi Blender, versi, GPU, ruang disk
cp "$SKILL/examples/blender-kulkas/build.py" proyek/judul/build.py   # kerangka awal, lalu tulis ulang isinya
$B build proyek/judul proyek/judul/build.py          # -> proyek/judul/blender/adegan.blend
$B still proyek/judul 0.9,2.5,3.8,5.4                 # -> proyek/judul/cek/blender.jpg (25%, 8 sampel)
$B video proyek/judul --nama Judul --lepas           # render penuh di proses terpisah
```

- `build.py` memakai `blender/lib.py`: `W('kata')` untuk waktu kata, `kotak`, `tabung`, `bola`, `pipa`, `teks`, `kf` (keyframe), `tampil` (muncul/hilang), dan bahan prosedural (`kayu`, `gabus`, `logam_beku`, `bening`, `kabut`, `aliran`, `ubin`, `plester`, `baja`, `emisi`).
- Lihat gambar diam **minimal satu per shot**, ditambah urutan gerakan penting, sebelum render penuh. Satu gambar diam butuh beberapa detik; render ulang penuh butuh berjam-jam.
- `video` menyimpan frame di `cache/frame-blender` (atau `--frame` ke drive lain), mencampur audio dengan bank bunyi yang sama, membuat subtitle Poppins, dan menulis MP4 ke `hasil/`.
- `--lepas` menjalankan render sebagai proses terpisah supaya tidak ikut mati kalau sesi chat terputus. Pantau `blender/jaga.log` dan jumlah berkas frame; jangan menjalankan `video` kedua selama yang pertama masih jalan.
- Beri tahu user perkiraan waktunya dari kecepatan 20 sampai 30 frame pertama. Contoh: EEVEE 64 sampel, 1080x1920, RTX 3060, sekitar 3,6 sampai 4,5 detik per frame.

## Gaya sinematik

**Gelap-terang, jangan terlalu terang.**
- Ruangan redup dengan satu cahaya kunci yang hangat (matahari sore lewat jendela atau lampu area kecil), lampu tepi dingin dari belakang untuk memisahkan objek dari latar, dan cahaya isi yang sangat lemah.
- Latar dunia hampir hitam. Pakai AgX dengan look Punchy, exposure sekitar -0,45, kabut ruangan tipis (volume scatter, kepadatan sekitar 0,014) supaya berkas cahaya jendela terlihat, dan bloom kecil.
- Benda putih atau mengilap cepat silau. Kalau kamera berada di belakang objek dan menghadap lampu tepi, redupkan lampu itu khusus di shot tersebut (keyframe `energy` dengan interpolasi CONSTANT).

**Bahan nyata.** Kayu bertekstur, gabus berpori, tembaga dengan embun atau warna panas, kaca dengan pantulan, ubin dan plester di dinding. Hindari warna polos rata.

**Proses yang tidak terlihat ditunjukkan dari luar.** Gas, dingin, panas, dan tekanan diperlihatkan lewat embun dan bunga es di pipa, kabut dingin, uap panas kemerahan, garis aliran tipis berwarna (biru dingin, merah panas, jingga cair), dan jarum meteran yang bergerak. Arti warnanya tetap sama sepanjang video.

## Kamera

- **Objek yang dibahas kelihatan utuh dan jelas fungsinya.** Tampilkan bersama konteksnya: alat di atas meja, pipa di dalam kotak, meteran di tabungnya. Penonton harus tahu benda apa itu dalam satu detik.
- **Jangan terlalu dekat.** Jarak kerja: lebar 1,2 sampai 1,8 m, sedang 0,5 sampai 0,9 m. Jangan lebih dekat dari sekitar 0,4 m, meskipun bendanya kecil. Hitung lebar yang terlihat di layar 9:16 dengan `lebar = 2 x jarak x tan(fov_horizontal / 2)`; benda utama sebaiknya mengisi 40 sampai 70% lebarnya.
- **Tidak ada shot makro atau abstrak**, misalnya kamera di dalam pipa, permukaan logam memenuhi layar, atau semprotan tanpa konteks. Ganti dengan tampilan dari luar yang memperlihatkan akibatnya.
- **Ruang tajam cukup.** Pakai f/8 atau lebih untuk shot dekat dan sedang. f/2 sampai f/4 pada jarak dekat membuat benda yang dibahas ikut blur.
- Kamera bergerak pelan (dolly kecil ditambah goyang tangan halus), antar shot dipotong langsung, dan ada guncangan kecil saat benda berat jatuh.
- **Satu tempat untuk seluruh video.** Versi berikutnya dirakit di benda yang sama. Penutup memperlihatkan benda buatan sendiri yang sudah jadi; jangan tiba-tiba menampilkan benda pabrikan yang tidak pernah dibuat di cerita.

## Logika kejadian

Tiap kejadian harus masuk akal secara fisik, karena tampilan realistis membuat kesalahan cepat terlihat.

- Es batu yang mencair hanya menjadi genangan dangkal, bukan air yang naik sampai luber. "Banjir" diperlihatkan sebagai air yang merembes dari bawah kotak, menyebar di meja, lalu menetes dari tepi meja.
- Ukuran, jumlah, dan urutan kerja mengikuti sumbernya; benda tidak muncul sebelum disebut dan tidak hilang tanpa alasan.

## Daftar periksa gambar diam

1. Objek utama tiap shot terbaca dalam satu detik dan terlihat utuh beserta konteksnya.
2. Tidak ada bagian yang silau putih atau terlalu gelap sampai bentuknya hilang.
3. Benda yang dibahas tajam.
4. Tidak ada shot yang objeknya tidak jelas benda apa.
5. Kejadiannya masuk akal secara fisik.
6. Tidak ada benda penting di area subtitle (62 sampai 70% tinggi layar) atau di 15% terbawah.
7. Penutup memperlihatkan benda buatan sendiri yang sudah jadi.

## Masalah yang sudah ditemui

| Gejala | Penyebab dan cara |
|---|---|
| Crash `vk_texture_pool` / `EXCEPTION_ACCESS_VIOLATION`, kode keluar 139 | Bug backend Vulkan, paling sering saat drive sistem atau temp hampir penuh. `video` otomatis melanjutkan dari frame yang belum ada (sampai 20 kali). Jaga ruang kosong drive sistem minimal 2 sampai 3 GB. |
| Tergoda memakai `--gpu-backend opengl` | Jangan. Di Blender 5.3 tekstur prosedural (kayu) jadi hampir hitam, sehingga frame tidak cocok dengan yang sebelumnya. |
| Frame 0 byte | Crash saat menulis. Dihapus dan dirender ulang otomatis. |
| Disk penuh | Frame JPEG 1080x1920 sekitar 350 KB, jadi video 76 detik sekitar 800 MB. Pakai `--frame` ke drive yang lebih lega. |
| Render berhenti saat sesi chat putus | Pakai `--lepas`. Kalau terlanjur berhenti, jalankan `video` lagi; frame yang sudah ada tidak diulang. |
| API Blender 5.x | Kompositor lewat `scene.compositing_node_group`; kurva animasi lewat channelbag action (lihat `tulis_kurva` di contoh). |
