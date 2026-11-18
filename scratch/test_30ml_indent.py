from playwright.sync_api import sync_playwright
import pathlib

with open("public/assets/labels/monsmecta_original_label.html", "r", encoding="utf-8") as f:
    orig = f.read()

old_html = """                    <!-- 용법 및 용량 -->
                    <div class="dose-box">
                        <div class="dose-row1">
                            <span class="dose-title">용법 및 용량 :</span>
                            <span class="dose-desc">1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</span>
                        </div>
                        <div class="dose-row2">
                            <span class="dose-sub">- 증상에 따라 조절 가능</span>
                        </div>
                    </div>"""

new_html = """                    <!-- 용법 및 용량 -->
                    <div class="dose-box">
                        <span class="dose-title">용법 및 용량 :</span>
                        <div class="dose-content">
                            <span class="dose-desc">1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</span>
                            <span class="dose-sub">- 증상에 따라 조절 가능</span>
                        </div>
                    </div>"""

test_30 = orig.replace(old_html, new_html)

old_css = """.dose-box {
            background: #10b98122;
            border: 0.12mm solid #10b981;
            border-radius: 0.35mm;
            padding: 0.25mm 0.45mm;
            display: flex;
            flex-direction: column;
            justify-content: center;
            line-height: 1.15;
            box-sizing: border-box;
            gap: 0.15mm;
            text-align: left;
        }
        .dose-box .dose-row1 {
            display: flex;
            align-items: baseline;
            gap: 0.30mm;
            white-space: nowrap;
            text-align: left;
        }
        .dose-box .dose-row2 {
            display: flex;
            align-items: baseline;
            white-space: nowrap;
            text-align: left;
        }
        .dose-title {
            font-size: 1.05mm;
            font-weight: 900;
            color: #10b981;
            line-height: 1;
            flex-shrink: 0;
        }
        .dose-desc {
            font-size: 1.05mm;
            font-weight: 900;
            color: #ffffff;
            line-height: 1;
        }
        .dose-sub {
            font-size: 0.95mm;
            color: #f1f5f9;
            font-weight: 700;
            line-height: 1;
            text-align: left;
        }"""

new_css = """.dose-box {
            background: #10b98122;
            border: 0.12mm solid #10b981;
            border-radius: 0.35mm;
            padding: 0.25mm 0.45mm;
            display: flex;
            align-items: flex-start;
            gap: 0.30mm;
            box-sizing: border-box;
            text-align: left;
        }
        .dose-title {
            font-size: 1.05mm;
            font-weight: 900;
            color: #10b981;
            line-height: 1.20;
            white-space: nowrap;
            flex-shrink: 0;
        }
        .dose-content {
            display: flex;
            flex-direction: column;
            gap: 0.10mm;
            text-align: left;
        }
        .dose-desc {
            font-size: 1.05mm;
            font-weight: 900;
            color: #ffffff;
            line-height: 1.20;
            white-space: nowrap;
        }
        .dose-sub {
            font-size: 0.92mm;
            color: #f1f5f9;
            font-weight: 700;
            line-height: 1.15;
            white-space: nowrap;
            text-align: left;
        }"""

test_30 = test_30.replace(old_css, new_css)

with open("scratch/test_30_indent.html", "w", encoding="utf-8") as f:
    f.write(test_30)

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 1200})
    page.goto(pathlib.Path("scratch/test_30_indent.html").resolve().as_uri())
    page.wait_for_timeout(300)
    res = page.evaluate("""() => {
        const desc = document.querySelector('.dose-desc');
        const sub = document.querySelector('.dose-sub');
        const box = document.querySelector('.col-right') || document.body;
        return {
            diff: box.scrollHeight - box.clientHeight,
            descX: desc ? desc.getBoundingClientRect().left : 0,
            subX: sub ? sub.getBoundingClientRect().left : 0,
            xDiff: desc && sub ? Math.abs(desc.getBoundingClientRect().left - sub.getBoundingClientRect().left) : 999,
        };
    }""")
    print("30ml Test Result:", res)
    dose_el = page.query_selector('.dose-box')
    if dose_el:
        dose_el.screenshot(path="scratch/test_dose_indent_30ml.png")
    browser.close()

