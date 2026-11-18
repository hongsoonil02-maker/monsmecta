import os, sys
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

sys.stdout.reconfigure(encoding='utf-8')
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1400, "height": 900})
    for path in html_files:
        full_path = os.path.abspath(path)
        page.goto(f"file:///{full_path.replace(os.sep, '/')}")
        page.evaluate("""() => {
            document.body.className = 'size-30';
            document.querySelectorAll('.fx-card-100').forEach(e => e.style.display = 'none');
            document.querySelectorAll('.fx-card-30').forEach(e => e.style.display = 'flex');
            document.querySelectorAll('.ing-body-100').forEach(e => e.style.display = 'none');
            document.querySelectorAll('.ing-body-30').forEach(e => e.style.display = 'block');
        }""")
        page.wait_for_timeout(30)
        res = page.evaluate("""() => {
            const rows100 = document.querySelectorAll('.ing-body-100 .row').length;
            const rows30 = document.querySelectorAll('.ing-body-30 .row').length;
            const ingH = document.querySelector('.ing').offsetHeight;
            const heroH = document.querySelector('.hero').offsetHeight;
            const fxH = document.querySelector('.fx').offsetHeight;
            return { rows100, rows30, ingH, heroH, fxH };
        }""")
        fname = os.path.basename(path)
        print(f"{fname}: 100_rows={res['rows100']} 30_rows={res['rows30']} ingH={res['ingH']} heroH={res['heroH']} fxH={res['fxH']}")
    browser.close()

