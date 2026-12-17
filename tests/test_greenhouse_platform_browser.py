"""Browser regression for the shipped greenhouse page and its real worker."""
import functools
import http.server
from pathlib import Path
import threading

import pytest


SITE = Path(__file__).resolve().parents[1] / "docs" / "site"


class _SiteServer(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".js": "text/javascript", ".html": "text/html; charset=utf-8"}

    def log_message(self, *args):
        pass

    def do_GET(self):
        if self.path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
        else:
            try:
                super().do_GET()
            except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
                # The browser deliberately cancels superseded worker requests.
                pass


def test_platform_replay_and_diff_use_one_scenario():
    browser_api = pytest.importorskip("playwright.sync_api")
    with http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(_SiteServer, directory=SITE)) as server:
        serving = threading.Thread(target=server.serve_forever, daemon=True)
        serving.start()
        try:
            with browser_api.sync_playwright() as pw:
                try:
                    browser = pw.chromium.launch(channel="chrome", headless=True, args=["--enable-unsafe-swiftshader"])
                except browser_api.Error:
                    try:
                        browser = pw.chromium.launch(headless=True, args=["--enable-unsafe-swiftshader"])
                    except browser_api.Error as err:
                        pytest.skip(f"Chromium not installed: {err}")
                _assert_platform(browser, server.server_port)
        finally:
            server.shutdown()
            serving.join(timeout=5)


def _assert_platform(browser, port):
    page = browser.new_page(viewport={"width": 1440, "height": 850})
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)

    def inspect(route):
        result = route.fetch()
        html = result.text()
        marker = "\nrequestAnimationFrame(loop);\n</script>"
        assert html.count(marker) == 1
        hook = "\nwindow.check = { app, jumpToHours, stepSimulationOnce, resetSimulation }; app.playing = false;"
        route.fulfill(response=result, body=html.replace(marker, hook + marker))

    page.route("**/greenhouse_platform.html", inspect)
    page.goto(f"http://127.0.0.1:{port}/greenhouse_platform.html")
    page.wait_for_function("window.check?.app.st")
    ev = page.evaluate
    def set_value(selector, value, event="change"):
        page.locator(selector).evaluate("""(el, [val, ev]) => {
          el.value = val; el.dispatchEvent(new Event(ev, {bubbles:true}));
        }""", [value, event])

    page.locator("#btnDiffToggle").click()
    page.wait_for_function("check.app.cumBaseCache && check.app.cumCurCache")
    set_value("#inpDayJump", 17)
    page.wait_for_function("check.app.st.elapsedHours === 396 && check.app.replayTarget === null")
    same_pair = """() => {
      const a = check.app;
      return a.baseline.st.elapsedHours === a.st.elapsedHours &&
        a.instantB.elapsedHours === a.st.elapsedHours &&
        JSON.stringify(a.instantB.fluxes) === JSON.stringify(a.baseline.fluxes);
    }"""
    assert ev(same_pair)
    assert "供热 0.0 kWh/m²" in page.locator(".flux-cum-bar").inner_text()
    heat = ev("check.app.cumBaseCache.heatKwhM2")
    set_value(".dens-val[data-idx=\"0\"]", 12)
    assert ev("check.app.cumBaseCache === null && check.app.cumCurCache === null")
    page.wait_for_function("check.app.cumBaseCache && check.app.cumCurCache && check.app.replayTarget === null")
    assert ev(same_pair)
    assert ev("check.app.cumCurCache.heatKwhM2 === check.app.cumBaseCache.heatKwhM2")
    assert ev("check.app.cumBaseCache.heatKwhM2") != heat

    set_value("#selDuration", "1")
    set_value("#selWeatherMode", "rainy")
    ev("() => { for (let i = 0; i < 144; i++) check.stepSimulationOnce(false) }")
    read = "() => [check.app.st.elapsedHours, check.app.st.t, check.app.st.rh, check.app.wth.parOut]"
    live = ev(read)
    assert live[0] == 12
    assert ev("check.jumpToHours(12)")
    assert ev(read) == live
    set_value("#selWeatherMode", "sunny")
    page.wait_for_function("check.app.replayTarget === null && check.app.wth.weatherType === 'sunny'")
    sunny = ev(read)
    assert sunny[1] > live[1] + 1
    assert ev("check.jumpToHours(12)")
    assert ev(read) == sunny and ev(same_pair)

    set_value("#selDuration", "120")
    set_value("#selWeatherMode", "rainy")
    assert ev("check.jumpToHours(12)")
    assert ev(read) == live and ev(same_pair)
    measured = ev("""async () => {
      const e = document.getElementById("scrubDay");
      await new Promise(requestAnimationFrame);
      const start = performance.now();
      for (const d of [110, 90, 72]) {
        e.value = d;
        e.dispatchEvent(new Event("input", { bubbles: true }));
      }
      return performance.now() - start;
    }""")
    page.wait_for_function("check.app.replayTarget === null && check.app.st.elapsedHours === 72 * 24", timeout=25000)
    assert ev(same_pair)
    print(f"120-day scrub: 3 handlers dispatched in {measured:.1f} ms; latest result retained")
    assert not errors, errors
    browser.close()
