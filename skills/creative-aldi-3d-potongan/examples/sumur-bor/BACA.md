# Contoh dunia terbelah: sumur bor (83 detik, 28 shot)

`scene.js` dan `sfx.json` = kode videonya, `naskah.txt` = naskahnya, `kata_asli.json` = waktu tiap kata. Suaranya tidak disertakan. Angka detik di `scene.js` khusus untuk contoh ini; di video baru pakai `E.at('kata')` seperti di `../jalan-berlubang/`.

```bash
P="python3 $SKILL/scripts/potong.py"
cp -r "$SKILL/examples/sumur-bor" contoh && mkdir -p contoh/cache
$P jeda contoh "Kalau" 0          # merakit kata.json
$P still contoh 1.6,14.7,25.6,42.8,61.6,79.4
```
