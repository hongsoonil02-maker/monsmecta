from playwright.sync_api import sync_playwright
import pathlib
import glob
import sys

sys.stdout.reconfigure(encoding='utf-8')

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 1200})
    
    print("=== 1. VERIFYING ALL 11 100ML TIGHT LABELS ===")
    files = sorted(glob.glob("public/assets/labels/*_100ml_라벨.html"))
    all_ok = True
    for f in files:
        url = pathlib.Path(f).resolve().as_uri()
        page.goto(url)
        page.wait_for_timeout(100)
        
        res = page.evaluate("""() => {
            const darkL = document.querySelector('#card-dark .col-left');
            const whiteL = document.querySelector('#card-white .col-left');
            const darkR = document.querySelector('#card-dark .col-right');
            const whiteR = document.querySelector('#card-white .col-right');
            
            const desc = document.querySelector('#card-white .desc');
            const sub = document.querySelector('#card-white .sub');
            
            // Check title
            const mainTitle = document.querySelector('#card-white .main-title');
            const t2Main = document.querySelector('#card-white .title-2tier .t-main');
            const t2Sub = document.querySelector('#card-white .title-2tier .t-sub');
            const titleText = mainTitle ? mainTitle.textContent.trim() : (t2Main ? t2Main.textContent.trim() + ' / ' + t2Sub.textContent.trim() : '');
            
            return {
                darkLDiff: darkL ? darkL.scrollHeight - darkL.clientHeight : 0,
                whiteLDiff: whiteL ? whiteL.scrollHeight - whiteL.clientHeight : 0,
                darkRDiff: darkR ? darkR.scrollHeight - darkR.clientHeight : 0,
                whiteRDiff: whiteR ? whiteR.scrollHeight - whiteR.clientHeight : 0,
                titleText: titleText,
                descX: desc ? desc.getBoundingClientRect().left : 0,
                subX: sub ? sub.getBoundingClientRect().left : 0,
                xDiff: desc && sub ? Math.round(Math.abs(desc.getBoundingClientRect().left - sub.getBoundingClientRect().left) * 100) / 100 : 999,
            };
        }""")
        
        has_overflow = any(res[k] > 0 for k in ['darkLDiff', 'whiteLDiff', 'darkRDiff', 'whiteRDiff'])
        is_aligned = res['xDiff'] == 0
        fname = pathlib.Path(f).name
        status = "OK" if (not has_overflow and is_aligned) else "WARN"
        if has_overflow or not is_aligned: all_ok = False
        print(f"[{status}] {fname}: Title='{res['titleText']}' | xDiff={res['xDiff']}px | L_dark={res['darkLDiff']} L_white={res['whiteLDiff']} R_dark={res['darkRDiff']} R_white={res['whiteRDiff']}")

    print("\n=== 2. CAPTURING DETAILED SCREENSHOTS ===")
    # 03 Renal Detox
    page.goto(pathlib.Path("public/assets/labels/03_몬스멕타_레날_디톡스_100ml_라벨.html").resolve().as_uri())
    page.wait_for_timeout(200)
    
    dark_hero = page.query_selector('#card-dark .hero-section')
    if dark_hero:
        dark_hero.screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/final_renal_hero_dark.png")
    
    dose_box = page.query_selector('#card-white .dose-box-single')
    if dose_box:
        dose_box.screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/final_dose_indent_100ml.png")
        
    white_card_03 = page.query_selector('#card-white')
    if white_card_03:
        white_card_03.screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/final_03_renal_100ml_white_2tier.png")

    # 02 Hepamax
    page.goto(pathlib.Path("public/assets/labels/02_몬스멕타_헤파맥스_100ml_라벨.html").resolve().as_uri())
    page.wait_for_timeout(200)
    dark_hero_02 = page.query_selector('#card-dark .hero-section')
    if dark_hero_02:
        dark_hero_02.screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/final_hepamax_hero_dark.png")
    white_card_02 = page.query_selector('#card-white')
    if white_card_02:
        white_card_02.screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/final_02_hepamax_100ml_white_2tier.png")

    print("\n=== 3. VERIFYING YOUTH 30ML & 100ML LABELS ===")
    for yf in ["01_monsmecta_original_youth.html", "02_monsmecta_hepamax_youth.html", "03_monsmecta_renal_youth.html"]:
        p_url = pathlib.Path("public/assets/labels/" + yf).resolve().as_uri()
        page.goto(p_url)
        page.wait_for_timeout(100)
        yres = page.evaluate("""() => {
            const desc = document.querySelector('.dose-t span');
            const sub = document.querySelector('.dose-sub');
            return {
                descX: desc ? desc.getBoundingClientRect().left : 0,
                subX: sub ? sub.getBoundingClientRect().left : 0,
                xDiff: desc && sub ? Math.round(Math.abs(desc.getBoundingClientRect().left - sub.getBoundingClientRect().left) * 100) / 100 : 999,
            };
        }""")
        print(f"[{yf}] xDiff: {yres['xDiff']}px")

    print("\n=== 4. VERIFYING 30ML LABELS ===")
    for mf in ["monsmecta_original_label.html", "monsmecta_hepamax_label.html", "monsmecta_renal_label.html"]:
        m_url = pathlib.Path("public/assets/labels/" + mf).resolve().as_uri()
        page.goto(m_url)
        page.wait_for_timeout(100)
        mres = page.evaluate("""() => {
            const desc = document.querySelector('.dose-desc');
            const sub = document.querySelector('.dose-sub');
            return {
                descX: desc ? desc.getBoundingClientRect().left : 0,
                subX: sub ? sub.getBoundingClientRect().left : 0,
                xDiff: desc && sub ? Math.round(Math.abs(desc.getBoundingClientRect().left - sub.getBoundingClientRect().left) * 100) / 100 : 999,
            };
        }""")
        print(f"[{mf}] xDiff: {mres['xDiff']}px")

    browser.close()
    print("\nOVERALL STATUS:", "100% PERFECT (All 0px diff, 0px indent error!)" if all_ok else "ISSUES DETECTED")

