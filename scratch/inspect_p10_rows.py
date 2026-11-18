import os, sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1400, "height": 900})
    path = os.path.abspath("public/assets/labels/10_monsmecta_probiotics_modern.html")
    page.goto(f"file:///{path.replace(os.sep, '/')}")
    page.evaluate("""() => {
        document.body.className = 'size-30';
        document.querySelectorAll('.fx-card-100').forEach(e => e.style.display = 'none');
        document.querySelectorAll('.fx-card-30').forEach(e => e.style.display = 'flex');
        document.querySelectorAll('.ing-body-100').forEach(e => e.style.display = 'none');
        document.querySelectorAll('.ing-body-30').forEach(e => e.style.display = 'block');
    }""")
    page.wait_for_timeout(50)
    
    rows = page.evaluate("""() => {
        return Array.from(document.querySelectorAll('.ing-body-30 .row')).map(r => ({
            text: r.innerText.replace(/\\n/g, ' '),
            h: r.offsetHeight
        }));
    }""")
    for r in rows:
        print(r)
    browser.close()
