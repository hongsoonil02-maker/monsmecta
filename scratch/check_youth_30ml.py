import pathlib
from playwright.sync_api import sync_playwright

files = [
    ("01", "public/assets/labels/01_monsmecta_original_youth.html"),
    ("02", "public/assets/labels/02_monsmecta_hepamax_youth.html"),
    ("03", "public/assets/labels/03_monsmecta_renal_youth.html"),
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    for num, rel_path in files:
        page = browser.new_page(viewport={"width": 1280, "height": 1200})
        uri = pathlib.Path(rel_path).resolve().as_uri()
        page.goto(f"{uri}?size=30")
        page.wait_for_timeout(400)
        
        info = page.evaluate("""() => {
            const colLeft = document.querySelector('.col-left');
            const colRight = document.querySelector('.col-right');
            const hero = document.querySelector('.hero');
            const badge = document.querySelector('.badge');
            const tag = document.querySelector('.tag');
            return {
                lDiff: colLeft ? colLeft.scrollHeight - colLeft.clientHeight : 0,
                rDiff: colRight ? colRight.scrollHeight - colRight.clientHeight : 0,
                lSh: colLeft ? colLeft.scrollHeight : 0,
                lCh: colLeft ? colLeft.clientHeight : 0,
                rSh: colRight ? colRight.scrollHeight : 0,
                rCh: colRight ? colRight.clientHeight : 0,
            };
        }""")
        print(f"[{num}] {rel_path} | lDiff: {info['lDiff']:+2d} (sh={info['lSh']}, ch={info['lCh']}) | rDiff: {info['rDiff']:+2d} (sh={info['rSh']}, ch={info['rCh']})")
        page.close()
    browser.close()

