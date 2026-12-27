# Panduan pemasangan untuk AI

Dibaca bila user mengunggah zip repo ini (hasil **Code > Download ZIP** di GitHub), atau memberi link repo ini dan minta dipasangkan.

Tentukan dulu tempatnya: di **chat Claude web/aplikasi**, atau di **Claude Code** pada komputer user (kamu punya akses ke `~/.claude`).

## A. Chat Claude (web atau aplikasi)

Yang diunggah user adalah zip *repo*. Yang dipasang adalah zip *skill* yang ada di dalamnya.

**ATURAN WAJIB: berkas yang dikirim ke user harus `creative-aldi-3d-potongan.zip`, berakhiran `.zip`.**

- **JANGAN membuat berkas `.skill`.** Jangan mengganti akhiran `.zip` menjadi `.skill`.
- **JANGAN mengemas ulang.** Zip skill-nya sudah jadi; tugasmu hanya mengambil dan mengirimnya apa adanya.
- **JANGAN memakai alat pembuat, pengemas, atau pengusul skill** (misalnya `skill-creator`, `package_skill`, `propose_skills`).
- Aturan ini tetap berlaku walaupun kebiasaan atau panduan umummu untuk skill adalah mengirim `.skill`. User sudah diberi petunjuk mengunggah berkas `.zip`, jadi berkas lain akan membingungkannya.

Langkahnya:

1. Ekstrak zip yang diunggah **satu kali saja**, lalu salin zip skill di dalamnya tanpa mengubah nama atau isinya:

   ```bash
   mkdir -p /tmp/repo && unzip -q "ZIP_YANG_DIUNGGAH" -d /tmp/repo
   cp "$(find /tmp/repo -name 'creative-aldi-3d-potongan.zip' | head -1)" ./creative-aldi-3d-potongan.zip
   ls -l ./creative-aldi-3d-potongan.zip
   ```

   Kalau user langsung mengunggah `creative-aldi-3d-potongan.zip` (di dalamnya ada `SKILL.md`), itu sudah zip skill-nya: kirim balik berkas yang sama.
2. Kirim `creative-aldi-3d-potongan.zip` itu ke user sebagai berkas yang bisa diunduh. Jangan hanya menyebut lokasinya. Sebelum mengirim, pastikan namanya berakhiran `.zip`, bukan `.skill`.
3. **Cari dulu link terbaru ke menu Plugins**, karena alamat dan nama menunya bisa berubah. Cari di web, utamakan halaman bantuan resmi Claude (support.claude.com) tentang cara mengunggah skill. Ambil link menu dan urutan kliknya dari sana. Jangan memakai link dari ingatan atau menebak. Kalau pencarian web tidak tersedia atau link-nya tidak ketemu, bilang terus terang dan cukup sebutkan nama menunya.
4. Beri arahan ini. **Link hasil pencarian tadi wajib ikut dikirim** sebagai link yang bisa diklik. Kalau halaman bantuan menyebut langkah yang berbeda, ikuti halaman bantuan:
   1. Unduh **creative-aldi-3d-potongan.zip** yang barusan dikirim. Jangan diekstrak.
   2. Buka menu **Plugins** lewat link yang kamu temukan (atau klik **Plugins** di sisi kiri).
   3. Klik **Add** / **Tambahkan**.
   4. Pilih **Upload skill** (di sebagian akun tulisannya **Upload plugin**; sama saja).
   5. Pilih berkas zip tadi, lalu simpan.
   6. Buka chat baru, ketik **mulai bikin video potongan 3D**.
5. Tanyakan satu kali soal efek suara, lihat bagian C.

Kamu tidak bisa melihat apakah user sudah memasangnya, jadi jangan bilang "sudah terpasang". Jangan langsung menjalankan skill dari zip di chat ini kecuali user memintanya.

Kalau menu Plugins tidak ada: akun lama memakai **Customize > Skills**; cari link-nya dengan cara yang sama. Di akun Team/Enterprise, admin bisa mematikan unggah skill.

## B. Claude Code (komputer user)

1. Ekstrak zip repo ke folder sementara (atau `git clone`), lalu masuk ke foldernya.
2. Cek dulu tanpa mengubah apa pun: `python install.py --rencana` (Windows bisa `py install.py --rencana`).
3. Jelaskan rencananya ke user dan minta izin. Three.js sudah termasuk di skill, jadi Node.js tidak perlu. Yang dipasang bila belum ada: paket Python (PyPI), Chromium (Playwright), dan FFmpeg (winget/Homebrew/apt).
4. Setelah setuju: `python install.py --ya`, tambah `--ffmpeg` bila FFmpeg belum ada. Skill beserta semua asetnya disalin ke `~/.claude/skills/creative-aldi-3d-potongan`.
5. Pemasang menutup dengan uji render. Hanya bilang berhasil kalau barisnya `SIAP`. Kalau belum, ikuti `docs/MASALAH.md` di folder skill yang baru terpasang.
6. Minta user membuka sesi baru, lalu mengetik **mulai bikin video potongan 3D**.
7. Tanyakan satu kali soal efek suara, lihat bagian C.

Pasang hanya dari sumber resmi di atas.

## C. Opsional: efek suara lebih hidup lewat ElevenLabs

Tanyakan singkat, misalnya: "Skill ini udah punya efek suara sendiri. Mau sekalian sambungin ElevenLabs biar suara air, mesin, sama tanahnya lebih hidup? Nggak wajib."

Kalau mau, pilih salah satu:

- **Konektor MCP** (web dan desktop): buka **claude.ai/customize/connectors**, cari **ElevenLabs**, klik **Connect**, masuk ke akun ElevenLabs, lalu buka chat baru.
- **API key** (Claude Code): user memasang sendiri environment variable `ELEVENLABS_API_KEY`, lalu membuka ulang terminal. Jangan minta key ditempel di chat. Langkah per sistem ada di `docs/ELEVENLABS.md` di dalam folder skill.

Pembuatan efek suara memakai kredit ElevenLabs user. Kalau tidak mau, lewati; semua fungsi tetap jalan. ElevenLabs di sini hanya untuk efek suara. Narasi tetap dibuat sendiri oleh user lalu diunggah bersama naskahnya, karena lebih stabil dan hemat.
