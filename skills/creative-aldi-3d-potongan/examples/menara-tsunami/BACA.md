# Contoh: menara tsunami (dunia 3D utuh, 11 shot)

Contoh utama untuk video 3D utuh, dan untuk pola naskah "Kalau kamu …, kamu udah … . Tapi …, jadi … . Selamat! Kamu udah …". Semua waktu diikat ke kata, jadi `scene.js`-nya bisa langsung dijadikan kerangka. Suaranya tidak disertakan dan waktunya perkiraan.

```bash
P="python3 $SKILL/scripts/potong.py"
cp -r "$SKILL/examples/menara-tsunami" contoh && mkdir -p contoh/cache
$P jeda contoh "Kalau" 0          # merakit kata.json
$P still contoh 1.5,8.2,15.5,19,29
```
