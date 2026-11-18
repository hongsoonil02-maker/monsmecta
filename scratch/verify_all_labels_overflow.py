import os, sys, pathlib
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

LABELS_DIR = "public/assets/labels"

files_to_test = [
    # Youth
    "01_monsmecta_original_youth.html",
    "02_monsmecta_hepamax_youth.html",
    "03_monsmecta_renal_youth.html",
    "04_monsmecta_cancercare_youth.html",
    "05_monsmecta_coldzero_youth.html",
    "06_monsmecta_skincare_youth.html",
    "07_monsmecta_heartcare_youth.html",
    "08_monsmecta_jointcare_youth.html",
    "09_monsmecta_powerase_youth.html",
    "10_monsmecta_probiotics_youth.html",
    "11_monsmecta_vitaplus_youth.html",
    # Modern
    "01_monsmecta_original_modern.html",
    "02_monsmecta_hepamax_modern.html",
    "03_monsmecta_renal_modern.html",
    "monsmecta_100ml_modern.html",
    "monsmecta_30ml_modern.html"
]

all_pass = True

with sync_playwright() as p:
    browser = p.chromium.launch()
    for fname in files_to_test:
        fpath = os.path.join(LABELS_DIR, fname)
        if not os.path.exists(fpath):
            print(f"Skipping missing: {fname}")
            continue
        uri = pathlib.Path(fpath).resolve().as_uri()
        page = browser.new_page(viewport={"width": 1280, "height": 1200})
        
        for size in ["30", "100"]:
            page.goto(f"{uri}?size={size}")
            page.wait_for_timeout(200)
            res = page.evaluate("""() => {
                const l = document.querySelector('.col-left');
                const r = document.querySelector('.col-right');
                const d = document.querySelector('.dose-t');
                const m = document.querySelector('.meta');
                const iv = document.querySelector('#ing-vol-tag');
                return {
                    lDiff: l ? l.scrollHeight - l.clientHeight : 0,
                    rDiff: r ? r.scrollHeight - r.clientHeight : 0,
                    doseText: d ? d.innerText : '',
                    metaText: m ? m.innerText : '',
                    ingVolTag: iv ? iv.innerText : ''
                };
            }""")
            l_ok = res['lDiff'] <= 0
            r_ok = res['rDiff'] <= 0
            meta_ok = "2026.10.20" in res['metaText']
            dose_ok = "증상에 따라 조절 가능" in res['doseText'] and "1 펌프" not in res['doseText']
            ing_tag_ok = (res['ingVolTag'] == "본제 1L 기준")
            
            if not (l_ok and r_ok and meta_ok and dose_ok and ing_tag_ok):
                print(f"[FAIL] {fname} ({size}ml): Front={res['lDiff']:+d}, Back={res['rDiff']:+d}, MetaOK={meta_ok}, DoseOK={dose_ok}, Tag='{res['ingVolTag']}'(OK={ing_tag_ok})")
                all_pass = False
            else:
                print(f"[PASS] {fname} ({size}ml): Front={res['lDiff']:+d}, Back={res['rDiff']:+d}, Date=OK, Dose=OK, Tag='{res['ingVolTag']}'")
        page.close()
    browser.close()

if all_pass:
    print("\n>>> ALL TESTS PASSED! ZERO OVERFLOW, DATE & DOSE VERIFIED! <<<")
else:
    print("\n>>> SOME TESTS FAILED! <<<")

