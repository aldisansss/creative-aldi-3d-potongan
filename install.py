#!/usr/bin/env python3
"""Pasang skill Creative Aldi 3D Potongan di Claude Code (komputer sendiri).

  python install.py --rencana       hanya tampilkan yang akan dilakukan
  python install.py --ya            jalankan (pakai setelah user setuju)
  --proyek FOLDER                   pasang untuk satu proyek saja, bukan semua
  --ffmpeg                          pasang FFmpeg juga lewat winget / Homebrew / apt bila belum ada

Three.js dan font sudah ada di dalam skill, jadi tidak perlu Node.js.
Paket Python dipasang di .venv milik skill, tidak mengubah Python sistem.
"""
import argparse, os, platform, shutil, subprocess, sys, tempfile, time, zipfile
from pathlib import Path

for s in (sys.stdout, sys.stderr):
    try: s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError): pass
NAME = "creative-aldi-3d-potongan"
AKAR = Path(__file__).resolve().parent
SRC = AKAR / "skills" / NAME
if not (SRC / "SKILL.md").exists() and (AKAR / f"{NAME}.zip").exists():       # hasil "Download ZIP" hanya berisi zip skill
    _t = tempfile.TemporaryDirectory(); zipfile.ZipFile(AKAR / f"{NAME}.zip").extractall(_t.name); SRC = Path(_t.name) / NAME


def run(c, **k):
    print("  $", " ".join(map(str, c)), flush=True); return subprocess.run([str(x) for x in c], **k)


def main():
    q = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    q.add_argument("--rencana", action="store_true"); q.add_argument("--ya", action="store_true"); q.add_argument("--proyek"); q.add_argument("--ffmpeg", action="store_true"); a = q.parse_args()
    if sys.version_info < (3, 9): sys.exit("Butuh Python 3.9 atau lebih baru: https://www.python.org/downloads/")
    if not (SRC / "SKILL.md").exists(): sys.exit(f"{NAME}.zip tidak ketemu. Ekstrak seluruh isi zip dari GitHub dulu.")
    dst = (Path(a.proyek).resolve() if a.proyek else Path.home()) / ".claude" / "skills" / NAME; ada = bool(shutil.which("ffmpeg") and shutil.which("ffprobe")); osn = platform.system()
    cmd = {"Windows": ["winget", "install", "--id", "Gyan.FFmpeg", "-e", "--accept-source-agreements", "--accept-package-agreements"], "Darwin": ["brew", "install", "ffmpeg"]}.get(osn, ["sudo", "apt-get", "install", "-y", "ffmpeg"])
    print(f"""Rencana pemasangan
  Skill      -> {dst}{'  (versi lama dipindah ke skill-backups)' if dst.exists() else ''}
  Three.js   sudah termasuk di dalam skill
  Python     numpy, scipy, opencv, playwright, espeakng-loader dari PyPI, di .venv milik skill
  Chromium   dari pemasang resmi Playwright
  FFmpeg     {'sudah ada' if ada else ('akan dipasang: ' if a.ffmpeg else 'BELUM ADA. Tambahkan --ffmpeg untuk memasang lewat: ') + ' '.join(cmd)}
  Lalu       uji render""")
    if a.rencana: return
    if not a.ya:
        try: ok = input("Lanjut? [y/T] ").strip().lower() in ("y", "ya")
        except EOFError: ok = False
        if not ok: sys.exit("Dibatalkan. Jalankan dengan --ya setelah setuju.")
    if not ada and a.ffmpeg:
        if not shutil.which(cmd[0]): print(f"  ! {cmd[0]} tidak ada; unduh FFmpeg dari https://ffmpeg.org/download.html")
        else: run(cmd)
    dst.parent.mkdir(parents=True, exist_ok=True); simpan = None
    if dst.exists():
        if (dst / ".venv").exists(): simpan = dst.parent / f".{NAME}-venv"; shutil.rmtree(simpan, ignore_errors=True); shutil.move(str(dst / ".venv"), str(simpan))
        b = dst.parent.parent / "skill-backups" / f"{NAME}-{time.strftime('%Y%m%d-%H%M%S')}"; b.parent.mkdir(parents=True, exist_ok=True); shutil.move(str(dst), str(b))
    shutil.copytree(SRC, dst, ignore=shutil.ignore_patterns(".venv", "__pycache__"))
    if simpan: shutil.move(str(simpan), str(dst / ".venv"))
    v = dst / ".venv"; py = v / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if not py.exists(): run([sys.executable, "-m", "venv", v], check=True)
    run([py, "-m", "pip", "install", "-q", "--upgrade", "pip"]); run([py, "-m", "pip", "install", "-q", "-r", dst / "requirements.txt"], check=True); 
    if run([py, "-m", "playwright", "install", "chromium"]).returncode: print("  ! Chromium gagal diunduh; dicoba dengan Chrome/Edge yang sudah terpasang")
    r = run([py, dst / "scripts" / "potong.py", "cek", "--uji"]).returncode
    print("\nSELESAI. Buka sesi Claude Code baru, lalu ketik: mulai bikin video potongan 3D" if r == 0 else "\nSkill sudah tersalin, tapi masih ada yang kurang (lihat daftar di atas dan docs/MASALAH.md)."); sys.exit(r)


if __name__ == "__main__": main()
