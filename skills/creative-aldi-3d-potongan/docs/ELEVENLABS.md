# ElevenLabs untuk efek suara (opsional)

Hanya untuk efek suara: air, mesin, tanah runtuh, hujan. Narasi tidak pernah dibuat lewat sini; narasi memakai naskah dan suara yang diunggah user, karena lebih hemat dan stabil. Kalau user tidak mau, lewati, semua fungsi tetap jalan.

## Cara 1: konektor MCP (paling mudah, web dan desktop)

1. Buka **claude.ai/customize/connectors**.
2. Cari **ElevenLabs**, klik **Connect**, lalu masuk ke akun ElevenLabs.
3. Di chat baru, minta efek suara yang diinginkan. Pembuatannya memakai kredit ElevenLabs user, jadi tanyakan dulu sebelum membuat.
4. Kalau berkas hasilnya tidak bisa diunduh dari tempat skill berjalan, minta user mengunduhnya dari kartu hasil lalu mengunggahnya ke chat. Taruh di folder proyek dan panggil lewat `"berkas"` di `sfx.json`.

## Cara 2: API key (Claude Code di komputer sendiri)

1. User membuat API key di pengaturan akun ElevenLabs, dengan izin **Sound Effects** saja bila bisa dibatasi.
2. User sendiri yang memasangnya sebagai environment variable, lalu membuka ulang terminal. **Jangan minta key ditempel di chat** dan jangan menuliskannya ke berkas proyek.
   - Windows: `setx ELEVENLABS_API_KEY "key-kamu"`
   - Mac/Linux: tambahkan `export ELEVENLABS_API_KEY="key-kamu"` di `~/.zshrc` atau `~/.bashrc`
3. Buat bunyinya, deskripsi sebaiknya bahasa Inggris:

```bash
$P sfx proyek/judul "wet soil collapsing into a deep hole, heavy, close" tanah-runtuh --d 2
```

Hasilnya `tanah-runtuh.mp3` di folder proyek, siap dipakai di `sfx.json`. Durasi 0,5 sampai 30 detik. Chat Claude di web biasanya tidak boleh menghubungi API ini langsung; di sana pakai cara 1.
