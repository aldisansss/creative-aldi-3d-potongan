"""Render adegan frame demi frame lewat Chromium tanpa layar."""
import base64, http.server, os, re, sys, threading, time, urllib.parse
from concurrent.futures import ProcessPoolExecutor
from common import *

CPU = ["--use-angle=swiftshader", "--use-gl=angle", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]
GPU = ["--enable-gpu", "--ignore-gpu-blocklist", "--use-angle=" + {"win32": "d3d11", "darwin": "metal"}.get(sys.platform, "gl")]
UJI = """()=>{const g=document.createElement('canvas').getContext('webgl2');if(!g)return '';const d=g.getExtension('WEBGL_debug_renderer_info');return String(d?g.getParameter(d.UNMASKED_RENDERER_WEBGL):'webgl2')}"""
MIME = {".js": "text/javascript", ".html": "text/html", ".json": "application/json", ".jpg": "image/jpeg", ".png": "image/png", ".ttf": "font/ttf", ".woff2": "font/woff2"}


def server(proj):
    akar = {"engine": SKILL / "engine", "assets": ASSETS}
    class H(http.server.BaseHTTPRequestHandler):
        def log_message(s, *a): pass
        def do_GET(s):
            q = [x for x in urllib.parse.unquote(urllib.parse.urlparse(s.path).path).split("/") if x not in ("", ".")]
            if ".." in q: s.send_error(403); return
            f = akar[q[0]].joinpath(*q[1:]) if q and q[0] in akar else proj.joinpath(*q)
            if not f.is_file(): s.send_error(404); return
            b = f.read_bytes(); s.send_response(200); s.send_header("Content-Type", MIME.get(f.suffix, "application/octet-stream")); s.send_header("Content-Length", str(len(b))); s.send_header("Cache-Control", "no-store"); s.end_headers()
            try: s.wfile.write(b)
            except (BrokenPipeError, ConnectionResetError): pass
    v = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=v.serve_forever, daemon=True).start(); return v


def _buka_browser(p, ARGS):
    """Chromium milik Playwright; kalau tidak ada, Chromium lain yang sudah terpasang, lalu Chrome/Edge biasa."""
    if os.environ.get("POTONG_CHROMIUM"): return p.chromium.launch(args=ARGS, executable_path=os.environ["POTONG_CHROMIUM"])
    try: return p.chromium.launch(args=ARGS)
    except Exception as e: galat = e
    akar = [Path(x) for x in (os.environ.get("PLAYWRIGHT_BROWSERS_PATH"), Path.home() / ".cache/ms-playwright", Path.home() / "Library/Caches/ms-playwright", Path(os.environ.get("LOCALAPPDATA", "/tidak-ada")) / "ms-playwright", "/opt/pw-browsers") if x]
    for a in akar:
        for pola in ("chromium*/chrome-*/chrome", "chromium*/chrome-*/chrome.exe", "chromium*/chrome-*/headless_shell", "chromium*/chrome-*/*headless-shell*"):
            for f in sorted(a.glob(pola), reverse=True):
                try: return p.chromium.launch(args=ARGS, executable_path=str(f))
                except Exception: pass
    for ch in ("chrome", "msedge"):
        try: return p.chromium.launch(args=ARGS, channel=ch)
        except Exception: pass
    raise galat


def luncur(p):
    """Kartu grafis dipakai di Windows/Mac (atau POTONG_GPU=1); kalau tidak jalan, kembali ke prosesor. POTONG_GPU=0 mematikannya."""
    if os.environ.get("POTONG_GPU", "1" if sys.platform in ("win32", "darwin") else "0") == "1":
        try:
            b = _buka_browser(p, GPU); g = b.new_page(); nama = g.evaluate(UJI); g.close()
            if nama and "swiftshader" not in nama.lower(): return b
            b.close()
        except Exception: pass
    return _buka_browser(p, CPU)


def buka(p, proj, port):
    b = luncur(p); g = b.new_page(); g.on("pageerror", lambda e: print("  ERROR halaman:", str(e)[:900]))
    g.on("console", lambda m: print("  shader/console:", m.text[:900]) if m.type == "error" and "Failed to load resource" not in m.text else None)
    g.goto(f"http://127.0.0.1:{port}/engine/player.html"); g.wait_for_function("window.siap||window.galat", timeout=240000)
    e = g.evaluate("window.galat||''")
    if e: b.close(); die("scene.js bermasalah:\n" + e[:1500])
    return b, g


def kerja(a):
    proj, frames, out = a; from playwright.sync_api import sync_playwright
    out = Path(out); out.mkdir(parents=True, exist_ok=True); v = server(Path(proj))
    with sync_playwright() as p:
        b, g = buka(p, proj, v.server_address[1])
        for f in frames:
            d = out / f"{f:05d}.jpg"
            if d.exists(): continue
            t = d.with_suffix(".tmp"); t.write_bytes(base64.b64decode(g.evaluate(f"shot({f})").split(",")[1])); os.replace(t, d)
        n = g.evaluate("TOTAL"); b.close()
    v.shutdown(); return n


def info(proj):
    from playwright.sync_api import sync_playwright
    v = server(proj)
    with sync_playwright() as p:
        b, g = buka(p, proj, v.server_address[1]); r = g.evaluate("({n:TOTAL,sub:SUBTITLE,adegan:ADEGAN})"); b.close()
    v.shutdown(); return r


def frames(proj, daftar, out, proses=None):
    n = proses or max(1, min(4, (os.cpu_count() or 2)))
    if len(daftar) < 12: n = 1
    if n == 1: kerja((str(proj), daftar, str(out))); return
    k = -(-len(daftar) // (n * 4)); bag = [daftar[i:i + k] for i in range(0, len(daftar), k)]
    with ProcessPoolExecutor(n) as ex: list(ex.map(kerja, [(str(proj), b, str(out)) for b in bag]))


def lembar(proj, daftar, out, tujuan, kolom=5, lebar=380, waktu=True):
    import cv2, numpy as np
    I = []
    for f in daftar:
        im = imread(Path(out) / f"{f:05d}.jpg"); im = cv2.resize(im, (lebar, round(lebar * im.shape[0] / im.shape[1])), interpolation=cv2.INTER_AREA)
        s = "" if not waktu else f"{f / rjson(proj / 'proyek.json').get('fps', 30):.1f}s"; cv2.putText(im, s, (8, 26), 0, .8, (0, 0, 0), 4, cv2.LINE_AA); cv2.putText(im, s, (8, 26), 0, .8, (255, 255, 255), 2, cv2.LINE_AA); I.append(im)
    while len(I) % kolom: I.append(I[0] * 0)
    imwrite(tujuan, np.vstack([np.hstack(I[i:i + kolom]) for i in range(0, len(I), kolom)]), 88)
