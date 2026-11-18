import os, sys, pathlib
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

html_path = pathlib.Path("public/assets/labels/01_monsmecta_original_youth.html").resolve()

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 1200}, device_scale_factor=3)
    page.goto(f"{html_path.as_uri()}?size=100")
    page.wait_for_timeout(300)
    
    # Measure width of '3) '
    metrics = page.evaluate("""() => {
        const warnEl = document.querySelector('.warn-b > div:nth-child(3)');
        const s = document.createElement('span');
        s.style.font = window.getComputedStyle(warnEl).font;
        s.style.visibility = 'hidden';
        s.style.position = 'absolute';
        s.textContent = '3) ';
        document.body.appendChild(s);
        const w = s.getBoundingClientRect().width;
        s.remove();
        return {
            numWidthPx: w,
            warnWidth: warnEl.getBoundingClientRect().width,
            fontSize: window.getComputedStyle(warnEl).fontSize
        };
    }""")
    print("Metrics:", metrics)
    page.close()
    browser.close()

