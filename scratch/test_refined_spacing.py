import asyncio
from playwright.async_api import async_playwright
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1400, "height": 1000})

        # Test with Hepamax 02 and Monsmecta 01
        for prod_num, prod_name in [("01", "01_몬스멕타_100ml_라벨.html"), ("02", "02_몬스멕타_헤파맥스_100ml_라벨.html")]:
            with open(f'public/assets/labels/{prod_name}', encoding='utf-8') as f:
                html = f.read()

            # Test layout adjustments:
            # 1. feed-type-row inside sec-content
            # 2. hepamax 3-line raw materials
            # 3. uniform gaps

            refined_css = '''
            .legal-panel {
                height: 100%;
                padding: 1.35mm 0.85mm 1.35mm 0.85mm;
                display: flex;
                flex-direction: column;
                justify-content: space-between;
            }
            .legal-header {
                display: flex;
                flex-direction: column;
                gap: 0;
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
                padding: 0.32mm 0;
                margin: 0;
            }
            #card-dark .tm-dual-grid { border-color: rgba(255, 255, 255, 0.22); }
            #card-white .tm-dual-grid { border-color: #cbd5e1; }

            .sec-content {
                display: flex;
                flex-direction: column;
                gap: 0.55mm;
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
                padding: 0.35mm 0.85mm 0.40mm;
                display: flex;
                align-items: flex-start;
                gap: 0.45mm;
                margin: 0;
                text-align: left;
            }
            .warn-box-orig {
                border: 0.22mm solid;
                border-radius: 0.5mm;
                padding: 0.42mm 0.75mm;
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

            test_html = html.replace('.legal-panel {', refined_css + '\n.old-panel {')

            # Move feed-type-row into sec-content
            # In existing files:
            old_hdr_snippet = '''                                <div class="feed-type-row">
                                    <span class="feed-lbl">사료의 종류와 명칭 / 형태 / 용도 :</span>
                                    <div class="feed-val-box">
                                        <span class="feed-val-l1">보조사료/미생물제/</span>
                                        <span class="feed-val-l2">바실러스 서브틸리스(액상)/반려동물</span>
                                    </div>
                                </div>
                            </div>

                            <div class="sec-content">'''

            new_hdr_snippet = '''                            </div>

                            <div class="sec-content">
                                <div class="feed-type-row">
                                    <span class="feed-lbl">사료의 종류와 명칭 / 형태 / 용도 :</span>
                                    <div class="feed-val-box">
                                        <span class="feed-val-l1">보조사료/미생물제/</span>
                                        <span class="feed-val-l2">바실러스 서브틸리스(액상)/반려동물</span>
                                    </div>
                                </div>'''

            test_html = test_html.replace(old_hdr_snippet, new_hdr_snippet)

            # In Hepamax, replace raw materials with 3 lines
            if prod_num == "02":
                old_hep_mat = '''<div class="materials-val-box">
                                        <span>바실러스 서브틸리스, 비타민A, 아세트산나트륨, 프로피온산나트륨,</span>
                                    <span>포도당, 몬모릴로나이트, 타우린, D-소르비톨, L-라이신, 메티오닌, 정제수</span>
                                    </div>'''
                new_hep_mat = '''<div class="materials-val-box">
                                        <span>바실러스 서브틸리스, 비타민A, 아세트산나트륨,</span>
                                        <span>프로피온산나트륨, 포도당, 몬모릴로나이트,</span>
                                        <span>타우린, D-소르비톨, L-라이신, 메티오닌, 정제수</span>
                                    </div>'''
                test_html = test_html.replace(old_hep_mat, new_hep_mat)

            await page.set_content(test_html)
            await page.wait_for_load_state("networkidle")

            for card in ["#card-white", "#card-dark"]:
                panel = page.locator(f"{card} .legal-panel")
                scroll_h = await panel.evaluate("el => el.scrollHeight")
                client_h = await panel.evaluate("el => el.clientHeight")
                diff = scroll_h - client_h
                print(f"[{prod_num}] {card}: scrollH={scroll_h}, clientH={client_h}, diff={diff}")

            # Measure gaps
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

            g1 = boxes["sec-content"]['y'] - (boxes["legal-header"]['y'] + boxes["legal-header"]['height'])
            g_feed = boxes["info-row-0(등록성분)"]['y'] - (boxes["feed-type-row"]['y'] + boxes["feed-type-row"]['height'])
            g_reg = boxes["info-row-1(원료명칭)"]['y'] - (boxes["info-row-0(등록성분)"]['y'] + boxes["info-row-0(등록성분)"]['height'])
            g2 = boxes["dose-box-single"]['y'] - (boxes["sec-content"]['y'] + boxes["sec-content"]['height'])
            g3 = boxes["warn-box-orig"]['y'] - (boxes["dose-box-single"]['y'] + boxes["dose-box-single"]['height'])
            g4 = boxes["mfg-date-row"]['y'] - (boxes["warn-box-orig"]['y'] + boxes["warn-box-orig"]['height'])
            g5 = boxes["original-footer"]['y'] - (boxes["mfg-date-row"]['y'] + boxes["mfg-date-row"]['height'])

            print(f"[{prod_num}] Section Gaps: Hdr->Sec={g1:.1f}px, Sec->Dose={g2:.1f}px, Dose->Warn={g3:.1f}px, Warn->Mfg={g4:.1f}px, Mfg->Ftr={g5:.1f}px")
            print(f"[{prod_num}] Line Gaps in SecContent: Feed->Reg={g_feed:.1f}px, Reg->Mat={g_reg:.1f}px")

            await page.locator("#card-white .legal-panel").screenshot(path=f"scratch/balanced_panel_{prod_num}.png")

        await browser.close()
        print("Done rendering comparison!")

asyncio.run(main())

