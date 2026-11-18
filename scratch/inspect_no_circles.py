import pathlib
from playwright.sync_api import sync_playwright

uri = pathlib.Path("public/assets/labels/01_monsmecta_original_youth.html").resolve().as_uri()

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 1200})
    page.goto(f"{uri}?size=30")
    page.wait_for_timeout(400)
    
    nos = page.evaluate("""() => {
        const rows = document.querySelectorAll('.ing-body-30 .row');
        return Array.from(rows).map((row, idx) => {
            const no = row.querySelector('.no');
            const rect = no.getBoundingClientRect();
            const cs = getComputedStyle(no);
            return {
                idx: idx + 1,
                text: no.textContent.trim(),
                width: rect.width,
                height: rect.height,
                offsetWidth: no.offsetWidth,
                offsetHeight: no.offsetHeight,
                fontSize: cs.fontSize,
                lineHeight: cs.lineHeight,
                alignSelf: cs.alignSelf,
                verticalAlign: cs.verticalAlign,
                padding: cs.padding
            };
        });
    }""")
    for n in nos:
        print(n)
    browser.close()

