"""Exercise browser controls and GLB rendering through the shipped HTML entry."""
import functools
import http.server
import json
from pathlib import Path
import struct
import threading

import pytest


SITE = Path(__file__).resolve().parents[1] / "docs" / "site"


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".js": "text/javascript", ".html": "text/html; charset=utf-8"}

    def log_message(self, *args):
        pass

    def do_GET(self):
        if self.path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return
        try:
            super().do_GET()
        except (ConnectionResetError, ConnectionAbortedError, BrokenPipeError):
            pass


def fixture_glb():
    """A triangle asset with separate materials and an authored vent closed pose."""
    bin_data = struct.pack("<9f", 0, 0, 0, 1, 0, 0, 0, 1, 0)
    asset = {
        "asset": {"version": "2.0"},
        "scene": 0,
        "scenes": [{"nodes": list(range(5))}],
        "nodes": [
            {"name": "RoofVent_Lee_Pivot", "rotation": [0, 0, 0.2474039593, 0.9689124217]},
            *({"name": name, "mesh": i} for i, name in enumerate(
                ["HeatingPipe_0", "HeatingPipe_1", "LEDBar_0", "LEDBar_1"])),
        ],
        "meshes": [{"primitives": [{"attributes": {"POSITION": 0}, "material": i}]}
                   for i in range(4)],
        "materials": [{"emissiveFactor": [1, 0, 0]} for _ in range(4)],
        "buffers": [{"byteLength": len(bin_data)}],
        "bufferViews": [{"buffer": 0, "byteLength": len(bin_data)}],
        "accessors": [{"bufferView": 0, "componentType": 5126, "count": 3,
                       "type": "VEC3", "min": [0, 0, 0], "max": [1, 1, 0]}],
    }
    json_data = json.dumps(asset).encode()
    json_data += b" " * (-len(json_data) % 4)
    chunks = struct.pack("<II", len(json_data), 0x4E4F534A) + json_data
    chunks += struct.pack("<II", len(bin_data), 0x004E4942) + bin_data
    return struct.pack("<4sII", b"glTF", 2, 12 + len(chunks)) + chunks


def test_platform_hardware_controls_and_glb_survive_language_toggle():
    browser_api = pytest.importorskip("playwright.sync_api")
    factory = functools.partial(Handler, directory=SITE)
    with http.server.ThreadingHTTPServer(("127.0.0.1", 0), factory) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with browser_api.sync_playwright() as pw:
                try:
                    browser = pw.chromium.launch(channel="chrome", headless=True, args=["--enable-unsafe-swiftshader"])
                except browser_api.Error:
                    try:
                        browser = pw.chromium.launch(headless=True, args=["--enable-unsafe-swiftshader"])
                    except browser_api.Error as err:
                        pytest.skip(f"Chromium not installed: {err}")
                try:
                    exercise(browser, server.server_port)
                finally:
                    browser.close()
        finally:
            server.shutdown()
            thread.join(timeout=5)


def exercise(browser, port):
    page = browser.new_page(viewport={"width": 1440, "height": 850})
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))

    def expose_runtime(route):
        result = route.fetch()
        marker = "\nrequestAnimationFrame(loop);\n</script>"
        html = result.text()
        hook = "\nwindow.runtime = { app, scene3D, currentHwOpts }; app.playing = false;"
        assert html.count(marker) == 1
        route.fulfill(response=result, body=html.replace(marker, hook + marker))

    page.route("**/greenhouse_platform.html", expose_runtime)
    page.goto(f"http://127.0.0.1:{port}/greenhouse_platform.html")
    page.wait_for_function("window.runtime?.app.st", timeout=15000)

    def change(selector, value):
        page.locator(selector).evaluate("""(el, value) => {
          el.value = value;
          el.dispatchEvent(new Event("change", {bubbles: true}));
        }""", str(value))

    change("#selLedPreset", "none")
    assert page.evaluate("runtime.scene3D.geomConfig.ledCount") == 0
    assert page.evaluate("runtime.currentHwOpts().ledMaxPar") == 0
    change("#inLedPar", 180)
    assert page.evaluate("runtime.scene3D.geomConfig.ledCount") > 0
    assert page.evaluate("runtime.currentHwOpts().ledMaxPar") == 180
    change("#inLedCnt", 0)
    assert page.evaluate("runtime.scene3D.geomConfig.ledCount") == 0
    change("#inLedCnt", 4)
    assert page.evaluate("runtime.scene3D.geomConfig.ledCount") == 4
    assert page.evaluate("runtime.currentHwOpts().ledMaxPar") > 0
    change("#selLedPreset", "none")
    change("#selLedPreset", "custom")
    assert page.evaluate("runtime.currentHwOpts().ledMaxPar") > 0
    change("#inLedPar", "")
    assert page.evaluate("runtime.currentHwOpts().ledMaxPar") == 200

    page.locator("#fileGlb").set_input_files(
        {"name": "test.glb", "mimeType": "model/gltf-binary", "buffer": fixture_glb()})
    page.wait_for_function("runtime.scene3D.ghRoot.getObjectByName('HeatingPipe_1')")
    assert page.locator("#fileGlb").input_value() == ""
    page.locator("#btnLangToggle").click()
    page.locator("#btnStep").click()
    assert "Run" in page.locator("#btnPlay").inner_text()
    assert page.evaluate("!!runtime.scene3D.ghRoot.getObjectByName('HeatingPipe_1')")
    angles, emitters = page.evaluate("""() => {
      const {scene3D: scene, app} = runtime;
      const vent = scene.ghRoot.getObjectByName('RoofVent_Lee_Pivot');
      for (let i = 0; i < 50; i++)
        scene._updateHardware({...app.st, ventLee: 100, led: 50, hReq: .8}, .08);
      const open = vent.rotation.z;
      for (let i = 0; i < 50; i++)
        scene._updateHardware({...app.st, ventLee: 0, led: 50, hReq: .8}, .08);
      return [[open, vent.rotation.z], ['HeatingPipe_0', 'HeatingPipe_1', 'LEDBar_0', 'LEDBar_1']
        .map(name => scene.ghRoot.getObjectByName(name).material.emissiveIntensity)];
    }""")
    assert angles == pytest.approx([-0.22, 0.5])
    assert emitters == pytest.approx([1.0, 1.0, 1.6, 1.6])
    assert not errors, errors
