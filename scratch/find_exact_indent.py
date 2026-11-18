import os, sys, pathlib
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

html_path = pathlib.Path("public/assets/labels/01_monsmecta_original_youth.html").resolve()

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 1200}, device_scale_factor=4)
    page.goto(f"{html_path.as_uri()}?size=100")
    page.wait_for_timeout(200)
    
    for v in ['1.850mm', '1.870mm', '1.880mm', '1.890mm', '1.900mm']:
        page.add_style_tag(content=f"""
        body.size-100 .warn-b > div {{
            padding-left: {v} !important;
            text-indent: -{v} !important;
        }}
        """)
        page.wait_for_timeout(50)
        res = page.evaluate("""() => {
            const item3 = document.querySelector('.warn-b > div:nth-child(3)');
            const textNode = item3.firstChild;
            const r1 = document.createRange();
            r1.setStart(textNode, 3);
            r1.setEnd(textNode, 4);
            const idxJu = textNode.textContent.indexOf('주');
            const r2 = document.createRange();
            r2.setStart(textNode, idxJu);
            r2.setEnd(textNode, idxJu + 1);
            return {
                diff: (r1.getBoundingClientRect().left - r2.getBoundingClientRect().left).toFixed(2),
                colDiff: document.querySelector('.col-right').scrollHeight - document.querySelector('.col-right').clientHeight
            };
        }""")
        print(f"Value: {v} -> diff: {res['diff']}px, colDiff: {res['colDiff']}")
        
    page.close()
    browser.close()

