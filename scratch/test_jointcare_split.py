import asyncio
from playwright.async_api import async_playwright
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1400, "height": 1000})

        with open('public/assets/labels/08_몬스멕타_조인트케어_100ml_라벨.html', encoding='utf-8') as f:
            html = f.read()

        old = '''<div class="materials-val-box">
                                        <span>바실러스 서브틸리스, 식이유황(MSM), 그린립 머슬 추출물,</span>
                                    <span>보스웰리아, 콘드로이친, 오메가3, 정제수</span>
                                    </div>'''
        new = '''<div class="materials-val-box">
                                        <span>바실러스 서브틸리스, 식이유황(MSM),</span>
                                        <span>그린립 머슬 추출물, 보스웰리아, 콘드로이친, 오메가3, 정제수</span>
                                    </div>'''
        test_html = html.replace(old, new)
        await page.set_content(test_html)
        await page.wait_for_load_state("networkidle")

        spans = await page.locator("#card-white .materials-val-box span").all()
        for idx, s in enumerate(spans):
            t = await s.inner_text()
            b = await s.bounding_box()
            print(f"Jointcare Line {idx+1}: '{t}', height={b['height']:.2f}px")

        panel = page.locator("#card-white .legal-panel")
        scroll_h = await panel.evaluate("el => el.scrollHeight")
        client_h = await panel.evaluate("el => el.clientHeight")
        print(f"Diff: {scroll_h - client_h}")

        await browser.close()

asyncio.run(main())

