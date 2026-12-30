#!/usr/bin/env python3
"""Pintu utama skill Creative Aldi 3D Potongan.

  sfx FOLDER "deskripsi" nama [--d 3]   opsional: buat efek suara lewat API ElevenLabs (ELEVENLABS_API_KEY)
  cek [--uji]                      periksa software; --uji = render percobaan
  new FOLDER [--potongan]          buat proyek baru (dunia 3D utuh; --potongan = dunia terbelah)
  suara FOLDER AUDIO [--naskah f.txt] [--transkrip f.json] [--bahasa id]
  jeda FOLDER "kata" 0.7 [--ke 0]  tambah hening setelah kata itu (0 = hapus)
  galeri [FOLDER]                  lembar contoh pemandangan, tokoh, tanah, dan benda
  still FOLDER 0.5,3,7.2           gambar diam di detik itu -> cek/lembar.jpg
  strip FOLDER 15.8 17.6 [--n 8]   potongan gerak antara dua detik -> cek/strip.jpg
  video FOLDER [--nama judul] [--draf]   render semua, campur suara, cek, jadi MP4 (-v1, -v2, ...); --draf = 540x960 12 fps untuk cek gerak
"""
import argparse, os, shutil, subprocess, sys, time
from pathlib import Path as _P
_v = _P(__file__).resolve().parent.parent / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
if _v.exists() and _P(sys.prefix).resolve() != _v.parent.parent.resolve():      # pakai venv milik skill bila ada
    sys.exit(subprocess.run([str(_v), *sys.argv]).returncode)
from common import *


def c_new(a):
    p = Path(a.folder).resolve()
    if (p / "proyek.json").exists(): die("folder ini sudah berisi proyek")
    (p / "cache").mkdir(parents=True, exist_ok=True)
    wjson(p / "proyek.json", dict(judul=p.name, fps=30, lebar=1080, tinggi=1920, durasi=6, audio=None, jeda=[], ekor=1.2, volume_sfx=1, subtitle=dict(posisi=.656, ukuran=82, kata=3, huruf=19)), 1)
    shutil.copyfile(SKILL / "templates" / ("scene-potongan.js" if getattr(a, "potongan", False) else "scene.js"), p / "scene.js"); wjson(p / "sfx.json", [], 1); print("proyek siap:", p)


def c_suara(a):
    import voice; voice.proses(project(a.folder), a.audio, a.naskah, a.transkrip, a.bahasa)


def c_jeda(a):
    import voice; p = project(a.folder); P = rjson(p / "proyek.json"); voice.cari_kata(rjson(p / "kata_asli.json")["kata"], a.kata, a.ke)
    P["jeda"] = [j for j in P.get("jeda", []) if (j["setelah"], j.get("ke", 0)) != (a.kata, a.ke)] + ([dict(setelah=a.kata, ke=a.ke, d=a.detik)] if a.detik > 0 else []); wjson(p / "proyek.json", P, 1); print(f"  video {voice.rakit(p):.2f} dtk"); voice.tampil(p)


def _idx(p, ts): f = rjson(p / "proyek.json").get("fps", 30); return [round(float(t) * f) for t in ts]


def c_still(a):
    import render as r; p = project(a.folder); F = _idx(p, a.detik.split(",")); o = p / "cek"; shutil.rmtree(o, ignore_errors=True); t = time.time(); r.frames(p, F, o); r.lembar(p, F, o, o / "lembar.jpg", min(5, len(F)))
    print(f"{len(F)} gambar ({time.time() - t:.0f} dtk) -> {o / 'lembar.jpg'} (gambar penuh: cek/<nomor frame>.jpg)")


def c_strip(a):
    import render as r; p = project(a.folder); F = _idx(p, [a.dari + (a.sampai - a.dari) * i / (a.n - 1) for i in range(a.n)]); o = p / "cek"; [(o / f"{f:05d}.jpg").unlink(missing_ok=True) for f in F]; r.frames(p, F, o); r.lembar(p, F, o, o / "strip.jpg", a.n, 270); print("->", o / "strip.jpg")


def c_galeri(a):
    """galeri.jpg = dunia terbelah, galeri-alam.jpg = dunia 3D utuh (pantai lalu darat)."""
    import tempfile, cv2, numpy as np, render as r
    o = Path(a.folder or ".").resolve(); o.mkdir(parents=True, exist_ok=True); t = Path(tempfile.mkdtemp())
    for keluar, L in (("galeri.jpg", ["galeri"]), ("galeri-alam.jpg", ["galeri-pantai", "galeri-darat"])):
        G = []
        for nm in L:
            q = t / nm; c_new(argparse.Namespace(folder=q)); shutil.copyfile(SKILL / "templates" / f"{nm}.js", q / "scene.js"); P = rjson(q / "proyek.json"); n = r.info(q)["adegan"]; P["durasi"] = len(n); wjson(q / "proyek.json", P); F = [i * 30 + 15 for i in range(len(n))]
            r.frames(q, F, q / "cek"); r.lembar(q, F, q / "cek", q / "l.jpg", 6, 330, False); G.append(cv2.imdecode(np.fromfile(q / "l.jpg", np.uint8), 1))
        cv2.imencode(".jpg", np.vstack(G), [1, 88])[1].tofile(o / keluar); print("->", o / keluar)
    shutil.rmtree(t, ignore_errors=True)


