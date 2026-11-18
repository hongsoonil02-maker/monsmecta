import os, sys, pathlib
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

test_css = """
body.size-100 .warn-b > div {
    margin: 0 !important;
    padding: 0 !important;
    padding-left: 1.880mm !important;
    text-indent: -1.880mm !important;
}
"""

all_11_files = [
    f"public/assets/labels/{i:02d}_monsmecta_{name}_youth.html" for i, name in [
        (1, "original"), (2, "hepamax"), (3, "renal"), (4, "cancercare"),
        (5, "coldzero"), (6, "skincare"), (7, "heartcare"), (8, "jointcare"),
        (9, "powerase"), (10, "probiotics"), (11, "vitaplus")
    ]
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    for f in all_11_files:
        path = pathlib.Path(f).resolve()
        page = browser.new_page(viewport={"width": 1280, "height": 1200})
        page.goto(f"{path.as_uri()}?size=100")
        page.add_style_tag(content=test_css)
        page.wait_for_timeout(100)
        
        diff = page.evaluate("""() => {
            const r = document.querySelector('.col-right');
            return r.scrollHeight - r.clientHeight;
        }""")
        print(f"{path.name} 100ml diff: {diff:+d}")
        page.close()
    browser.close()

