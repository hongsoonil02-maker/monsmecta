import asyncio
from playwright.async_api import async_playwright
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        
        # Test HTML snippet
        html_content = '''<!DOCTYPE html>
        <html>
        <head>
        <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;800;900&display=swap" rel="stylesheet">
        <style>
            * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Noto Sans KR', sans-serif; }
            body { background: #fff; padding: 20px; }
            .col-right { width: 54.3mm; border: 1px solid red; padding: 2px; }
            
            /* Option A: Two separate lines */
            .opt-a-lbl { font-size: 1.62mm; font-weight: 800; line-height: 1.30; }
            .opt-a-val { font-size: 1.62mm; font-weight: 700; line-height: 1.30; white-space: nowrap; }
            
            /* Option B: Standard statutory two pairs */
            .opt-b-row { display: flex; font-size: 1.62mm; line-height: 1.30; }
            .opt-b-lbl { font-weight: 800; white-space: nowrap; margin-right: 1mm; }
            .opt-b-val { font-weight: 700; white-space: nowrap; }

            /* Option C: Split with indent */
            .opt-c-val { font-size: 1.62mm; font-weight: 700; line-height: 1.30; padding-left: 2mm; }
        </style>
        </head>
        <body>
            <div id="box-a" class="col-right">
                <div class="opt-a-lbl">사료의 종류와 명칭 / 형태 / 용도 :</div>
                <div id="opt-a-val" class="opt-a-val">보조사료/미생물제/바실러스 서브틸리스(액상)/반려동물</div>
            </div>
            <br>
            <div id="box-b" class="col-right">
                <div class="opt-b-row">
                    <span class="opt-b-lbl">사료의 종류와 명칭 :</span>
                    <span class="opt-b-val">보조사료/미생물제/바실러스 서브틸리스</span>
                </div>
                <div class="opt-b-row">
                    <span class="opt-b-lbl">사료의 형태 / 용도 :</span>
                    <span class="opt-b-val">액상 / 반려동물</span>
                </div>
            </div>
        </body>
        </html>'''
        
        await page.set_content(html_content)
        await page.wait_for_load_state("networkidle")
        
        box_a = await page.locator("#box-a").bounding_box()
        val_a = await page.locator("#opt-a-val").bounding_box()
        
        print(f"Col width: {box_a['width']:.2f}px")
        print(f"Option A Val width: {val_a['width']:.2f}px, Exceeds? {val_a['width'] > box_a['width']}")
        
        # Also check Option B widths
        b_rows = await page.locator(".opt-b-row").all()
        for idx, r in enumerate(b_rows):
            r_box = await r.bounding_box()
            print(f"Option B Row {idx+1} width: {r_box['width']:.2f}px, Exceeds? {r_box['width'] > box_a['width']}")
            
        await browser.close()

asyncio.run(main())