def c_sfx(a):
    """Hanya efek suara. Narasi selalu dari unggahan user."""
    import re, urllib.error, urllib.request
    k = os.environ.get("ELEVENLABS_API_KEY"); p = project(a.folder)
    if not k: die("ELEVENLABS_API_KEY belum diatur. Langkah ini opsional; bunyi bawaan tetap bisa dipakai (lihat docs/ELEVENLABS.md)")
    if a.d is not None and not .5 <= a.d <= 30: die("durasi harus 0.5 sampai 30 detik")
    f = p / (re.sub(r"[^\w-]+", "-", a.nama.removesuffix(".mp3")).strip("-") + ".mp3"); d = dict(text=a.deskripsi, prompt_influence=.4, **({"duration_seconds": a.d} if a.d else {}))
    q = urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation", json.dumps(d).encode(), {"xi-api-key": k, "Content-Type": "application/json"})
    try: f.write_bytes(urllib.request.urlopen(q, timeout=120).read())
    except urllib.error.HTTPError as e: die(f"ElevenLabs menolak ({e.code}): {e.read()[:300].decode(errors='replace')}")
    except OSError as e: die(f"tidak bisa menghubungi ElevenLabs: {e}. Pakai bunyi bawaan atau unggah berkas sendiri.")
    print(f'{f}\nPakai di sfx.json: {{"berkas":"{f.name}","t":"kata","keras":0.3}}')


def sidik(p):
    import hashlib
    h = hashlib.sha1()
    for f in [p / "scene.js", p / "kata.json", *sorted((SKILL / "engine").glob("*.js")), *sorted(p.glob("*.png")), *sorted(p.glob("*.jpg"))]:
        if f.exists(): h.update(f.read_bytes())
    P = rjson(p / "proyek.json"); h.update(json.dumps([P.get(k) for k in ("fps", "lebar", "tinggi", "durasi", "subtitle")]).encode()); return h.hexdigest()[:12]


def c_video(a):
    import render as r, audio
    p = project(a.folder)
    if a.draf: return draf(p, a)
    P = rjson(p / "proyek.json"); fps = P.get("fps", 30); n = round(P["durasi"] * fps); s = sidik(p); o = p / "cache" / f"frame-{s}"
    for d in (p / "cache").glob("frame-*"):
        if d != o: shutil.rmtree(d, ignore_errors=True)
    sisa = [f for f in range(n) if not (o / f"{f:05d}.jpg").exists()]; t = time.time(); print(f"render {len(sisa)} dari {n} frame ...", flush=True)
    if sisa: r.frames(p, sisa, o, a.proses)
    print(f"  selesai {time.time() - t:.0f} dtk"); audio.campur(p, p / "cache" / "mix.wav"); (p / "hasil").mkdir(exist_ok=True); nm = (a.nama or P["judul"]).replace(" ", "-"); v = 1
    while (p / "hasil" / f"{nm}-v{v}.mp4").exists(): v += 1
    out = p / "hasil" / f"{nm}-v{v}.mp4"
    run([ff(), "-y", "-v", "error", "-framerate", fps, "-i", o / "%05d.jpg", "-i", p / "cache" / "mix.wav", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", "16M", "-bufsize", "24M", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-shortest", "-map_metadata", "-1", "-movflags", "+faststart", out])
    d = float(run([ff("ffprobe"), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], capture_output=True, text=True).stdout); F = [round(i * (n - 1) / 34) for i in range(35)]; r.lembar(p, F, o, p / "hasil" / f"{nm}-v{v}_cek.jpg", 7, 260)
    print(f"{out}  {d:.2f} dtk, {out.stat().st_size / 1e6:.0f} MB" + ("  ! durasi meleset" if abs(d - P["durasi"]) > .15 else "")); print("lembar cek:", out.with_name(out.stem + "_cek.jpg"))


