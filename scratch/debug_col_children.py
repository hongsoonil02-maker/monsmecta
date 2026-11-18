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
        const l = document.querySelector('.col-left');
        return {
            b_box: { top: b.offsetTop, h: b.offsetHeight },
            h_box: { top: h.offsetTop, h: h.offsetHeight },
            t_box: { top: t.offsetTop, h: t.offsetHeight },
            l_children: Array.from(l.children).map(c => ({
                tag: c.tagName,
                cls: c.className,
                top: c.offsetTop,
                h: c.offsetHeight
            }))
        };
    }""")
    print(res)
    browser.close()

