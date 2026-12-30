# Contoh jalur Blender: bikin kulkas (76 detik, 33 shot)

Contoh utama untuk jalur Blender (`docs/BLENDER.md`). Kotak gabus di atas meja dapur naik kelas sampai jadi kulkas: es batu, pipa air dingin, refrigerant, kompresor, kondensor di belakang, pipa kapiler, pintu berkaret magnet, dan thermostat. Semua waktu diikat ke kata lewat `W('kata')`, dan daftar shot ada di bagian `kamera` pada `build.py`. Suaranya tidak disertakan.

| Berkas | Isi |
|---|---|
| `build.py` | seluruh adegan: bahan, ruangan, benda per kalimat, cahaya, kamera, pengaturan render |
| `naskah.txt`, `kata.json` | naskah dan waktu per kata |
| `proyek.json`, `sfx.json` | pengaturan proyek dan efek suara |
| `frame/` | 8 frame dari video jadinya |

Yang perlu dilihat di `frame/`:

- `01` sampai `03`: cahaya gelap-terang dengan satu cahaya hangat dari jendela dan lampu tepi dingin; bahan kayu, gabus, ubin, dan tembaga.
- `02`: banjir yang masuk akal, yaitu air merembes dari bawah kotak lalu menyebar di meja.
- `04` sampai `06`: jarak kamera sedang; tabung, kompresor, dan kondensor terlihat utuh bersama kotaknya.
- `07`: potongan untuk melihat isi kotak yang membeku.
- `08`: penutup memperlihatkan kulkas buatan sendiri di meja yang sama.

Mencoba ulang (butuh suara sendiri bernama `suara.wav` sepanjang 76 detik, atau cukup sampai `still`):

```bash
B="python3 $SKILL/blender/blender.py"
cp -r "$SKILL/examples/blender-kulkas" contoh
$B build contoh contoh/build.py
$B still contoh 0.9,10.8,26.9,46,75
```
