import os
from playwright.sync_api import sync_playwright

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
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1400, "height": 900})
    
    print("=== CURRENT MEASUREMENTS: 100ML col-left ===")
    for path in html_files:
        full_path = os.path.abspath(path)
        page.goto(f"file:///{full_path.replace(os.sep, '/')}")
        page.evaluate("document.body.className = 'size-100'")
        page.wait_for_timeout(50)
        
        info = page.evaluate("""() => {
            const el = document.querySelector('.col-left');
            return {
                sh: el.scrollHeight,
                ch: el.clientHeight,
                diff: el.scrollHeight - el.clientHeight,
                badgeH: document.querySelector('.badge').offsetHeight,
                heroH: document.querySelector('.hero').offsetHeight,
                fxH: document.querySelector('.fx').offsetHeight,
                ingH: document.querySelector('.ing').offsetHeight,
                packH: document.querySelector('.pack').offsetHeight
            };
        }""")
        fname = os.path.basename(path)
        print(f"[{fname} 100ml] scrollH={info['sh']} clientH={info['ch']} diff={info['diff']} | badge={info['badgeH']} hero={info['heroH']} fx={info['fxH']} ing={info['ingH']} pack={info['packH']}")

    print("\n=== CURRENT MEASUREMENTS: 30ML col-left ===")
    for path in html_files:
        full_path = os.path.abspath(path)
        page.goto(f"file:///{full_path.replace(os.sep, '/')}")
        page.evaluate("""() => {
            if (typeof setVolume === 'function') {
                setVolume('30');
            } else {
                document.body.className = 'size-30';
                document.querySelectorAll('.fx-card-100').forEach(e => e.style.display = 'none');
                document.querySelectorAll('.fx-card-30').forEach(e => e.style.display = 'flex');
                document.querySelectorAll('.ing-body-100').forEach(e => e.style.display = 'none');
                document.querySelectorAll('.ing-body-30').forEach(e => e.style.display = 'block');
                const p = document.getElementById('pack-vol'); if (p) p.innerText = '30ml';
                const iv = document.getElementById('ing-vol-tag'); if (iv) iv.innerText = '30ml 정품 규격';
            }
        }""")
        page.wait_for_timeout(50)
        
        info = page.evaluate("""() => {
            const el = document.querySelector('.col-left');
            return {
                sh: el.scrollHeight,
                ch: el.clientHeight,
                diff: el.scrollHeight - el.clientHeight,
                badgeH: document.querySelector('.badge').offsetHeight,
                heroH: document.querySelector('.hero').offsetHeight,
                fxH: document.querySelector('.fx').offsetHeight,
                ingH: document.querySelector('.ing').offsetHeight,
                packH: document.querySelector('.pack').offsetHeight
            };
        }""")
        fname = os.path.basename(path)
        print(f"[{fname} 30ml] scrollH={info['sh']} clientH={info['ch']} diff={info['diff']} | badge={info['badgeH']} hero={info['heroH']} fx={info['fxH']} ing={info['ingH']} pack={info['packH']}")

    browser.close()
