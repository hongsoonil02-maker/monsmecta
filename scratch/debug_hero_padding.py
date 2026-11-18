import os, sys
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto('file:///' + os.path.abspath('public/assets/labels/01_monsmecta_original_modern.html').replace(os.sep, '/'))
    page.evaluate("if (typeof setSize === 'function') setSize('30'); else document.body.className = 'size-30';")
    res = page.evaluate("""() => {
        const h = document.querySelector('.hero');
        const t = document.querySelector('.tag');
        const csH = window.getComputedStyle(h);
        const csT = window.getComputedStyle(t);
        return {
            h_padding: csH.padding,
            h_margin: csH.margin,
            h_display: csH.display,
            t_margin: csT.margin,
            t_padding: csT.padding,
            t_display: csT.display,
            t_lineHeight: csT.lineHeight
        };
    }""")
    print(res)
    browser.close()

