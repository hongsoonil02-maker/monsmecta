import asyncio
from playwright.async_api import async_playwright
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1400, "height": 1000})

        with open('public/assets/labels/02_몬스멕타_헤파맥스_100ml_라벨.html', encoding='utf-8') as f:
            html = f.read()

        await page.set_content(html)
        await page.wait_for_load_state("networkidle")

        for card in ["#card-white", "#card-dark"]:
            panel = page.locator(f"{card} .legal-panel")
            scroll_h = await panel.evaluate("el => el.scrollHeight")
            client_h = await panel.evaluate("el => el.clientHeight")
            print(f"Hepamax {card}: scrollH={scroll_h}, clientH={client_h}, diff={scroll_h - client_h}")

        # Measure sections for Hepamax white
        elements = [
            ("legal-header", "#card-white .legal-header"),
            ("sec-content", "#card-white .sec-content"),
            ("dose-box-single", "#card-white .dose-box-single"),
            ("warn-box-orig", "#card-white .warn-box-orig"),
            ("mfg-date-row", "#card-white .mfg-date-row"),
            ("original-footer", "#card-white .original-footer"),
        ]
        boxes = {}
        for name, sel in elements:
            b = await page.locator(sel).bounding_box()
            boxes[name] = b

        print("\n--- Gaps between sections in Hepamax ---")
        sections = [
            ("Header to SecContent", "legal-header", "sec-content"),
            ("SecContent to DoseBox", "sec-content", "dose-box-single"),
            ("DoseBox to WarnBox", "dose-box-single", "warn-box-orig"),
            ("WarnBox to MfgDate", "warn-box-orig", "mfg-date-row"),
            ("MfgDate to Footer", "mfg-date-row", "original-footer"),
        ]
        for label, s1, s2 in sections:
            gap = boxes[s2]['y'] - (boxes[s1]['y'] + boxes[s1]['height'])
            print(f"{label:<25}: gap = {gap:.2f}px ({gap/3.7795:.2f}mm)")

        await browser.close()

asyncio.run(main())

