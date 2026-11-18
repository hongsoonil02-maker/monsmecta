from playwright.sync_api import sync_playwright
import pathlib

# Let's test 01_몬스멕타_100ml_라벨.html with 2-line dose box
with open("public/assets/labels/01_몬스멕타_100ml_라벨.html", "r", encoding="utf-8") as f:
    orig_html = f.read()

# Replace dose-box-single with 2 lines
old_dose = """                            <div class="dose-box-single">
                                <span class="title">용법 및 용량 :</span>
                                <span class="desc">1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</span>
                                <span class="sub">- 증상에 따라 조절 가능</span>
                            </div>"""

new_dose = """                            <div class="dose-box-single">
                                <div class="dose-row1">
                                    <span class="title">용법 및 용량 :</span>
                                    <span class="desc">1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</span>
                                </div>
                                <div class="dose-row2">
                                    <span class="sub">- 증상에 따라 조절 가능</span>
                                </div>
                            </div>"""

test_html = orig_html.replace(old_dose, new_dose)

# Add CSS for dose-row1 and dose-row2
test_css = """
        .dose-box-single {
            border-radius: 0.5mm;
            padding: 0.40mm 0.85mm 0.45mm;
            display: flex;
            flex-direction: column;
            gap: 0.20mm;
            font-size: 1.40mm;
            line-height: 1.20;
            margin: 0.30mm 0;
        }
        .dose-box-single .dose-row1 {
            display: flex;
            align-items: baseline;
            gap: 0.40mm;
            white-space: nowrap;
        }
        .dose-box-single .dose-row2 {
            display: flex;
            align-items: baseline;
            text-align: left;
            white-space: nowrap;
        }
"""
test_html = test_html.replace(".dose-box-single {", test_css + "\n        .old-dose-box-single {")

with open("scratch/test_2line_100ml.html", "w", encoding="utf-8") as f:
    f.write(test_html)

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 1200})
    page.goto(pathlib.Path("scratch/test_2line_100ml.html").resolve().as_uri())
    page.wait_for_timeout(300)
    res = page.evaluate("""() => {
        const darkR = document.querySelector('#card-dark .col-right');
        const whiteR = document.querySelector('#card-white .col-right');
        const darkL = document.querySelector('#card-dark .col-left');
        const whiteL = document.querySelector('#card-white .col-left');
        return {
            darkRDiff: darkR ? darkR.scrollHeight - darkR.clientHeight : 0,
            whiteRDiff: whiteR ? whiteR.scrollHeight - whiteR.clientHeight : 0,
            darkLDiff: darkL ? darkL.scrollHeight - darkL.clientHeight : 0,
            whiteLDiff: whiteL ? whiteL.scrollHeight - whiteL.clientHeight : 0,
        };
    }""")
    print("Test result with 2 lines:", res)
    page.screenshot(path="scratch/test_2line_100ml_screenshot.png")
    browser.close()

