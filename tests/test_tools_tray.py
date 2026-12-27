"""Tools tray on Today: 3D tiles open calculator, compass and voice-note panes; voice notes save to Notes."""
import urllib.parse

from playwright.sync_api import sync_playwright


def test_tools_tray_calculator_and_voice_note_save(app_server):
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
        page.evaluate("() => setNav('today')")
        page.wait_for_timeout(300)
        page.locator("#tool-dock .tool-dock-handle").click()
        page.wait_for_timeout(400)
        assert page.locator("#tool-dock .tool-tile").count() == 3
        page.locator("#tool-dock .tool-tile").first.click()
        page.wait_for_timeout(300)
        for k in ["7", "×", "6", "="]:
            page.locator(f'.calc-key[data-k="{k}"]').click()
        assert page.locator("#tool-float #calc-out").inner_text().strip() == "42"
        assert page.locator("#tool-float").is_visible()

        page.locator("#tool-dock .tool-dock-handle").click()
        page.wait_for_timeout(300)
        page.locator("#tool-dock .tool-tile", has_text="Voice note").click()
        page.wait_for_timeout(300)
        page.fill("#voice-note-text", "Buy batteries for the smoke alarm")
        before = page.evaluate("() => toolsNoteInfo().n")
        page.locator("button.btn", has_text="Save to Notes").click()
        page.wait_for_timeout(300)
        assert page.evaluate("() => toolsNoteInfo().n") == before + 1
        assert "voice" in page.evaluate("() => toolsNoteInfo().tags")
        assert not errors, errors
        browser.close()
