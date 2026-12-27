"""Alat bersama: lokasi folder, UTF-8 di Windows, baca-tulis berkas."""
import json, os, shutil, subprocess, sys
from pathlib import Path

os.environ.setdefault("PYTHONUTF8", "1")
for _s in (sys.stdout, sys.stderr):
    try: _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError): pass

SKILL = Path(__file__).resolve().parent.parent
ASSETS = SKILL / "assets"


def die(msg):
    sys.exit("GAGAL: " + msg)


def project(p):
    p = Path(p).resolve()
    if not (p / "proyek.json").exists():
        die(f"{p} bukan folder proyek (proyek.json tidak ada). Buat dulu: potong.py new <folder>")
    return p


def rjson(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def wjson(p, d, indent=None):
    Path(p).write_text(json.dumps(d, ensure_ascii=False, indent=indent), encoding="utf-8")


def ff(name="ffmpeg"):
    p = shutil.which(name)
    if not p: die(f"{name} belum terpasang (https://ffmpeg.org/download.html)")
    return p


def run(cmd, **k):
    return subprocess.run([str(c) for c in cmd], check=True, **k)


def imread(f, mode=1):
    import cv2, numpy as np
    return cv2.imdecode(np.fromfile(str(f), np.uint8), mode)          # aman untuk nama folder non-ASCII di Windows


def imwrite(f, im, q=90):
    import cv2
    cv2.imencode(Path(f).suffix, im, [cv2.IMWRITE_JPEG_QUALITY, q])[1].tofile(str(f))
