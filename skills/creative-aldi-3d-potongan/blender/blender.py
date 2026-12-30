#!/usr/bin/env python3
"""Jalur Blender (opsional): adegan dibangun dengan Python di Blender, dirender EEVEE, lalu digabung
dengan narasi, efek suara, dan subtitle yang sama seperti jalur Three.js.

  python blender.py cek                                   # cari Blender, versi, kartu grafis, ruang disk
  python blender.py build  <proyek> <build.py>            # jalankan build.py -> <proyek>/blender/adegan.blend
  python blender.py still  <proyek> 0.5,3.2,7 [--persen 25 --sampel 8]   # -> <proyek>/cek/blender.jpg
  python blender.py video  <proyek> [--nama Judul] [--frame FOLDER] [--lepas]

`video` melanjutkan dari frame yang belum ada kalau Blender crash (sampai 20 kali), lalu
mencampur audio, membuat subtitle, dan menyimpan MP4 di <proyek>/hasil/. Pakai --lepas supaya
render tetap jalan sebagai proses terpisah walaupun sesi chat terputus; pantau <proyek>/blender/jaga.log.
"""
import argparse, glob, json, os, platform, re, shutil, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL = HERE.parent
sys.path.insert(0, str(SKILL / "scripts"))
from common import die, ff, project, rjson  # noqa: E402