def draf(p, a):
    """Salinan kecil di cache/draf, supaya frame ukuran penuh tidak ikut terhapus."""
    q = p / "cache" / "draf"; q.mkdir(parents=True, exist_ok=True); (q / "cache").mkdir(exist_ok=True)
    for f in p.iterdir():
        if f.is_file(): shutil.copyfile(f, q / f.name)
    P = rjson(q / "proyek.json"); P.update(lebar=540, tinggi=960, fps=12); wjson(q / "proyek.json", P, 1); (q / "hasil").exists() and shutil.rmtree(q / "hasil")
    c_video(argparse.Namespace(folder=q, nama="draf", proses=a.proses, draf=False)); (p / "hasil").mkdir(exist_ok=True); shutil.copyfile(q / "hasil" / "draf-v1.mp4", p / "hasil" / "draf.mp4"); print("draf ->", p / "hasil" / "draf.mp4")


def c_cek(a):
    import importlib, platform
    print(f"{platform.system()} · Python {sys.version.split()[0]}"); kurang = []
    for m, pk in (("numpy", "numpy"), ("scipy", "scipy"), ("cv2", "opencv-python-headless"), ("playwright", "playwright"), ("espeakng_loader", "espeakng-loader")):
        try: importlib.import_module(m); print(f"  ada     {pk}")
        except Exception: print(f"  KURANG  {pk}" + (" (hanya perlu bila tanpa transkrip JSON)" if m == "espeakng_loader" else "")); kurang.append(pk)
    for t in ("ffmpeg", "ffprobe"): print(f"  {'ada    ' if shutil.which(t) else 'KURANG '} {t}"); kurang += [] if shutil.which(t) else [t]
    ok = (SKILL / "engine/vendor/three.module.js").exists(); print("  ada     three.js (bawaan skill)" if ok else "  KURANG  three.js: berkas skill tidak lengkap, pasang ulang"); kurang += [] if ok else ["three.js"]
    if "playwright" not in kurang:
        try:
            from playwright.sync_api import sync_playwright
            import render as r
            with sync_playwright() as p:
                b = r.luncur(p); ok = b.new_page().evaluate(r.UJI); b.close(); print("  ada     Chromium" + (f" + WebGL2 [{ok[:70]}]" if ok else " tapi WebGL2 MATI")); kurang += [] if ok else ["webgl2"]
        except Exception as e: print("  KURANG  Chromium:", str(e).strip().splitlines()[0][:140]); kurang.append("chromium")
    if a.uji and not [k for k in kurang if k != "espeakng-loader"]:
        import tempfile, render as r
        q = Path(tempfile.mkdtemp()) / "uji"; c_new(argparse.Namespace(folder=q)); r.frames(q, [60], q / "cek"); ok = (q / "cek" / "00060.jpg").stat().st_size > 60000; print("  uji render:", "LULUS" if ok else "GAGAL"); shutil.rmtree(q.parent, ignore_errors=True); kurang += [] if ok else ["uji render"]
    wajib = [k for k in kurang if k != "espeakng-loader"]; print("SIAP" if not wajib else "BELUM SIAP: " + ", ".join(wajib)); sys.exit(1 if wajib else 0)


def main():
    q = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = q.add_subparsers(dest="p", required=True)
    x = s.add_parser("cek"); x.add_argument("--uji", action="store_true"); x.set_defaults(f=c_cek)
    x = s.add_parser("new"); x.add_argument("folder"); x.add_argument("--potongan", action="store_true"); x.set_defaults(f=c_new)
    x = s.add_parser("suara"); x.add_argument("folder"); x.add_argument("audio"); x.add_argument("--naskah"); x.add_argument("--transkrip"); x.add_argument("--bahasa", default="id"); x.set_defaults(f=c_suara)
    x = s.add_parser("jeda"); x.add_argument("folder"); x.add_argument("kata"); x.add_argument("detik", type=float); x.add_argument("--ke", type=int, default=0); x.set_defaults(f=c_jeda)
    x = s.add_parser("galeri"); x.add_argument("folder", nargs="?"); x.set_defaults(f=c_galeri)
    x = s.add_parser("sfx"); x.add_argument("folder"); x.add_argument("deskripsi"); x.add_argument("nama"); x.add_argument("--d", type=float); x.set_defaults(f=c_sfx)
    x = s.add_parser("still"); x.add_argument("folder"); x.add_argument("detik"); x.set_defaults(f=c_still)
    x = s.add_parser("strip"); x.add_argument("folder"); x.add_argument("dari", type=float); x.add_argument("sampai", type=float); x.add_argument("--n", type=int, default=8); x.set_defaults(f=c_strip)
    x = s.add_parser("video"); x.add_argument("folder"); x.add_argument("--nama"); x.add_argument("--proses", type=int); x.add_argument("--draf", action="store_true"); x.set_defaults(f=c_video)
    a = q.parse_args(); a.f(a)


if __name__ == "__main__": main()
