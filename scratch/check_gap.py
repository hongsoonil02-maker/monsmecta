import os, sys
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto('file:///' + os.path.abspath('public/assets/labels/01_monsmecta_original_modern.html').replace(os.sep, '/'))
    res = page.evaluate("""() => {
        if (typeof setSize === 'function') setSize('30');
        const b = document.querySelector('.badge');
        const t = document.querySelector('.tag');
        const h = document.querySelector('.hero');
        const l = document.querySelector('.col-left');
        return {
            b_rect: b.getBoundingClientRect(),
            t_rect: t.getBoundingClientRect(),
            h_rect: h.getBoundingClientRect(),
            l_style: window.getComputedStyle(l).justifyContent
        };
    }""")
    print(res)
    browser.close()

