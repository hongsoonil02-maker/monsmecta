import asyncio
from playwright.async_api import async_playwright
import glob
import os
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

async def main():
    html_files = sorted(glob.glob('public/assets/labels/*_100ml_라벨.html'))
    print(f"Checking {len(html_files)} label files...")

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1400, "height": 1000})

        for fpath in html_files:
            fname = os.path.basename(fpath)
            file_url = f"file:///{os.path.abspath(fpath).replace(os.sep, '/')}"
            await page.goto(file_url, wait_until="networkidle")

            spans = await page.locator("#card-white .materials-val-box span").all()
            span_heights = []
            for s in spans:
                b = await s.bounding_box()
                t = await s.inner_text()
                span_heights.append((t, b['height']))

            panel = page.locator("#card-white .legal-panel")
            scroll_h = await panel.evaluate("el => el.scrollHeight")
            client_h = await panel.evaluate("el => el.clientHeight")
            diff = scroll_h - client_h

            wrapped = [t for t, h in span_heights if h > 18]
            print(f"{fname[:25]:<25}: spans={len(spans)}, wrapped={len(wrapped)}, diff={diff}")
            if wrapped:
                print(f"   Wrapped span: {wrapped}")

        await browser.close()

asyncio.run(main())

