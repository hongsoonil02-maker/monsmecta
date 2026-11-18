from playwright.sync_api import sync_playwright
import pathlib

# 1. Test 100ml tight label
with open("public/assets/labels/01_몬스멕타_100ml_라벨.html", "r", encoding="utf-8") as f:
    orig_100 = f.read()

# Replace HTML
old_100_html = """                            <div class="dose-box-single">
                                <div class="dose-row1">
                                    <span class="title">용법 및 용량 :</span>
                                    <span class="desc">1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</span>
                                </div>
                                <div class="dose-row2">
                                    <span class="sub">- 증상에 따라 조절 가능</span>
                                </div>
                            </div>"""

new_100_html = """                            <div class="dose-box-single">
                                <span class="title">용법 및 용량 :</span>
                                <div class="dose-content">
                                    <span class="desc">1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</span>
                                    <span class="sub">- 증상에 따라 조절 가능</span>
                                </div>
                            </div>"""

test_100 = orig_100.replace(old_100_html, new_100_html)

# Replace CSS
old_100_css = """.dose-box-single {
            border-radius: 0.5mm;
            padding: 0.35mm 0.85mm 0.40mm;
            display: flex;
            flex-direction: column;
            justify-content: center;
            gap: 0.20mm;
            margin: 0.20mm 0;
            text-align: left;
        }
        .dose-box-single .dose-row1 {
            display: flex;
            align-items: baseline;
            gap: 0.40mm;
            font-size: 1.40mm;
            line-height: 1.20;
            white-space: nowrap;
            text-align: left;
        }
        .dose-box-single .dose-row2 {
            display: flex;
            align-items: baseline;
            text-align: left;
            font-size: 1.25mm;
            line-height: 1.15;
            white-space: nowrap;
        }
        .dose-box-single .title {
            font-weight: 900;
            flex-shrink: 0;
        }
        .dose-box-single .desc {
            font-weight: 800;
        }
        .dose-box-single .sub {
            font-weight: 700;
            text-align: left;
        }"""

new_100_css = """.dose-box-single {
            border-radius: 0.5mm;
            padding: 0.35mm 0.85mm 0.40mm;
            display: flex;
            align-items: flex-start;
            gap: 0.45mm;
            margin: 0.20mm 0;
            text-align: left;
        }
        .dose-box-single .title {
            font-weight: 900;
            font-size: 1.40mm;
            line-height: 1.25;
            white-space: nowrap;
            flex-shrink: 0;
        }
        .dose-box-single .dose-content {
            display: flex;
            flex-direction: column;
            gap: 0.15mm;
            text-align: left;
        }
        .dose-box-single .desc {
            font-weight: 800;
            font-size: 1.40mm;
            line-height: 1.25;
            white-space: nowrap;
            text-align: left;
        }
        .dose-box-single .sub {
            font-weight: 700;
            font-size: 1.25mm;
            line-height: 1.20;
            white-space: nowrap;
            text-align: left;
        }"""

test_100 = test_100.replace(old_100_css, new_100_css)

with open("scratch/test_100_indent.html", "w", encoding="utf-8") as f:
    f.write(test_100)

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 1200})
    page.goto(pathlib.Path("scratch/test_100_indent.html").resolve().as_uri())
    page.wait_for_timeout(300)
    
    res = page.evaluate("""() => {
        const darkL = document.querySelector('#card-dark .col-left');
        const whiteL = document.querySelector('#card-white .col-left');
        const darkR = document.querySelector('#card-dark .col-right');
        const whiteR = document.querySelector('#card-white .col-right');
        
        const title = document.querySelector('#card-white .title');
        const desc = document.querySelector('#card-white .desc');
        const sub = document.querySelector('#card-white .sub');
        
        return {
            darkLDiff: darkL ? darkL.scrollHeight - darkL.clientHeight : 0,
            whiteLDiff: whiteL ? whiteL.scrollHeight - whiteL.clientHeight : 0,
            darkRDiff: darkR ? darkR.scrollHeight - darkR.clientHeight : 0,
            whiteRDiff: whiteR ? whiteR.scrollHeight - whiteR.clientHeight : 0,
            descX: desc ? desc.getBoundingClientRect().left : 0,
            subX: sub ? sub.getBoundingClientRect().left : 0,
            xDiff: sub && desc ? Math.abs(desc.getBoundingClientRect().left - sub.getBoundingClientRect().left) : 999,
        };
    }""")
    print("100ml Test Result:", res)
    
    dose_box = page.query_selector('#card-white .dose-box-single')
    if dose_box:
        dose_box.screenshot(path="scratch/test_dose_indent_100ml.png")
        
    browser.close()

