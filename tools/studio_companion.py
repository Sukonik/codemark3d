"""Loopback-only CodeMark Studio companion. Run in an installed TripoSR Python environment."""
import argparse
import http.server
import pathlib
import subprocess
import sys
import tempfile
import threading
from urllib.parse import urlsplit
from io import BytesIO

ROOT = pathlib.Path(__file__).resolve().parents[1]
MAX_INPUT = 20 * 1024 * 1024
LOCK = threading.Lock()

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--triposr", required=True, type=pathlib.Path)
    p.add_argument("--port", default=8765, type=int)
    args = p.parse_args()
    engine = args.triposr.resolve()
    if not (engine / "run.py").is_file():
        p.error("TripoSR run.py not found")
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = 25_000_000

    class Handler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **kw):
            super().__init__(*a, directory=str(ROOT / "studio"), **kw)
        def do_POST(self):
            if self.path != "/api/reconstruct":
                return self.send_error(404)
            allowed = {f"127.0.0.1:{args.port}", f"localhost:{args.port}"}
            host = self.headers.get("Host", "")
            origin = self.headers.get("Origin", "")
            if host not in allowed or origin != "http://" + host:
                return self.send_error(403, "Only same-origin local requests accepted")
            if self.headers.get("Content-Type") != "application/octet-stream":
                return self.send_error(415)
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if not 0 < length <= MAX_INPUT:
                    return self.send_error(413)
            except ValueError:
                return self.send_error(400)
            if not LOCK.acquire(blocking=False):
                return self.send_error(409, "Reconstruction already running")
            try:
                with tempfile.TemporaryDirectory(prefix="codemark-") as tmp:
                    work = pathlib.Path(tmp)
                    try:
                        with Image.open(BytesIO(self.rfile.read(length))) as im:
                            if im.width * im.height > 25_000_000:
                                return self.send_error(413, "Image dimensions too large")
                            im.thumbnail((1024,1024))
                            im.convert("RGBA").save(work / "input.png")
                    except Exception:
                        return self.send_error(400, "Invalid image")
                    proc = subprocess.run([sys.executable, str(engine / "run.py"), str(work / "input.png"), "--output-dir", str(work / "out"), "--model-save-format", "glb"], cwd=engine, timeout=1800, check=False)
                    output = work / "out" / "0" / "mesh.glb"
                    if proc.returncode or not output.is_file():
                        return self.send_error(502, "TripoSR failed; inspect local terminal")
                    data = output.read_bytes()
                    if data[:4] != b"glTF":
                        return self.send_error(502, "Invalid GLB")
                    self.send_response(200)
                    self.send_header("Content-Type", "model/gltf-binary")
                    self.send_header("Content-Length", str(len(data)))
                    self.end_headers()
                    self.wfile.write(data)
            except subprocess.TimeoutExpired:
                self.send_error(504, "TripoSR timeout")
            finally:
                LOCK.release()

    with http.server.ThreadingHTTPServer(("127.0.0.1", args.port), Handler) as server:
        print(f"Open http://127.0.0.1:{args.port}/v2/ (local only)")
        server.serve_forever()

if __name__ == "__main__":
    main()
