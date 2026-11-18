import asyncio
from playwright.async_api import async_playwright
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1400, "height": 1000})

        with open('public/assets/labels/01_몬스멕타_100ml_라벨.html', encoding='utf-8') as f:
            html = f.read()

        await page.set_content(html)
        await page.wait_for_load_state("networkidle")

        panel = page.locator("#card-white .legal-panel")
        panel_box = await panel.bounding_box()
        print(f"Panel: top={panel_box['y']:.2f}, height={panel_box['height']:.2f}")

        # List all key elements in order and get their bounding boxes
        elements = [
            ("reg-num-line", "#card-white .reg-num-line"),
            ("tm-dual-grid", "#card-white .tm-dual-grid"),
            ("feed-type-row", "#card-white .feed-type-row"),
            ("legal-header", "#card-white .legal-header"),
            ("sec-content", "#card-white .sec-content"),
            ("info-row-0(등록성분)", "#card-white .info-row:nth-child(1)"),
            ("info-row-1(원료명칭)", "#card-white .info-row:nth-child(2)"),
            ("info-row-2(대상)", "#card-white .info-row:nth-child(3)"),
            ("info-row-3(효과)", "#card-white .info-row:nth-child(4)"),
            ("effects-sub-list", "#card-white .effects-sub-list"),
            ("dose-box-single", "#card-white .dose-box-single"),
            ("warn-box-orig", "#card-white .warn-box-orig"),
            ("mfg-date-row", "#card-white .mfg-date-row"),
            ("original-footer", "#card-white .original-footer"),
        ]

        boxes = {}
        for name, sel in elements:
            loc = page.locator(sel)
            if await loc.count() > 0:
                b = await loc.bounding_box()
                boxes[name] = b
                print(f"{name:<25}: y={b['y']:.2f}, h={b['height']:.2f}, bottom={b['y']+b['height']:.2f}")

        # Measure gaps between consecutive sections
        print("\n--- Gaps between sections ---")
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

        print("\n--- Gaps inside sec-content ---")
        items = ["info-row-0(등록성분)", "info-row-1(원료명칭)", "info-row-2(대상)", "info-row-3(효과)", "effects-sub-list"]
        for i in range(len(items)-1):
            s1 = items[i]
            s2 = items[i+1]
            gap = boxes[s2]['y'] - (boxes[s1]['y'] + boxes[s1]['height'])
            print(f"{s1} -> {s2}: gap = {gap:.2f}px ({gap/3.7795:.2f}mm)")

        print("\n--- Gap between Feed-type and 등록성분량 ---")
        feed_gap = boxes["info-row-0(등록성분)"]['y'] - (boxes["feed-type-row"]['y'] + boxes["feed-type-row"]['height'])
        print(f"Feed-type to 등록성분량: gap = {feed_gap:.2f}px ({feed_gap/3.7795:.2f}mm)")

        await browser.close()

asyncio.run(main())

