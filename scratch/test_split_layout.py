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

        # New CSS
        new_feed_css = '''
        .feed-type-row {
            display: flex;
            align-items: baseline;
            font-size: 1.62mm;
            line-height: 1.28;
            text-align: left;
            margin-bottom: 0.10mm;
        }
        .feed-type-row .feed-lbl {
            font-weight: 800;
            white-space: nowrap;
            margin-right: 0.35mm;
            flex-shrink: 0;
            letter-spacing: -0.02em;
        }
        .feed-type-row .feed-val-box {
            display: flex;
            flex-direction: column;
            gap: 0.12mm;
            flex: 1;
            font-weight: 700;
            line-height: 1.25;
            white-space: nowrap;
            letter-spacing: -0.02em;
        }
        #card-dark .feed-type-row .feed-lbl { color: #38bdf8; }
        #card-dark .feed-type-row .feed-val-box { color: #ffffff; }
        #card-white .feed-type-row .feed-lbl { color: #000000 !important; font-weight: 900 !important; }
        #card-white .feed-type-row .feed-val-box { color: #000000 !important; font-weight: 800 !important; }
        '''

        # Old feed-type-box in html
        old_feed_html = '''<div class="feed-type-box">
                                    <div class="feed-lbl">사료의 종류와 명칭 / 형태 / 용도 :</div>
                                    <div class="feed-val">보조사료/미생물제/바실러스 서브틸리스(액상)/반려동물</div>
                                </div>'''

        new_feed_html = '''<div class="feed-type-row">
                                    <span class="feed-lbl">사료의 종류와 명칭 / 형태 / 용도 :</span>
                                    <div class="feed-val-box">
                                        <span class="feed-val-l1">보조사료/미생물제/</span>
                                        <span class="feed-val-l2">바실러스 서브틸리스(액상)/반려동물</span>
                                    </div>
                                </div>'''

        test_html = html.replace('.feed-type-box {', new_feed_css + '\n.old-feed-box {')
        test_html = test_html.replace(old_feed_html, new_feed_html)

        await page.set_content(test_html)
        await page.wait_for_load_state("networkidle")

        # Verify coordinates of line 1 and line 2
        for card in ["#card-white", "#card-dark"]:
            panel = page.locator(f"{card} .legal-panel")
            scroll_h = await panel.evaluate("el => el.scrollHeight")
            client_h = await panel.evaluate("el => el.clientHeight")
            diff = scroll_h - client_h
            
            l1_box = await page.locator(f"{card} .feed-val-l1").bounding_box()
            l2_box = await page.locator(f"{card} .feed-val-l2").bounding_box()
            x_diff = abs(l1_box['x'] - l2_box['x'])
            
            print(f"{card}: scrollH={scroll_h}, clientH={client_h}, diff={diff}")
            print(f"{card}: Line1 x={l1_box['x']:.2f}, Line2 x={l2_box['x']:.2f}, xDiff={x_diff:.2f}px")

        # Screenshot
        await page.locator("#card-white .legal-header").screenshot(path="scratch/test_split_white_hdr.png")
        await page.locator("#card-dark .legal-header").screenshot(path="scratch/test_split_dark_hdr.png")
        await page.locator("#card-white .legal-panel").screenshot(path="scratch/test_split_white_panel.png")

        await browser.close()
        print("Done rendering test!")

asyncio.run(main())

