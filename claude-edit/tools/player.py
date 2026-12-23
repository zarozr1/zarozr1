"""Local review player (127.0.0.1 only). Saves cuts.json and notes.json in the project."""
import json, re, subprocess
from array import array
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PAGE = Path(__file__).with_name("player.html")
RATE = 100  # waveform points per second


def peaks(src):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-vn", "-ac", "1", "-ar", "8000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    a, n = array("h", raw[: len(raw) // 2 * 2]), 8000 // RATE
    vals = [max(map(abs, a[i:i + n])) for i in range(0, len(a), n)]
    top = max(vals, default=1) or 1
    return [round(v / top, 2) for v in vals]


def serve(p, port):
    src = Path(json.loads((p / "project.json").read_text("utf8"))["source"])
    wave = peaks(src)
    media = {"/source": src, "/final": p / "out/final.mp4"}

    def read(name, default):
        f = p / name
        return json.loads(f.read_text("utf8")) if f.exists() else default

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a): pass

        def send(self, code, body=b"", kind="application/json", extra=()):
            self.send_response(code)
            for k, v in [("Content-Type", kind), ("Content-Length", str(len(body))), ("Cache-Control", "no-store"), *extra]:
                self.send_header(k, v)
            self.end_headers()
            self.wfile.write(body)

        def local(self):
            # Refuse other sites reaching this server through the browser.
            ok = self.headers.get("Host") in (f"127.0.0.1:{port}", f"localhost:{port}")
            origin = self.headers.get("Origin")
            return ok and origin in (None, f"http://127.0.0.1:{port}", f"http://localhost:{port}")

        def do_GET(self):
            path = self.path.split("?")[0]
            if not self.local():
                return self.send(403)
            if path == "/":
                return self.send(200, PAGE.read_bytes(), "text/html; charset=utf-8")
            if path == "/data":
                return self.send(200, json.dumps({
                    "name": p.name, "rate": RATE, "peaks": wave, "words": read("words.json", {"words": []})["words"],
                    "segments": read("cuts.json", {"segments": []})["segments"], "notes": read("notes.json", []),
                    "final": (p / "out/final.mp4").exists()}).encode())
            f = media.get(path)
            if not f or not f.exists():
                return self.send(404)
            size = f.stat().st_size
            m = re.match(r"bytes=(\d+)-(\d*)", self.headers.get("Range", ""))
            start = int(m[1]) if m else 0
            end = min(int(m[2]) if m and m[2] else size - 1, size - 1)
            if start >= size:
                return self.send(416, extra=[("Content-Range", f"bytes */{size}")])
            self.send_response(206 if m else 200)
            self.send_header("Content-Type", "video/quicktime" if f.suffix.lower() == ".mov" else "video/mp4")
            self.send_header("Accept-Ranges", "bytes")
            self.send_header("Content-Length", str(end - start + 1))
            if m:
                self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
            self.end_headers()
            try:
                with f.open("rb") as fh:
                    fh.seek(start); left = end - start + 1
                    while left > 0 and (b := fh.read(min(1 << 18, left))):
                        self.wfile.write(b); left -= len(b)
            except (BrokenPipeError, ConnectionResetError):
                pass

        def do_POST(self):
            if not self.local():
                return self.send(403)
            try:
                data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
                if self.path == "/cuts":
                    segs = data["segments"]
                    if any(not 0 <= s["start"] < s["end"] for s in segs):
                        return self.send(400)
                    name, out = "cuts.json", {"segments": segs}
                elif self.path == "/notes":
                    name, out = "notes.json", [{"t": float(n["t"]), "text": str(n["text"])} for n in data]
                else:
                    return self.send(404)
            except (ValueError, KeyError, TypeError):
                return self.send(400)
            tmp = p / (name + ".tmp")
            tmp.write_text(json.dumps(out, ensure_ascii=False, indent=1), "utf8")
            tmp.replace(p / name)
            self.send(200, b"{}")

    print(f"Player: http://localhost:{port}   (Ctrl+C to stop)", flush=True)
    try:
        ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()
    except KeyboardInterrupt:
        pass
