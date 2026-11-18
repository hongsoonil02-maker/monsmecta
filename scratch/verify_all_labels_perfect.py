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
            
            const doseRow1 = document.querySelector('#card-white .dose-row1');
            const doseRow2 = document.querySelector('#card-white .dose-row2');
            
            return {
                darkLDiff: darkL ? darkL.scrollHeight - darkL.clientHeight : 0,
                whiteLDiff: whiteL ? whiteL.scrollHeight - whiteL.clientHeight : 0,
                darkRDiff: darkR ? darkR.scrollHeight - darkR.clientHeight : 0,
                whiteRDiff: whiteR ? whiteR.scrollHeight - whiteR.clientHeight : 0,
                doseRow1Text: doseRow1 ? doseRow1.textContent.trim().replace(/\\s+/g, ' ') : '',
                doseRow2Text: doseRow2 ? doseRow2.textContent.trim().replace(/\\s+/g, ' ') : '',
            };
        }""")
        
        has_overflow = any(res[k] > 0 for k in ['darkLDiff', 'whiteLDiff', 'darkRDiff', 'whiteRDiff'])
        fname = pathlib.Path(f).name
        status = "FAIL" if has_overflow else "OK"
        if has_overflow: all_ok = False
        print(f"[{status}] {fname}: L_dark={res['darkLDiff']} L_white={res['whiteLDiff']} R_dark={res['darkRDiff']} R_white={res['whiteRDiff']}")
        print(f"       Dose 1: {res['doseRow1Text']}")
        print(f"       Dose 2: {res['doseRow2Text']}")
        
    print("\n=== 2. VERIFYING 03 RENAL DETOX CORE EFFECTS BOX ===")
    renal_file = "public/assets/labels/03_몬스멕타_레날_디톡스_100ml_라벨.html"
    page.goto(pathlib.Path(renal_file).resolve().as_uri())
    page.wait_for_timeout(200)
    
    fx_info = page.evaluate("""() => {
        const darkFx = document.querySelector('#card-dark .core-effects-box');
        const rows = darkFx.querySelectorAll('.effects-row');
        const rowTexts = Array.from(rows).map(r => r.textContent.trim().replace(/\\s+/g, ' '));
        const note = darkFx.querySelector('.eff-note');
        const noteStyle = note ? window.getComputedStyle(note) : null;
        
        return {
            rowCount: rows.length,
            rowTexts: rowTexts,
            noteTextAlign: noteStyle ? noteStyle.textAlign : '',
            noteMarginLeft: noteStyle ? noteStyle.marginLeft : '',
        };
    }""")
    print("Renal Detox Effects Rows:", fx_info['rowCount'])
    for idx, t in enumerate(fx_info['rowTexts']):
        print(f"   Row {idx+1}: {t}")
    print("Note style: textAlign =", fx_info['noteTextAlign'], "marginLeft =", fx_info['noteMarginLeft'])
    
    # Capture screenshot of the renal effects box
    dark_fx_el = page.query_selector('#card-dark .core-effects-box')
    if dark_fx_el:
        dark_fx_el.screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/final_renal_dark_fx.png")
    white_fx_el = page.query_selector('#card-white .core-effects-box')
    if white_fx_el:
        white_fx_el.screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/final_renal_white_fx.png")
    
    # Capture screenshot of full card-white for 03 Renal Detox and 01 Original
    white_card = page.query_selector('#card-white')
    if white_card:
        white_card.screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/final_03_renal_100ml_white.png")
        
    page.goto(pathlib.Path("public/assets/labels/01_몬스멕타_100ml_라벨.html").resolve().as_uri())
    page.wait_for_timeout(200)
    white_card_01 = page.query_selector('#card-white')
    if white_card_01:
        white_card_01.screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/final_01_original_100ml_white.png")
    
    # Capture dose box screenshot
    dose_el = page.query_selector('#card-white .dose-box-single')
    if dose_el:
        dose_el.screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/final_dose_box_white.png")

    print("\n=== 3. VERIFYING YOUTH 30ML & 100ML LABELS ===")
    for yf in ["01_monsmecta_original_youth.html", "02_monsmecta_hepamax_youth.html", "03_monsmecta_renal_youth.html"]:
        p_url = pathlib.Path("public/assets/labels/" + yf).resolve().as_uri()
        page.goto(p_url)
        page.wait_for_timeout(100)
        yres = page.evaluate("""() => {
            const d100 = document.querySelector('body.size-100 .dose');
            const d30 = document.querySelector('body.size-30 .dose');
            const dsub = document.querySelector('.dose-sub');
            return {
                dsubText: dsub ? dsub.textContent.trim() : '',
                dsubAlign: dsub ? window.getComputedStyle(dsub).textAlign : '',
            };
        }""")
        print(f"[{yf}] dose-sub: '{yres['dsubText']}', align: '{yres['dsubAlign']}'")

    browser.close()
    print("\nAll verifications completed successfully! Overall status:", "PERFECT (All 0px diff)" if all_ok else "ISSUES DETECTED")

