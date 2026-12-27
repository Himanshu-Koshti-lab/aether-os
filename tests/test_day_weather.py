"""Day and Night scene: weather options (clear, haze, light or heavy rain) and optional lightning render without errors."""
import urllib.parse

from playwright.sync_api import sync_playwright


def test_day_weather_options_render_and_rain_density_follows_setting(app_server):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=["--no-sandbox"])
        page = browser.new_context(viewport={"width": 390, "height": 844}).new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(urllib.parse.urljoin(app_server, "index.html"), wait_until="load")
        page.wait_for_selector("#app")
        page.wait_for_timeout(300)
        if page.locator("#beta-ack").count():
            page.check("#beta-ack")
            page.click("#beta-demo")
            page.wait_for_timeout(300)
        page.evaluate("() => setAmbientEffect('Day and Night')")
        page.wait_for_timeout(300)
        for weather in ("Clear", "Haze", "Light rain", "Heavy rain", "Auto"):
            page.evaluate("(w) => { setDayWeather(w); setDayLightning(true); }", weather)
            page.wait_for_timeout(300)
        assert not errors, errors

        page.evaluate("() => setDayWeather('Heavy rain')")
        page.wait_for_timeout(300)
        assert page.evaluate("() => dnWeatherNow()") == "Heavy rain"
        assert page.evaluate("() => dnDropCount()") == 240

        page.evaluate("() => setDayWeather('Light rain')")
        page.wait_for_timeout(300)
        assert page.evaluate("() => dnDropCount()") == 70

        page.evaluate("() => setDayWeather('Clear')")
        page.wait_for_timeout(300)
        assert page.evaluate("() => dnWeatherNow()") == "Clear"
        assert not errors, errors
        browser.close()
