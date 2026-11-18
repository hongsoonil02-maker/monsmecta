import asyncio
from playwright.async_api import async_playwright
import json
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

async def main():
    # Read 01_몬스멕타_100ml_라벨.html
    with open('public/assets/labels/01_몬스멕타_100ml_라벨.html', encoding='utf-8') as f:
        html = f.read()

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1400, "height": 1000})

        # We will test 3 variations:
        # Var 1: Feed-type as 2 lines (Label line + Value line flush left)
        # Var 2: Feed-type as 2 lines (Label line + Value line with 1.2mm indent)
        # Var 3: Feed-type as 2 lines statutory split (사료의 종류와 명칭: / 사료의 형태 / 용도:)

        var1_css = '''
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
            gap: 0.15mm;
            font-size: 1.62mm;
            line-height: 1.28;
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

        # Replace in html
        # First test Var 1
        html_var1 = html.replace('.tm-dual-grid {', var1_css + '\n.old-tm {')
        
        # Replace the HTML feed-type-line with feed-type-box
        old_feed_html = '''<div class="feed-type-line">
                                    <span class="lbl">사료의 종류와 명칭 / 형태 / 용도 :</span> 보조사료/미생물제/바실러스 서브틸리스(액상)/반려동물
                                </div>'''
        
        new_feed_html_var1 = '''<div class="feed-type-box">
                                    <div class="feed-lbl">사료의 종류와 명칭 / 형태 / 용도 :</div>
                                    <div class="feed-val">보조사료/미생물제/바실러스 서브틸리스(액상)/반려동물</div>
                                </div>'''
                                
        html_var1 = html_var1.replace(old_feed_html, new_feed_html_var1)

        await page.set_content(html_var1)
        await page.wait_for_load_state("networkidle")

        # Check heights
        for card_id in ["#card-white", "#card-dark"]:
            panel = page.locator(f"{card_id} .legal-panel")
            panel_box = await panel.bounding_box()
            scroll_h = await panel.evaluate("el => el.scrollHeight")
            client_h = await panel.evaluate("el => el.clientHeight")
            diff = scroll_h - client_h
            print(f"Var 1 {card_id}: height={panel_box['height']:.2f}px, scrollH={scroll_h}, clientH={client_h}, diff={diff}")

        # Screenshot legal panel of white card
        white_legal = page.locator("#card-white .legal-panel")
        await white_legal.screenshot(path="scratch/var1_white_legal.png")
        
        dark_legal = page.locator("#card-dark .legal-panel")
        await dark_legal.screenshot(path="scratch/var1_dark_legal.png")

        # Test Var 2 (with indent on feed-val)
        var2_css = var1_css.replace('.feed-type-box .feed-val {', '.feed-type-box .feed-val {\n            padding-left: 1.2mm;')
        html_var2 = html.replace('.tm-dual-grid {', var2_css + '\n.old-tm {').replace(old_feed_html, new_feed_html_var1)
        await page.set_content(html_var2)
        await page.wait_for_load_state("networkidle")
        white_legal = page.locator("#card-white .legal-panel")
        await white_legal.screenshot(path="scratch/var2_white_legal.png")

        # Test Var 3 (Statutory 2 pairs)
        new_feed_html_var3 = '''<div class="feed-type-box">
                                    <div style="display:flex; justify-content:space-between;">
                                        <span><span class="feed-lbl">사료의 종류와 명칭 :</span> <span class="feed-val">보조사료/미생물제/바실러스 서브틸리스</span></span>
                                    </div>
                                    <div style="display:flex; justify-content:space-between;">
                                        <span><span class="feed-lbl">사료의 형태 / 용도 :</span> <span class="feed-val">액상 / 반려동물</span></span>
                                    </div>
                                </div>'''
        html_var3 = html.replace('.tm-dual-grid {', var1_css + '\n.old-tm {').replace(old_feed_html, new_feed_html_var3)
        await page.set_content(html_var3)
        await page.wait_for_load_state("networkidle")
        for card_id in ["#card-white", "#card-dark"]:
            panel = page.locator(f"{card_id} .legal-panel")
            scroll_h = await panel.evaluate("el => el.scrollHeight")
            client_h = await panel.evaluate("el => el.clientHeight")
            diff = scroll_h - client_h
            print(f"Var 3 {card_id}: scrollH={scroll_h}, clientH={client_h}, diff={diff}")
        white_legal = page.locator("#card-white .legal-panel")
        await white_legal.screenshot(path="scratch/var3_white_legal.png")

        await browser.close()
        print("Done rendering test screenshots!")

asyncio.run(main())

