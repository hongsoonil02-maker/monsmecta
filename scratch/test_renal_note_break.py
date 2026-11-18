from playwright.sync_api import sync_playwright
import pathlib

with open("public/assets/labels/03_몬스멕타_레날_디톡스_100ml_라벨.html", "r", encoding="utf-8") as f:
    orig_html = f.read()

# Let's replace the core-effects-box in card-dark and card-white
old_row2 = """                            <div class="effects-row">
                                <span class="eff-item"><span class="eff-dot"></span>신장 수치 안정화 보조</span>
                                <span class="eff-item" style="margin-left:2.5mm;"><span class="eff-dot"></span>활력 증진 및 에너지 대사</span>
                                <span class="eff-note">(*등의 개선에 도움)</span>
                            </div>"""

new_row2 = """                            <div class="effects-row">
                                <span class="eff-item"><span class="eff-dot"></span>신장 수치 안정화 보조</span>
                                <span class="eff-item" style="margin-left:auto;"><span class="eff-dot"></span>활력 증진 및 에너지 대사</span>
                            </div>
                            <div class="effects-row" style="justify-content: flex-end; margin-top: 0.10mm; margin-bottom: 0;">
                                <span class="eff-note" style="margin-left: auto;">(*등의 개선에 도움)</span>
                            </div>"""

test_html = orig_html.replace(old_row2, new_row2)

with open("scratch/test_renal_note_break.html", "w", encoding="utf-8") as f:
    f.write(test_html)

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 1200})
    page.goto(pathlib.Path("scratch/test_renal_note_break.html").resolve().as_uri())
    page.wait_for_timeout(300)
    res = page.evaluate("""() => {
        const darkL = document.querySelector('#card-dark .col-left');
        const whiteL = document.querySelector('#card-white .col-left');
        const darkR = document.querySelector('#card-dark .col-right');
        const whiteR = document.querySelector('#card-white .col-right');
        return {
            darkLDiff: darkL ? darkL.scrollHeight - darkL.clientHeight : 0,
            whiteLDiff: whiteL ? whiteL.scrollHeight - whiteL.clientHeight : 0,
            darkRDiff: darkR ? darkR.scrollHeight - darkR.clientHeight : 0,
            whiteRDiff: whiteR ? whiteR.scrollHeight - whiteR.clientHeight : 0,
        };
    }""")
    print("Test result with note row:", res)
    
    # Capture screenshot of the core-effects-box
    dark_fx = page.query_selector('#card-dark .core-effects-box')
    if dark_fx:
        dark_fx.screenshot(path="scratch/test_renal_dark_fx.png")
    white_fx = page.query_selector('#card-white .core-effects-box')
    if white_fx:
        white_fx.screenshot(path="scratch/test_renal_white_fx.png")
    browser.close()

