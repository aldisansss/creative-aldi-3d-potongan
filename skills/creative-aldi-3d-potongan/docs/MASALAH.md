# Kalau ada yang gagal

## Software kurang

Three.js dan font sudah ada di dalam skill. Yang mungkin perlu dipasang:

| Kurang | Claude di web (chat) | Komputer sendiri (Claude Code) |
|---|---|---|
| numpy, scipy, opencv, playwright, espeakng-loader | `pip install --break-system-packages <nama>` | jelaskan dulu dan minta izin, lalu `python install.py` dari repo, atau `python -m venv "$SKILL/.venv"` dan `pip install -r "$SKILL/requirements.txt"` di venv itu |
| Chromium | biasanya sudah ada dan ditemukan sendiri; kalau tidak, set `POTONG_CHROMIUM` ke lokasi browsernya | `python -m playwright install chromium` (Linux tambah `--with-deps`). Kalau gagal, Chrome atau Edge yang sudah terpasang dipakai otomatis |
| ffmpeg | biasanya sudah ada | Windows `winget install --id Gyan.FFmpeg -e`, Mac `brew install ffmpeg`, Linux `sudo apt install ffmpeg` |

Pasang hanya dari sumber resmi: PyPI, Playwright, dan pengelola paket sistem. `potong.py` otomatis memakai `.venv` di folder skill bila ada. `espeakng-loader` hanya perlu bila user tidak punya transkrip JSON.

## Gambar

- **Kejadian muncul di kalimat yang salah**: kata itu diucapkan lebih dari sekali. `E.at('air')` mengambil yang pertama; yang kedua `E.at('air',1)`.
- **`"..." tidak ada di suara`**: ejaan di naskah berbeda, atau katanya memang tidak diucapkan. Lihat `kata.json`.
- **Benda tidak kelihatan**: mungkin tertanam di tanah. Benda bawah tanah butuh `lubang`, atau taruh di `z` sedikit positif (.03 sampai .1).
- **Permukaan berkedip**: dua bidang menempel di posisi yang sama. Geser salah satunya .003.
- **Gambar melompat antar frame**: ada `Math.random()` atau keadaan yang disimpan. Pakai `B.acak` atau `E.rng(angka)`.
- **Air keruh jadi ungu**: pakai `.keruh(u)`, jangan mengubah `color` saja.
- **`shader/console` muncul**: GLSL di `W.prosedural` salah. Angka harus pakai titik (`2.`, bukan `2`).

- **Dunia utuh: tokoh melayang atau tenggelam di pantai**: tanahnya menurun mulai `z=9`. Pakai `P.tanahY(z)` untuk tinggi kakinya.
- **Dunia utuh: layar tertutup air**: kamera lebih rendah dari ombak. Naikkan `y` kamera di atas `banjir + puncak`, atau majukan waktu `depan`.
- **Dunia utuh: daun atau tiang menutupi kejadian**: geser kamera, atau sembunyikan benda itu di shot tersebut.
- **Dunia utuh: gelap di bawah atap**: naikkan `W.scene.environmentIntensity` di shot itu.

## Suara

- **Efek menutupi narator**: turunkan `volume_sfx` di `proyek.json`.
- **`berkas` tidak ketemu**: taruh berkasnya di folder proyek, bukan di `cache`.

## Render lama

- `still` dan `strip` dulu, lalu `video --draf`, ukuran penuh paling akhir. `video` melanjutkan dari frame terakhir kalau terputus.
- Di Windows dan Mac, kartu grafis dicoba otomatis; kalau gagal, kembali ke prosesor. `cek` menampilkan yang terpakai. Paksa mati dengan `POTONG_GPU=0`, paksa nyala di Linux dengan `POTONG_GPU=1`.
- Memori penuh: `video --proses 1`.
- Dunia utuh berat di bukit dan rumput. Untuk shot dalam ruangan, sembunyikan pemandangan lewat `induk`-nya.
