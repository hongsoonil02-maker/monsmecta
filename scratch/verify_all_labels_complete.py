import os, sys, pathlib
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

LABELS_DIR = "public/assets/labels"

files_to_test = [
    # Youth 11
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
    # Modern 11
    "01_monsmecta_original_modern.html",
    "02_monsmecta_hepamax_modern.html",
    "03_monsmecta_renal_modern.html",
    "04_monsmecta_cancercare_modern.html",
    "05_monsmecta_coldzero_modern.html",
    "06_monsmecta_skincare_modern.html",
    "07_monsmecta_heartcare_modern.html",
    "08_monsmecta_jointcare_modern.html",
    "09_monsmecta_powerase_modern.html",
    "10_monsmecta_probiotics_modern.html",
    "11_monsmecta_vitaplus_modern.html",
    # Standalone Modern
    "monsmecta_100ml_modern.html",
    "monsmecta_30ml_modern.html",
]

tight_100ml_files = [
    "01_몬스멕타_100ml_라벨.html",
    "02_몬스멕타_헤파맥스_100ml_라벨.html",
    "03_몬스멕타_레날_디톡스_100ml_라벨.html",
]

all_pass = True

with sync_playwright() as p:
    browser = p.chromium.launch()
    
    # Test Responsive Youth & Modern files
    for fname in files_to_test:
        fpath = os.path.join(LABELS_DIR, fname)
        if not os.path.exists(fpath):
            print(f"Skipping missing: {fname}")
            continue
        uri = pathlib.Path(fpath).resolve().as_uri()
        page = browser.new_page(viewport={"width": 1280, "height": 1200})
        
        sizes = ["100"] if "100ml_modern" in fname else (["30"] if "30ml_modern" in fname else ["30", "100"])
        for size in sizes:
            page.goto(f"{uri}?size={size}")
            page.wait_for_timeout(250)
            res = page.evaluate("""() => {
                const l = document.querySelector('.col-left');
                const r = document.querySelector('.col-right');
                const d = document.querySelector('.dose-t');
                const dp = document.querySelector('.dose');
                const m = document.querySelector('.meta');
                const iv = document.querySelector('#ing-vol-tag');
                return {
                    lDiff: l ? l.scrollHeight - l.clientHeight : 0,
                    rDiff: r ? r.scrollHeight - r.clientHeight : 0,
                    doseText: d ? d.innerText : '',
                    metaText: m ? m.innerText : '',
                    ingVolTag: iv ? iv.innerText : '',
                    doseOverflow: d && dp ? (d.scrollWidth > dp.clientWidth + 1) : false
                };
            }""")
            l_ok = res['lDiff'] <= 0
            r_ok = res['rDiff'] <= 0
            meta_ok = "2026.11.20" in res['metaText']
            dose_ok = "1일 2~3회" in res['doseText'] and "2ml" in res['doseText']
            ing_tag_ok = (res['ingVolTag'] == "본제 1L 기준")
            no_h_overflow = not res['doseOverflow']
            
            if not (l_ok and r_ok and meta_ok and dose_ok and ing_tag_ok and no_h_overflow):
                print(f"[FAIL] {fname} ({size}ml): FrontDiff={res['lDiff']:+d}, BackDiff={res['rDiff']:+d}, MetaOK={meta_ok}, DoseOK={dose_ok}, Tag='{res['ingVolTag']}', DoseOverflow={res['doseOverflow']}")
                all_pass = False
            else:
                print(f"[PASS] {fname} ({size}ml): Front={res['lDiff']:+d}, Back={res['rDiff']:+d}, Date=OK, Dose=OK, Tag=OK, DoseOverflow=False")
        page.close()

    # Test 100ml Tight files
    for fname in tight_100ml_files:
        fpath = os.path.join(LABELS_DIR, fname)
        if not os.path.exists(fpath):
            continue
        uri = pathlib.Path(fpath).resolve().as_uri()
        page = browser.new_page(viewport={"width": 1280, "height": 1200})
        page.goto(uri)
        page.wait_for_timeout(250)
        res = page.evaluate("""() => {
            const darkBadge = document.querySelector('#card-dark .ref');
            const whiteBadge = document.querySelector('#card-white .ref');
            const darkDose = document.querySelector('#card-dark .dose-box-single');
            const whiteDose = document.querySelector('#card-white .dose-box-single');
            const darkMeta = document.querySelector('#card-dark .mfg-date-row');
            const whiteMeta = document.querySelector('#card-white .mfg-date-row');
            return {
                darkBadge: darkBadge ? darkBadge.innerText : '',
                whiteBadge: whiteBadge ? whiteBadge.innerText : '',
                darkDose: darkDose ? darkDose.innerText : '',
                whiteDose: whiteDose ? whiteDose.innerText : '',
                darkMeta: darkMeta ? darkMeta.innerText : '',
                whiteMeta: whiteMeta ? whiteMeta.innerText : '',
            };
        }""")
        badge_ok = (res['darkBadge'] == "본제 1L 기준" and res['whiteBadge'] == "본제 1L 기준")
        dose_ok = ("1일 2~3회" in res['darkDose'] and "1일 2~3회" in res['whiteDose'] and "2ml" in res['darkDose'])
        date_ok = ("2026. 11. 20." in res['darkMeta'] and "2026. 11. 20." in res['whiteMeta'])
        if not (badge_ok and dose_ok and date_ok):
            print(f"[FAIL] {fname}: BadgeOK={badge_ok}, DoseOK={dose_ok}, DateOK={date_ok}, Meta='{res['darkMeta']}'")
            all_pass = False
        else:
            print(f"[PASS] {fname}: Badge=OK ('본제 1L 기준'), Dose=OK, Date=OK ('2026. 11. 20.')")
        page.close()

    browser.close()

print(f"\n==========================================")
print(f"OVERALL RESULT: {'ALL PASS (100% PERFECT)' if all_pass else 'SOME FAILED'}")
print(f"==========================================")
