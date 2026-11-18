import os, sys
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto('file:///' + os.path.abspath('public/assets/labels/01_monsmecta_original_modern.html').replace(os.sep, '/'))
    page.evaluate("if (typeof setSize === 'function') setSize('30'); else document.body.className = 'size-30';")
    
    before = page.evaluate("""() => {
        const b = document.querySelector('.badge').getBoundingClientRect();
        const t = document.querySelector('.tag').getBoundingClientRect();
        return t.top - b.bottom;
    }""")
    
    page.add_style_tag(content=".hero { display: flex !important; flex-direction: column !important; align-items: center !important; }")
    page.wait_for_timeout(30)
    
    after = page.evaluate("""() => {
        const b = document.querySelector('.badge').getBoundingClientRect();
        const t = document.querySelector('.tag').getBoundingClientRect();
        const l = document.querySelector('.col-left');
        return {
            gap: t.top - b.bottom,
            diff: l.scrollHeight - l.clientHeight,
            sh: l.scrollHeight,
            ch: l.clientHeight
        };
    }""")
    print("Gap before flex:", before)
    print("Gap after flex:", after)
    browser.close()

