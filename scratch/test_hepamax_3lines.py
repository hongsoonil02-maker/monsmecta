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

        # Test the 3 lines:
        # Line 1: 바실러스 서브틸리스, 비타민A, 아세트산나트륨,
        # Line 2: 프로피온산나트륨, 포도당, 몬모릴로나이트,
        # Line 3: 타우린, D-소르비톨, L-라이신, 메티오닌, 정제수
        old_mat_html = '''<div class="materials-val-box">
                                        <span>바실러스 서브틸리스, 비타민A, 아세트산나트륨, 프로피온산나트륨,</span>
                                    <span>포도당, 몬모릴로나이트, 타우린, D-소르비톨, L-라이신, 메티오닌, 정제수</span>
                                    </div>'''

        new_mat_html = '''<div class="materials-val-box">
                                        <span>바실러스 서브틸리스, 비타민A, 아세트산나트륨,</span>
                                        <span>프로피온산나트륨, 포도당, 몬모릴로나이트,</span>
                                        <span>타우린, D-소르비톨, L-라이신, 메티오닌, 정제수</span>
                                    </div>'''

        test_html = html.replace(old_mat_html, new_mat_html)

        await page.set_content(test_html)
        await page.wait_for_load_state("networkidle")

        spans = await page.locator("#card-white .materials-val-box span").all()
        for idx, s in enumerate(spans):
            t = await s.inner_text()
            b = await s.bounding_box()
            print(f"Line {idx+1}: '{t}', height={b['height']:.2f}px (Single line? {b['height'] < 16})")

        panel = page.locator("#card-white .legal-panel")
        scroll_h = await panel.evaluate("el => el.scrollHeight")
        client_h = await panel.evaluate("el => el.clientHeight")
        print(f"Hepamax #card-white: scrollH={scroll_h}, clientH={client_h}, diff={scroll_h - client_h}")

        await page.locator("#card-white .legal-panel").screenshot(path="scratch/hepamax_3line_mat.png")
        await browser.close()

asyncio.run(main())