def cari_blender():
    e = os.environ.get("POTONG_BLENDER")
    if e and Path(e).exists():
        return e
    p = shutil.which("blender")
    if p:
        return p
    pola = []
    if platform.system() == "Windows":
        for root in (os.environ.get("ProgramFiles", r"C:\Program Files"), os.environ.get("ProgramFiles(x86)", "")):
            if root:
                pola.append(os.path.join(root, "Blender Foundation", "Blender*", "blender.exe"))
        pola.append(os.path.expandvars(r"%LOCALAPPDATA%\Programs\Blender Foundation\Blender*\blender.exe"))
    elif platform.system() == "Darwin":
        pola += ["/Applications/Blender*.app/Contents/MacOS/Blender", os.path.expanduser("~/Applications/Blender*.app/Contents/MacOS/Blender")]
    else:
        pola += ["/opt/blender*/blender", "/snap/bin/blender", os.path.expanduser("~/blender*/blender")]
    ada = sorted({f for p_ in pola for f in glob.glob(p_)}, key=lambda f: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", f)])
    return ada[-1] if ada else None


def bl_wajib():
    b = cari_blender()
    if not b:
        die("Blender tidak ditemukan. Pasang dari https://www.blender.org/download/ atau set POTONG_BLENDER ke lokasi blender.")
    return b


def ruang_gb(p):
    try:
        return shutil.disk_usage(p).free / 1e9
    except OSError:
        return -1


def c_cek(a):
    b = cari_blender()
    if not b:
        print("Blender  : TIDAK ADA  (jalur Blender tidak bisa dipakai; tetap pakai Three.js)")
        return
    v = subprocess.run([b, "--version"], capture_output=True, text=True).stdout.splitlines()
    print("Blender  :", b)
    print("Versi    :", v[0] if v else "?")
    g = shutil.which("nvidia-smi")
    if g:
        q = subprocess.run([g, "--query-gpu=name,memory.total", "--format=csv,noheader"], capture_output=True, text=True).stdout.strip()
        print("GPU      :", q or "?")
    else:
        print("GPU      : tidak terdeteksi lewat nvidia-smi (EEVEE tetap jalan, tapi bisa lambat)")
    import tempfile
    for nm, p in (("Temp", tempfile.gettempdir()), ("Skill", str(SKILL))):
        print(f"Ruang {nm:5}: {ruang_gb(p):.1f} GB kosong  ({p})")
    print("Ffmpeg   :", shutil.which("ffmpeg") or "TIDAK ADA")


def blend_dari(proj):
    f = proj / "blender" / "adegan.blend"
    if not f.exists():
        die(f"{f} belum ada. Jalankan dulu: blender.py build {proj} build.py")
    return f


def c_build(a):
    proj = project(a.proyek)
    out = proj / "blender" / "adegan.blend"
    out.parent.mkdir(exist_ok=True)
    env = dict(os.environ, POTONG_BLENDER_LIB=str(HERE))
    r = subprocess.run([bl_wajib(), "-b", "--factory-startup", "-P", str(Path(a.build).resolve()), "--", str(proj), str(out)], env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    err = [l for l in (r.stdout + r.stderr).splitlines() if "Traceback" in l or "Error" in l or "TERSIMPAN" in l]
    print("\n".join(err[-15:]) or (r.stdout + r.stderr)[-2000:])
    if r.returncode or not out.exists():
        print((r.stdout + r.stderr)[-3000:])
        die("build gagal")


def c_still(a):
    proj = project(a.proyek)
    blend = blend_dari(proj)
    d = proj / "cek" / "blender"
    shutil.rmtree(d, ignore_errors=True)
    r = subprocess.run([bl_wajib(), "-b", str(blend), "-P", str(HERE / "still.py"), "--", str(d), a.detik, str(a.persen), str(a.sampel)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    n = (r.stdout or "").count("FRAME ")
    if not n:
        print((r.stdout + r.stderr)[-3000:])
        die("still gagal")
    out = proj / "cek" / "blender.jpg"
    subprocess.run([sys.executable, str(HERE / "lembar.py"), str(d), str(out), str(a.kolom)], check=True)
    print(f"{n} gambar -> {out}")


def frame_hilang(F, n):
    for i in range(n):
        f = F / f"{i:05d}.jpg"
        if not f.exists() or f.stat().st_size == 0:
            return i
    return None


def nama_hasil(proj, nama):
    d = proj / "hasil"
    d.mkdir(exist_ok=True)
    base = re.sub(r"[^\w\-]+", "-", nama or proj.name).strip("-") or "video"
    f, k = d / f"{base}.mp4", 2
    while f.exists():
        f, k = d / f"{base}-v{k}.mp4", k + 1
    return f


def c_video(a):
    proj = project(a.proyek)
    blend = blend_dari(proj)
    if a.lepas:
        log = proj / "blender" / "jaga.log"
        cmd = [sys.executable, str(Path(__file__).resolve()), "video", str(proj)] + (["--nama", a.nama] if a.nama else []) + (["--frame", a.frame] if a.frame else [])
        kw = {"stdout": open(log, "a", encoding="utf-8"), "stderr": subprocess.STDOUT, "stdin": subprocess.DEVNULL}
        if platform.system() == "Windows":
            kw["creationflags"] = 0x00000008 | 0x00000200 | 0x08000000  # DETACHED | NEW_GROUP | NO_WINDOW
        else:
            kw["start_new_session"] = True
        subprocess.Popen(cmd, **kw)
        print(f"render jalan terpisah. Pantau: {log}  dan jumlah berkas di folder frame.")
        return
    P = rjson(proj / "proyek.json")
    fps = int(P.get("fps", 30))
    n = int(round(P["durasi"] * fps))
    F = Path(a.frame).resolve() if a.frame else proj / "cache" / "frame-blender"
    F.mkdir(parents=True, exist_ok=True)
    log = proj / "blender" / "render.log"
    b = bl_wajib()
    t0 = time.time()
    sebelum, sama = None, 0
    for coba in range(1, 21):
        i = frame_hilang(F, n)
        if i is None:
            break
        for z in F.glob("*.jpg"):
            if z.stat().st_size == 0:
                z.unlink()
        if ruang_gb(F) < 1.0:
            die(f"ruang disk di {F} tinggal {ruang_gb(F):.2f} GB. Kosongkan dulu atau pakai --frame ke drive lain.")
        import tempfile
        if ruang_gb(tempfile.gettempdir()) < 1.0:
            print(f"  ! ruang disk sistem/temp tinggal {ruang_gb(tempfile.gettempdir()):.2f} GB; Blender sering crash kalau ini penuh", flush=True)
        sama = sama + 1 if i == sebelum else 0
        sebelum = i
        if sama >= 4:
            die(f"Blender crash 5 kali berturut-turut di frame {i}. Lihat {log}.")
        print(f"[{time.strftime('%H:%M:%S')}] percobaan {coba}: render frame {i}..{n - 1}", flush=True)
        with open(log, "a", encoding="utf-8") as lg:
            r = subprocess.run([b, "-b", str(blend), "-o", str(F / "#####"), "-F", "JPEG", "-s", str(i), "-e", str(n - 1), "-a"], stdout=lg, stderr=subprocess.STDOUT)
        print(f"  selesai kode {r.returncode}", flush=True)
    i = frame_hilang(F, n)
    if i is not None:
        die(f"frame {i} masih belum ada setelah 20 percobaan. Lihat {log}.")
    print(f"semua {n} frame ada ({(time.time() - t0) / 60:.0f} menit)", flush=True)

    import audio  # dari scripts/
    (proj / "cache").mkdir(exist_ok=True)
    wav = proj / "cache" / "campur-blender.wav"
    audio.campur(proj, wav)
    ass = proj / "cache" / "subtitle-blender.ass"
    subprocess.run([sys.executable, str(HERE / "subtitle.py"), str(proj / "kata.json"), str(proj / "proyek.json"), str(ass)], check=True)
    out = nama_hasil(proj, a.nama)
    fonts = SKILL / "assets" / "fonts"
    # path di filter ffmpeg: garis miring maju dan titik dua di-escape (Windows)
    esc = lambda p: str(p).replace("\\", "/").replace(":", r"\:")
    vf = f"ass='{esc(ass)}':fontsdir='{esc(fonts)}'"
    subprocess.run([ff(), "-y", "-v", "error", "-framerate", str(fps), "-i", str(F / "%05d.jpg"), "-i", str(wav), "-vf", vf,
                    "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", str(out)], check=True)
    q = subprocess.run([ff("ffprobe"), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)], capture_output=True, text=True).stdout.strip()
    print(f"SELESAI {out}  ({float(q or 0):.2f} detik, target {P['durasi']:.2f})", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = ap.add_subparsers(dest="cmd", required=True)
    x = s.add_parser("cek"); x.set_defaults(f=c_cek)
    x = s.add_parser("build"); x.add_argument("proyek"); x.add_argument("build"); x.set_defaults(f=c_build)
    x = s.add_parser("still"); x.add_argument("proyek"); x.add_argument("detik"); x.add_argument("--persen", type=int, default=25); x.add_argument("--sampel", type=int, default=8); x.add_argument("--kolom", type=int, default=8); x.set_defaults(f=c_still)
    x = s.add_parser("video"); x.add_argument("proyek"); x.add_argument("--nama"); x.add_argument("--frame"); x.add_argument("--lepas", action="store_true"); x.set_defaults(f=c_video)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
