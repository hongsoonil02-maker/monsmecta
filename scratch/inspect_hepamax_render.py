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

        mat_box = page.locator("#card-white .materials-val-box")
        text = await mat_box.inner_text()
        print("Rendered text in materials-val-box:")
        print(text)

        # Get line boxes
        spans = await page.locator("#card-white .materials-val-box span").all()
        for idx, s in enumerate(spans):
            t = await s.inner_text()
            b = await s.bounding_box()
            print(f"Span {idx+1}: '{t}', height={b['height']:.2f}px")

        await page.locator("#card-white .legal-panel").screenshot(path="scratch/hepamax_raw_mat_current.png")
        await browser.close()

asyncio.run(main())

