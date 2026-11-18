import os, sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

html_files = [
    f"public/assets/labels/{i:02d}_{name}_modern.html"
    for i, name in [
        (1, "monsmecta_original"),
        (2, "monsmecta_hepamax"),
        (3, "monsmecta_renal"),
        (4, "monsmecta_cancercare"),
        (5, "monsmecta_coldzero"),
        (6, "monsmecta_skincare"),
        (7, "monsmecta_heartcare"),
        (8, "monsmecta_jointcare"),
        (9, "monsmecta_powerase"),
        (10, "monsmecta_probiotics"),
        (11, "monsmecta_vitaplus"),
    ]
] + [
    "public/assets/labels/monsmecta_100ml_modern.html",
    "public/assets/labels/monsmecta_30ml_modern.html"
]

all_passed = True

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1400, "height": 900})
    
    print("================================================================")
    print("1. VERIFYING 100ML LABELS (FRONT col-left & BACK col-right)")
    print("================================================================")
    for path in html_files:
        if "30ml_modern.html" in path: continue
        full_path = os.path.abspath(path)
        page.goto(f"file:///{full_path.replace(os.sep, '/')}")
        page.evaluate("document.body.className = 'size-100'")
        page.wait_for_timeout(30)
        
        res = page.evaluate("""() => {
            const l = document.querySelector('.col-left');
            const r = document.querySelector('.col-right');
            const lDiff = l ? l.scrollHeight - l.clientHeight : 0;
            const rDiff = r ? r.scrollHeight - r.clientHeight : 0;
            return {
                lDiff, rDiff,
                lSh: l ? l.scrollHeight : 0,
                lCh: l ? l.clientHeight : 0,
                rSh: r ? r.scrollHeight : 0,
                rCh: r ? r.clientHeight : 0
            };
        }""")
        fname = os.path.basename(path)
        ok = (res['lDiff'] <= 0 and res['rDiff'] <= 0)
        if not ok: all_passed = False
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {fname:<36} | Front diff: {res['lDiff']:+2d} (sh={res['lSh']}, ch={res['lCh']}) | Back diff: {res['rDiff']:+2d} (sh={res['rSh']}, ch={res['rCh']})")

    print("\n================================================================")
    print("2. VERIFYING 30ML LABELS (FRONT col-left & BACK col-right)")
    print("================================================================")
    for path in html_files:
        if "100ml_modern.html" in path: continue
        full_path = os.path.abspath(path)
        page.goto(f"file:///{full_path.replace(os.sep, '/')}")
        page.evaluate("""() => {
            if (typeof setSize === 'function') {
                setSize('30');
            } else if (typeof setVolume === 'function') {
                setVolume('30');
            } else {
                document.body.className = 'size-30';
            }
        }""")
        page.wait_for_timeout(30)
        
        res = page.evaluate("""() => {
            const l = document.querySelector('.col-left');
            const r = document.querySelector('.col-right');
            const lDiff = l ? l.scrollHeight - l.clientHeight : 0;
            const rDiff = r ? r.scrollHeight - r.clientHeight : 0;
            return {
                lDiff, rDiff,
                lSh: l ? l.scrollHeight : 0,
                lCh: l ? l.clientHeight : 0,
                rSh: r ? r.scrollHeight : 0,
                rCh: r ? r.clientHeight : 0
            };
        }""")
        fname = os.path.basename(path)
        ok = (res['lDiff'] <= 0 and res['rDiff'] <= 0)
        if not ok: all_passed = False
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {fname:<36} | Front diff: {res['lDiff']:+2d} (sh={res['lSh']}, ch={res['lCh']}) | Back diff: {res['rDiff']:+2d} (sh={res['rSh']}, ch={res['rCh']})")

    # Screenshots of key items
    os.makedirs("scratch/final_screens", exist_ok=True)
    shot_targets = [
        ("public/assets/labels/01_monsmecta_original_modern.html", "01_original"),
        ("public/assets/labels/02_monsmecta_hepamax_modern.html", "02_hepamax"),
        ("public/assets/labels/03_monsmecta_renal_modern.html", "03_renal"),
        ("public/assets/labels/10_monsmecta_probiotics_modern.html", "10_probiotics"),
    ]
    for path, tag in shot_targets:
        full_path = os.path.abspath(path)
        page.goto(f"file:///{full_path.replace(os.sep, '/')}")
        # 100ml
        page.evaluate("if (typeof setSize === 'function') setSize('100'); else document.body.className = 'size-100';")
        page.wait_for_timeout(40)
        page.query_selector(".sticker").screenshot(path=f"scratch/final_screens/{tag}_100ml.png")
        # 30ml
        page.evaluate("if (typeof setSize === 'function') setSize('30'); else document.body.className = 'size-30';")
        page.wait_for_timeout(40)
        page.query_selector(".sticker").screenshot(path=f"scratch/final_screens/{tag}_30ml.png")

    browser.close()
    print("\n================================================================")
    print("ALL TESTS PASSED?", all_passed)
    print("================================================================")

