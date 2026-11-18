import asyncio
from playwright.async_api import async_playwright
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        
        html_content = '''<!DOCTYPE html>
        <html>
        <head>
        <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;800;900&display=swap" rel="stylesheet">
        <style>
            * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Noto Sans KR', sans-serif; }
            body { padding: 20px; }
            .col-right { width: 54.3mm; border: 1px solid red; }
            .info-row {
                display: flex;
                align-items: baseline;
                font-size: 1.62mm;
                line-height: 1.30;
                text-align: left;
            }
            .sec-lbl {
                font-weight: 800;
                margin-right: 0.40mm;
                white-space: nowrap;
                flex-shrink: 0;
            }
            .feed-val-box {
                display: flex;
                flex-direction: column;
                gap: 0.16mm;
                flex: 1;
                font-weight: 700;
                line-height: 1.28;
                white-space: nowrap;
            }
        </style>
        </head>
        <body>
            <div id="box" class="col-right">
                <div class="info-row">
                    <span id="lbl" class="sec-lbl">사료의 종류와 명칭 / 형태 / 용도 :</span>
                    <div id="val-box" class="feed-val-box">
                        <span id="line1">보조사료/미생물제/</span>
                        <span id="line2">바실러스 서브틸리스(액상)/반려동물</span>
                    </div>
                </div>
            </div>
        </body>
        </html>'''
        
        await page.set_content(html_content)
        await page.wait_for_load_state("networkidle")
        
        box = await page.locator("#box").bounding_box()
        lbl = await page.locator("#lbl").bounding_box()
        l1 = await page.locator("#line1").bounding_box()
        l2 = await page.locator("#line2").bounding_box()
        
        print(f"Col Width: {box['width']:.2f}px")
        print(f"Label Width: {lbl['width']:.2f}px")
        print(f"Line 1 (보조사료/미생물제/) Width: {l1['width']:.2f}px")
        print(f"Line 1 Total Width (Label + Line 1): {lbl['width'] + l1['width'] + 1.5:.2f}px vs Col {box['width']:.2f}px (Diff: {box['width'] - (lbl['width'] + l1['width'] + 1.5):.2f}px)")
        print(f"Line 2 (바실러스...) Width: {l2['width']:.2f}px")
        print(f"Line 2 Total Width (Label + Line 2): {lbl['width'] + l2['width'] + 1.5:.2f}px vs Col {box['width']:.2f}px (Diff: {box['width'] - (lbl['width'] + l2['width'] + 1.5):.2f}px)")
        
        await page.locator("#box").screenshot(path="scratch/test_user_feed_split.png")
        await browser.close()

asyncio.run(main())

