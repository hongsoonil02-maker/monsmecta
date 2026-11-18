import os, sys
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto('file:///' + os.path.abspath('public/assets/labels/01_monsmecta_original_modern.html').replace(os.sep, '/'))
    page.evaluate("if (typeof setSize === 'function') setSize('30'); else document.body.className = 'size-30';")
    res = page.evaluate("""() => {
        const b = document.querySelector('.badge');
        const h = document.querySelector('.hero');
        const t = document.querySelector('.tag');
        const rB = b.getBoundingClientRect();
        const rH = h.getBoundingClientRect();
        const rT = t.getBoundingClientRect();
        return {
            rB: { top: rB.top, bottom: rB.bottom, height: rB.height },
            rH: { top: rH.top, bottom: rH.bottom, height: rH.height },
            rT: { top: rT.top, bottom: rT.bottom, height: rT.height },
            diff_B_H: rH.top - rB.bottom,
            diff_B_T: rT.top - rB.bottom
        };
    }""")
    print(res)
    browser.close()

