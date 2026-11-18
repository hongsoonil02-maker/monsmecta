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

        var_base_css = '''
        .tm-dual-grid {
            display: flex;
            flex-direction: column;
            gap: 0.22mm;
            border-top: 0.18mm dashed #94a3b8;
            border-bottom: 0.18mm dashed #94a3b8;
            padding: 0.35mm 0;
            margin: 0.35mm 0 0.40mm 0;
        }
        #card-dark .tm-dual-grid {
            border-color: rgba(255, 255, 255, 0.22);
        }
        #card-white .tm-dual-grid {
            border-color: #cbd5e1;
        }
        .feed-type-box {
            display: flex;
            flex-direction: column;
            gap: 0.18mm;
            font-size: 1.62mm;
            line-height: 1.30;
            text-align: left;
        }
        .feed-type-box .feed-lbl {
            font-weight: 800;
        }
        .feed-type-box .feed-val {
            font-weight: 700;
        }
        #card-dark .feed-lbl { color: #38bdf8; }
        #card-dark .feed-val { color: #ffffff; }
        #card-white .feed-lbl { color: #000000 !important; font-weight: 900 !important; }
        #card-white .feed-val { color: #000000 !important; font-weight: 800 !important; }
        '''

        old_feed_html = '''<div class="feed-type-line">
                                    <span class="lbl">사료의 종류와 명칭 / 형태 / 용도 :</span> 보조사료/미생물제/바실러스 서브틸리스(액상)/반려동물
                                </div>'''

        # Var 1: Feed-type as 2 lines (Label line + Value line flush left)
        new_feed_html_var1 = '''<div class="feed-type-box">
                                    <div class="feed-lbl">사료의 종류와 명칭 / 형태 / 용도 :</div>
                                    <div class="feed-val">보조사료/미생물제/바실러스 서브틸리스(액상)/반려동물</div>
                                </div>'''

        # Var 2: Feed-type as 2 lines (Label line + Value line with 1.5mm indent)
        var2_css = var_base_css.replace('.feed-type-box .feed-val {', '.feed-type-box .feed-val {\n            padding-left: 1.5mm;')

        # Var 3: Feed-type as 2 pairs
        new_feed_html_var3 = '''<div class="feed-type-box">
                                    <div style="display:flex;">
                                        <span class="feed-lbl" style="width:23.5mm; flex-shrink:0;">사료의 종류와 명칭 :</span>
                                        <span class="feed-val">보조사료/미생물제/바실러스 서브틸리스</span>
                                    </div>
                                    <div style="display:flex;">
                                        <span class="feed-lbl" style="width:23.5mm; flex-shrink:0;">사료의 형태 / 용도 :</span>
                                        <span class="feed-val">액상 / 반려동물</span>
                                    </div>
                                </div>'''

        # Capture Var 1 header
        html_var1 = html.replace('.tm-dual-grid {', var_base_css + '\n.old-tm {').replace(old_feed_html, new_feed_html_var1)
        await page.set_content(html_var1)
        await page.wait_for_load_state("networkidle")
        hdr_w1 = page.locator("#card-white .legal-header")
        await hdr_w1.screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/test_hdr_var1_white.png")
        hdr_d1 = page.locator("#card-dark .legal-header")
        await hdr_d1.screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/test_hdr_var1_dark.png")

        # Capture Var 2 header
        html_var2 = html.replace('.tm-dual-grid {', var2_css + '\n.old-tm {').replace(old_feed_html, new_feed_html_var1)
        await page.set_content(html_var2)
        await page.wait_for_load_state("networkidle")
        hdr_w2 = page.locator("#card-white .legal-header")
        await hdr_w2.screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/test_hdr_var2_white.png")

        # Capture Var 3 header
        html_var3 = html.replace('.tm-dual-grid {', var_base_css + '\n.old-tm {').replace(old_feed_html, new_feed_html_var3)
        await page.set_content(html_var3)
        await page.wait_for_load_state("networkidle")
        hdr_w3 = page.locator("#card-white .legal-header")
        await hdr_w3.screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/test_hdr_var3_white.png")

        # Capture full cards for Var 1 to inspect overall balance
        card_w1 = page.locator("#card-white")
        await card_w1.screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/test_full_var1_white.png")
        card_d1 = page.locator("#card-dark")
        await card_d1.screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/test_full_var1_dark.png")

        await browser.close()
        print("Captured test headers and full cards!")

asyncio.run(main())

