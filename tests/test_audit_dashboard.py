"""Browser regressions for the real four-edition dashboard and its shipped data."""
import functools
import http.server
from pathlib import Path
import re
import threading

import pytest

SITE = Path(__file__).resolve().parents[1] / "docs" / "site"


class SiteServer(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".js": "text/javascript", ".html": "text/html; charset=utf-8"}

    def log_message(self, *_):
        pass

    def do_GET(self):
        try:
            super().do_GET()
        except (BrokenPipeError, ConnectionAbortedError, ConnectionResetError):
            pass


@pytest.fixture
def dashboard():
    browser_api = pytest.importorskip("playwright.sync_api")
    with http.server.ThreadingHTTPServer(
        ("127.0.0.1", 0), functools.partial(SiteServer, directory=SITE)
    ) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with browser_api.sync_playwright() as pw:
                try:
                    browser = pw.chromium.launch(channel="chrome", headless=True)
                except browser_api.Error:
                    try:
                        browser = pw.chromium.launch(headless=True)
                    except browser_api.Error as error:
                        pytest.skip(f"Chromium not installed: {error}")
                page = browser.new_page(viewport={"width": 1440, "height": 900})
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                try:
                    yield page, f"http://127.0.0.1:{server.server_port}/six_compartments.html"
                    assert not errors, errors
                finally:
                    browser.close()
        finally:
            server.shutdown()
            thread.join(timeout=5)


def test_edition_locale_and_timeline(dashboard):
    page, url = dashboard
    page.add_init_script("""
      Storage.prototype.setItem = function () { throw new Error("storage disabled"); };
    """)
    page.goto(url + "?lang=en")
    page.wait_for_selector("#card_agrifusion")
    assert page.locator("html").get_attribute("lang") == "en"
    assert "red-fruit" in page.locator("#scopeNote").inner_text()
    assert page.locator("#inpStart").is_disabled()
    page.locator("#sliderTime").press("End")
    assert page.locator("#br_ideas").inner_text() == "No data at timestamp"
    assert page.locator("#chart_ideas polyline").count() > 0
    # The O(1) chart update retains the element and hides it after harvest.
    cursor = page.locator("#chart_ideas .time-cursor")
    assert cursor.get_attribute("opacity") == "0"
    page.locator("#sliderTime").press("Home")
    assert float(cursor.get_attribute("opacity")) > 0


    initial = page.locator('#selWin option[value="all"]').inner_text()
    assert "70" in initial
    page.locator('#editionBtns [data-ed="agc3"]').click()
    page.wait_for_selector("#card_cva")
    assert "42" in page.locator('#selWin option[value="all"]').inner_text()
    assert "estimated from device records" in page.locator("#scopeNote").inner_text()

    page.locator('[data-season="agc3_exp2"]').click()
    page.wait_for_function("document.querySelector('#lblTime').textContent.startsWith('2022-05')")
    assert "37" in page.locator('#selWin option[value="all"]').inner_text()
    page.locator("#btnLangToggle").click()
    assert page.locator("html").get_attribute("lang") == "zh-CN"
    assert "按队采收 37~45 天" in page.locator('#selWin option[value="all"]').inner_text()
    page.locator("#btnLangToggle").click()
    page.locator("#selWin").select_option("48")
    assert page.locator("#inpStart").is_enabled()
    assert page.locator("#btnPlay").inner_text() == "▶ Play"

    page.locator("#sliderTime").press("End")
    at_end = page.locator("#lblTime").inner_text()
    assert re.search(r"\((\d+)/\1\)$", at_end)
    page.locator("#sliderTime").press("Home")
    assert " (1/" in page.locator("#lblTime").inner_text()
    assert page.locator("#sliderTime").get_attribute("aria-valuetext").startswith("2022-05-02")

    page.locator("#btnSimMode").click()
    assert "Conditional" in page.locator("#summaryTitle").inner_text()
    assert page.locator("#btnSimMode").get_attribute("aria-pressed") == "true"
    page.locator("#btnErrMode").click()
    page.locator("#chart_cva").hover()
    assert "Error (sim − reference)" in page.locator(".chart-tip").inner_text()
    # Mouse hits use the SVG transform, not the outer element's width.
    point = page.locator("#chart_cva").evaluate('''svg => {
      const p = new DOMPoint(36, 52).matrixTransform(svg.getScreenCTM());
      return {x: p.x, y: p.y};
    }''')
    page.mouse.move(point["x"], point["y"])
    assert page.locator("#chart_cva .hover-line").get_attribute("x1") == "36.0"
    assert "2022-05-02 00:00" in page.locator(".chart-tip").inner_text()

    page.locator('[data-m="energy"]').click()
    assert page.locator("#btnErrMode").is_disabled()
    assert page.locator("#btnErrMode").get_attribute("aria-pressed") == "false"

    page.locator('[data-m="par"]').click()
    page.locator('[data-ed="agc1"]').click()
    page.wait_for_function("document.querySelector('#lblTime').textContent.startsWith('2018-08')")
    assert page.locator('[data-m="par"]').is_hidden()
    assert page.locator('[data-m="t"]').get_attribute("aria-pressed") == "true"


def test_older_failure_does_not_override_current_edition(dashboard):
    page, url = dashboard
    pending = []
    page.route("**/agc2_full_cycle.json**", lambda route: pending.append(route))
    page.goto(url + "?lang=en")
    page.wait_for_selector("#card_agrifusion")
    page.locator('[data-ed="agc2"]').click()
    page.wait_for_function("document.querySelector('#lblTime').textContent.includes('Loading AGC #2')")
    assert page.locator("#grid6 .tcard").count() == 0
    assert page.locator("#summaryBody tr").count() == 0
    assert page.locator("#btnSimMode").is_disabled()

    page.locator('[data-ed="agc4"]').click()
    page.wait_for_selector("#card_agrifusion")
    assert len(pending) == 1
    pending.pop().fulfill(status=503)
    page.wait_for_function("document.querySelector('#lblTime').textContent.startsWith('2024-')")
    assert page.locator("#card_agrifusion").is_visible()

    page.locator('[data-ed="agc2"]').click()
    page.wait_for_function("document.querySelector('#lblTime').textContent.includes('Loading AGC #2')")
    assert len(pending) == 1
    pending.pop().fulfill(status=404)
    page.wait_for_function("document.querySelector('#lblTime').textContent.includes('Could not load data')")
    page.locator("#btnLangToggle").click()
    assert "数据加载失败" in page.locator("#lblTime").inner_text()
    assert page.locator("#grid6 .tcard").count() == 0

