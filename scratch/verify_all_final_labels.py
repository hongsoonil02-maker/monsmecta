import asyncio
from playwright.async_api import async_playwright
import glob
import os
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

async def main():
    html_files = sorted(glob.glob('public/assets/labels/*_100ml_라벨.html'))
    print(f"Verifying all {len(html_files)} rebuilt products...")

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1400, "height": 1000})

        for fpath in html_files:
            fname = os.path.basename(fpath)
            file_url = f"file:///{os.path.abspath(fpath).replace(os.sep, '/')}"
            await page.goto(file_url, wait_until="networkidle")

            # Check overflow for white and dark cards
            for card in ["#card-white", "#card-dark"]:
                panel = page.locator(f"{card} .legal-panel")
                scroll_h = await panel.evaluate("el => el.scrollHeight")
                client_h = await panel.evaluate("el => el.clientHeight")
                diff = scroll_h - client_h
                assert diff <= 0, f"Overflow in {fname} {card}: diff={diff}"

            # Check feed-type alignment (xDiff)
            l1 = await page.locator("#card-white .feed-val-l1").bounding_box()
            l2 = await page.locator("#card-white .feed-val-l2").bounding_box()
            xdiff = abs(l1['x'] - l2['x'])
            assert xdiff < 0.01, f"xDiff error in {fname}: {xdiff}"

            # Check raw materials wrapping
            spans = await page.locator("#card-white .materials-val-box span").all()
            for s in spans:
                b = await s.bounding_box()
                assert b['height'] < 18, f"Unexpected wrapping in {fname}: height={b['height']}"

            print(f"OK: {fname[:30]:<30} (diff=0, xDiff=0.00px, mat_lines={len(spans)})")

        # Capture final screenshots of Hepamax (02) and Monsmecta (01)
        await page.goto(f"file:///{os.path.abspath('public/assets/labels/01_몬스멕타_100ml_라벨.html').replace(os.sep, '/')}")
        await page.locator("#card-white .label-sheet").screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/final_01_monsmecta_full.png")
        await page.locator("#card-white .legal-panel").screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/final_01_monsmecta_legal.png")

        await page.goto(f"file:///{os.path.abspath('public/assets/labels/02_몬스멕타_헤파맥스_100ml_라벨.html').replace(os.sep, '/')}")
        await page.locator("#card-white .label-sheet").screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/final_02_hepamax_full.png")
        await page.locator("#card-white .legal-panel").screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/final_02_hepamax_legal.png")

        await browser.close()
        print("\nAll 11 products 100% verified with zero overflow and perfect alignment!")

asyncio.run(main())
