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

        # Let's test a harmonious layout where:
        # 1. feed-type-row is moved inside sec-content (as the first row of sec-content), OR kept as a distinct block with balanced margins
        # 2. Gap between rows inside sec-content is increased to 0.7mm - 0.9mm
        # 3. Section gaps between blocks are controlled and balanced!

        test_css = '''
        .legal-panel {
            height: 100%;
            padding: 1.40mm 0.85mm 1.40mm 0.85mm;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }

        .legal-header {
            display: flex;
            flex-direction: column;
            gap: 0;
            padding-bottom: 0;
        }
        .reg-num-line {
            display: flex;
            justify-content: space-between;
            align-items: baseline;
            line-height: 1.15;
            margin-bottom: 0.35mm;
        }
        .tm-dual-grid {
            display: flex;
            flex-direction: column;
            gap: 0.22mm;
            border-top: 0.18mm dashed #94a3b8;
            border-bottom: 0.18mm dashed #94a3b8;
            padding: 0.35mm 0;
            margin: 0;
        }
        #card-dark .tm-dual-grid { border-color: rgba(255, 255, 255, 0.22); }
        #card-white .tm-dual-grid { border-color: #cbd5e1; }

        /* Feed-type row inside sec-content */
        .sec-content {
            display: flex;
            flex-direction: column;
            gap: 0.65mm;
            margin: 0;
            text-align: left;
        }
        .feed-type-row {
            display: flex;
            align-items: baseline;
            font-size: 1.62mm;
            line-height: 1.28;
            text-align: left;
            margin: 0;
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
        .sec-val {
            font-weight: 700;
            flex: 1;
        }
        .materials-val-box {
            display: flex;
            flex-direction: column;
            gap: 0.16mm;
            flex: 1;
            font-weight: 600;
            line-height: 1.28;
        }
        .effects-sub-list {
            list-style: none;
            padding-left: 0.4mm;
            display: flex;
            flex-direction: column;
            gap: 0.22mm;
            margin: 0.05mm 0 0 0;
        }

        .dose-box-single {
            border-radius: 0.5mm;
            padding: 0.38mm 0.85mm 0.42mm;
            display: flex;
            align-items: flex-start;
            gap: 0.45mm;
            margin: 0;
            text-align: left;
        }
        .warn-box-orig {
            border: 0.22mm solid;
            border-radius: 0.5mm;
            padding: 0.45mm 0.75mm;
            display: flex;
            flex-direction: column;
            gap: 0.20mm;
            margin: 0;
        }
        .mfg-date-row {
            margin: 0;
            padding: 0;
        }
        .original-footer {
            margin: 0;
        }
        '''

        # Rearrange HTML so feed-type-row is inside sec-content
        # Let's inspect where feed-type-row currently is
        # Currently:
        # <div class="legal-header">
        #     <div class="reg-num-line">...</div>
        #     <div class="tm-dual-grid">...</div>
        #     <div class="feed-type-row">...</div>
        # </div>
        # <div class="sec-content">
        #     <div class="info-row">...등록성분량...</div>
        
        # In new layout:
        # <div class="legal-header">
        #     <div class="reg-num-line">...</div>
        #     <div class="tm-dual-grid">...</div>
        # </div>
        # <div class="sec-content">
        #     <div class="feed-type-row">...</div>
        #     <div class="info-row">...등록성분량...</div>

        # Replace in html
        old_legal_header = '''                            <div class="legal-header">
                                <div class="reg-num-line">
                                    <span class="reg-num-label">사료의 성분등록번호 :</span>
                                    <span class="reg-num-val">제 XX9UY0145호</span>
                                </div>
                                <div class="tm-dual-grid">
                                    <div class="tm-line">
                                        <span class="tm-lbl">🇰🇷 특허청 상표출원</span>
                                        <span class="tm-num">제40-2026-0140274호 (05류/31류)</span>
                                    </div>
                                    <div class="tm-line">
                                        <span class="tm-lbl">🇺🇸 미국 USPTO 출원</span>
                                        <span class="tm-num orbitron">App No. 50/041,096</span>
                                    </div>
                                </div>
                                <div class="feed-type-row">
                                    <span class="feed-lbl">사료의 종류와 명칭 / 형태 / 용도 :</span>
                                    <div class="feed-val-box">
                                        <span class="feed-val-l1">보조사료/미생물제/</span>
                                        <span class="feed-val-l2">바실러스 서브틸리스(액상)/반려동물</span>
                                    </div>
                                </div>
                            </div>

                            <div class="sec-content">
                                <div class="info-row">'''

        new_legal_header = '''                            <div class="legal-header">
                                <div class="reg-num-line">
                                    <span class="reg-num-label">사료의 성분등록번호 :</span>
                                    <span class="reg-num-val">제 XX9UY0145호</span>
                                </div>
                                <div class="tm-dual-grid">
                                    <div class="tm-line">
                                        <span class="tm-lbl">🇰🇷 특허청 상표출원</span>
                                        <span class="tm-num">제40-2026-0140274호 (05류/31류)</span>
                                    </div>
                                    <div class="tm-line">
                                        <span class="tm-lbl">🇺🇸 미국 USPTO 출원</span>
                                        <span class="tm-num orbitron">App No. 50/041,096</span>
                                    </div>
                                </div>
                            </div>

                            <div class="sec-content">
                                <div class="feed-type-row">
                                    <span class="feed-lbl">사료의 종류와 명칭 / 형태 / 용도 :</span>
                                    <div class="feed-val-box">
                                        <span class="feed-val-l1">보조사료/미생물제/</span>
                                        <span class="feed-val-l2">바실러스 서브틸리스(액상)/반려동물</span>
                                    </div>
                                </div>
                                <div class="info-row">'''

        test_html = html.replace('.legal-panel {', test_css + '\n.old-panel {')
        test_html = test_html.replace(old_legal_header, new_legal_header)

        await page.set_content(test_html)
        await page.wait_for_load_state("networkidle")

        for card in ["#card-white", "#card-dark"]:
            panel = page.locator(f"{card} .legal-panel")
            scroll_h = await panel.evaluate("el => el.scrollHeight")
            client_h = await panel.evaluate("el => el.clientHeight")
            diff = scroll_h - client_h
            print(f"{card}: scrollH={scroll_h}, clientH={client_h}, diff={diff}")

        # Measure new gaps
        elements = [
            ("legal-header", "#card-white .legal-header"),
            ("feed-type-row", "#card-white .feed-type-row"),
            ("info-row-0(등록성분)", "#card-white .info-row:nth-child(2)"),
            ("info-row-1(원료명칭)", "#card-white .info-row:nth-child(3)"),
            ("sec-content", "#card-white .sec-content"),
            ("dose-box-single", "#card-white .dose-box-single"),
            ("warn-box-orig", "#card-white .warn-box-orig"),
            ("mfg-date-row", "#card-white .mfg-date-row"),
            ("original-footer", "#card-white .original-footer"),
        ]
        boxes = {}
        for name, sel in elements:
            b = await page.locator(sel).bounding_box()
            boxes[name] = b

        print("\n--- New Gaps in test layout ---")
        g1 = boxes["sec-content"]['y'] - (boxes["legal-header"]['y'] + boxes["legal-header"]['height'])
        print(f"LegalHeader to SecContent: {g1:.2f}px ({g1/3.7795:.2f}mm)")

        g_feed_to_reg = boxes["info-row-0(등록성분)"]['y'] - (boxes["feed-type-row"]['y'] + boxes["feed-type-row"]['height'])
        print(f"FeedType to 등록성분량: {g_feed_to_reg:.2f}px ({g_feed_to_reg/3.7795:.2f}mm)")

        g_reg_to_mat = boxes["info-row-1(원료명칭)"]['y'] - (boxes["info-row-0(등록성분)"]['y'] + boxes["info-row-0(등록성분)"]['height'])
        print(f"등록성분량 to 원료명칭: {g_reg_to_mat:.2f}px ({g_reg_to_mat/3.7795:.2f}mm)")

        g2 = boxes["dose-box-single"]['y'] - (boxes["sec-content"]['y'] + boxes["sec-content"]['height'])
        print(f"SecContent to DoseBox: {g2:.2f}px ({g2/3.7795:.2f}mm)")

        g3 = boxes["warn-box-orig"]['y'] - (boxes["dose-box-single"]['y'] + boxes["dose-box-single"]['height'])
        print(f"DoseBox to WarnBox: {g3:.2f}px ({g3/3.7795:.2f}mm)")

        g4 = boxes["mfg-date-row"]['y'] - (boxes["warn-box-orig"]['y'] + boxes["warn-box-orig"]['height'])
        print(f"WarnBox to MfgDate: {g4:.2f}px ({g4/3.7795:.2f}mm)")

        g5 = boxes["original-footer"]['y'] - (boxes["mfg-date-row"]['y'] + boxes["mfg-date-row"]['height'])
        print(f"MfgDate to Footer: {g5:.2f}px ({g5/3.7795:.2f}mm)")

        # Screenshot
        await page.locator("#card-white .legal-panel").screenshot(path="scratch/balanced_test_white_panel.png")
        await page.locator("#card-dark .legal-panel").screenshot(path="scratch/balanced_test_dark_panel.png")

        await browser.close()
        print("Done rendering balanced test!")

asyncio.run(main())

