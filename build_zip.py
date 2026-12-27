#!/usr/bin/env python3
"""Buat creative-aldi-3d-potongan.zip (skill siap pasang) dari folder skills/. Jalankan setiap kali isi skill berubah."""
import zipfile
from pathlib import Path

NAME = "creative-aldi-3d-potongan"
ROOT = Path(__file__).resolve().parent
LEWATI = {".venv", "__pycache__", "node_modules", ".git"}


def buat():
    src, out = ROOT / "skills" / NAME, ROOT / f"{NAME}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for f in sorted(src.rglob("*")):
            r = f.relative_to(src)
            if f.is_file() and not LEWATI & set(r.parts):
                i = zipfile.ZipInfo((Path(NAME) / r).as_posix(), (2026, 1, 1, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED; i.external_attr = 0o644 << 16
                z.writestr(i, f.read_bytes())
    print(f"{out.name}: {out.stat().st_size / 1e6:.1f} MB"); return out


if __name__ == "__main__": buat()
