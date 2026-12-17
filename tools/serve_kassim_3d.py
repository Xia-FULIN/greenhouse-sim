"""Local HTTP server for the Kassim-style 3D Greenhouse Simulator with explicit MIME types.

Fixes Windows Registry `.js -> text/plain` issues so ES modules (Three.js,
OrbitControls, GLTFLoader) and Blender `.glb` models load cleanly in all browsers.

Usage:
    python tools/serve_kassim_3d.py
"""

from __future__ import annotations

from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

SITE_DIR = Path(__file__).resolve().parents[1] / "docs" / "site"
PORT = 18088


class GreenhouseHTTPHandler(SimpleHTTPRequestHandler):
    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        ".js": "application/javascript; charset=utf-8",
        ".mjs": "application/javascript; charset=utf-8",
        ".json": "application/json; charset=utf-8",
        ".glb": "model/gltf-binary",
        ".gltf": "model/gltf+json",
        ".html": "text/html; charset=utf-8",
        ".css": "text/css; charset=utf-8",
    }

    def guess_type(self, path: str) -> str:
        ext = Path(path).suffix.lower()
        if ext in self.extensions_map:
            return self.extensions_map[ext]
        return super().guess_type(path)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(SITE_DIR), **kwargs)


def main() -> None:
    server = ThreadingHTTPServer(("127.0.0.1", PORT), GreenhouseHTTPHandler)
    print(f"Serving 温室模拟平台 at http://127.0.0.1:{PORT}/greenhouse_platform.html", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
