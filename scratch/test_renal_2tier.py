from playwright.sync_api import sync_playwright
import pathlib

# Let's test on 03 Renal Detox 100ml tight label
with open("public/assets/labels/03_몬스멕타_레날_디톡스_100ml_라벨.html", "r", encoding="utf-8") as f:
    text = f.read()

# Replace the single line title with 2-tier title
old_hero = """                        <div class="hero-section">
                            <div class="sub-desc">신장 기능 저하 및 요독증 관리에 탁월한</div>
                            <h1 class="main-title">몬스멕타<span class="tm-mark">™</span> 레날 디톡스</h1>
                            <h2 class="en-title orbitron">MONSMECTA<span class="tm-mark">™</span> RENAL DETOX</h2>
                        </div>"""

new_hero = """                        <div class="hero-section">
                            <div class="sub-desc">신장 기능 저하 및 요독증 관리에 탁월한</div>
                            <div class="title-2tier">
                                <div class="t-main">몬스멕타<span class="tm-mark">™</span></div>
                                <div class="t-sub">레날 디톡스</div>
                            </div>
                            <h2 class="en-title orbitron">MONSMECTA<span class="tm-mark">™</span> RENAL DETOX</h2>
                        </div>"""

test_html = text.replace(old_hero, new_hero)

# Add CSS for .title-2tier
extra_css = """
        .title-2tier {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            line-height: 1;
            margin-bottom: 0.35mm;
        }
        .title-2tier .t-main {
            font-size: 5.20mm;
            font-weight: 900;
            color: #ffffff;
            letter-spacing: -0.02em;
            line-height: 1.02;
            text-shadow: 0 0 2.0mm rgba(59, 130, 246, 0.7);
        }
        .title-2tier .t-sub {
            font-size: 4.30mm;
            font-weight: 900;
            color: #3b82f6;
            letter-spacing: -0.02em;
            line-height: 1.05;
            margin-top: 0.25mm;
            text-shadow: 0 0 1.5mm rgba(59, 130, 246, 0.5);
        }
"""
test_html = test_html.replace("</style>", extra_css + "\n    </style>", 1)

# Also test the dose box indent
old_dose = """                            <div class="dose-box-single">
                                <div class="dose-row1">
                                    <span class="title">용법 및 용량 :</span>
                                    <span class="desc">1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</span>
                                </div>
                                <div class="dose-row2">
                                    <span class="sub">- 증상에 따라 조절 가능</span>
                                </div>
                            </div>"""

new_dose = """                            <div class="dose-box-single">
                                <span class="title">용법 및 용량 :</span>
                                <div class="dose-content">
                                    <span class="desc">1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</span>
                                    <span class="sub">- 증상에 따라 조절 가능</span>
                                </div>
                            </div>"""

test_html = test_html.replace(old_dose, new_dose)

# CSS for dose box
old_dose_css = """.dose-box-single {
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

new_dose_css = """.dose-box-single {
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

test_html = test_html.replace(old_dose_css, new_dose_css)

with open("scratch/test_renal_2tier.html", "w", encoding="utf-8") as f:
    f.write(test_html)

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 1200})
    page.goto(pathlib.Path("scratch/test_renal_2tier.html").resolve().as_uri())
    page.wait_for_timeout(300)
    
    res = page.evaluate("""() => {
        const darkL = document.querySelector('#card-dark .col-left');
        const whiteL = document.querySelector('#card-white .col-left');
        const darkR = document.querySelector('#card-dark .col-right');
        const whiteR = document.querySelector('#card-white .col-right');
        
        const desc = document.querySelector('#card-white .desc');
        const sub = document.querySelector('#card-white .sub');
        
        return {
            darkLDiff: darkL ? darkL.scrollHeight - darkL.clientHeight : 0,
            whiteLDiff: whiteL ? whiteL.scrollHeight - whiteL.clientHeight : 0,
            darkRDiff: darkR ? darkR.scrollHeight - darkR.clientHeight : 0,
            whiteRDiff: whiteR ? whiteR.scrollHeight - whiteR.clientHeight : 0,
            descX: desc ? desc.getBoundingClientRect().left : 0,
            subX: sub ? sub.getBoundingClientRect().left : 0,
            xDiff: desc && sub ? Math.abs(desc.getBoundingClientRect().left - sub.getBoundingClientRect().left) : 999,
        };
    }""")
    print("Renal 2-Tier & Indent Test Result:", res)
    
    # Screenshots
    dark_hero = page.query_selector('#card-dark .hero-section')
    if dark_hero:
        dark_hero.screenshot(path="scratch/test_renal_dark_hero.png")
    
    card_dark = page.query_selector('#card-dark')
    if card_dark:
        card_dark.screenshot(path="scratch/test_renal_card_dark.png")
        
    card_white = page.query_selector('#card-white')
    if card_white:
        card_white.screenshot(path="scratch/test_renal_card_white.png")
        
    dose_el = page.query_selector('#card-white .dose-box-single')
    if dose_el:
        dose_el.screenshot(path="scratch/test_renal_dose_indent.png")
        
    browser.close()

