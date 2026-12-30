# Contoh pendek dunia terbelah: jalan berlubang (15 detik)

Topik lain dengan mesin yang sama: lapisan aspal, kerikil, dan tanah, tanpa sumur. Semua waktu diikat ke kata, jadi ini kerangka kode yang paling mudah ditiru (pola ceritanya jangan; ikuti `docs/IDE-NASKAH.md`). Suaranya tidak disertakan dan waktunya perkiraan.

```bash
P="python3 $SKILL/scripts/potong.py"
cp -r "$SKILL/examples/jalan-berlubang" contoh && mkdir -p contoh/cache
$P jeda contoh "Kalau" 0          # merakit kata.json
$P still contoh 2,6.5,10.6,13.4
```
