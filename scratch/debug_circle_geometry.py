import pathlib
from playwright.sync_api import sync_playwright

uri = pathlib.Path("public/assets/labels/01_monsmecta_original_youth.html").resolve().as_uri()

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 1200})
    page.goto(f"{uri}?size=30")
    page.wait_for_timeout(400)
    
    # Check current row heights and no heights
    info = page.evaluate("""() => {
        const rows = document.querySelectorAll('.ing-body-30 .row');
        return Array.from(rows).map((row, i) => {
            const no = row.querySelector('.no');
            const noRect = no.getBoundingClientRect();
            const rowRect = row.getBoundingClientRect();
            return {
                row: i + 1,
                rowH: rowRect.height,
                noW: noRect.width,
                noH: noRect.height,
                noTop: noRect.top - rowRect.top
            };
        });
    }""")
    print("Current layout:")
    for row in info:
        print(row)
    browser.close()

