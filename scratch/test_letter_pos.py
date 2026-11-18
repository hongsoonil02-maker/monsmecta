import os, sys, pathlib
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

html_path = pathlib.Path("public/assets/labels/01_monsmecta_original_youth.html").resolve()

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 1200}, device_scale_factor=3)
    page.goto(f"{html_path.as_uri()}?size=100")
    page.wait_for_timeout(300)
    
    res = page.evaluate("""() => {
        const item3 = document.querySelector('.warn-b > div:nth-child(3)');
        
        // Wrap each character or word in span to find exact positions
        const text = item3.textContent;
        item3.innerHTML = '';
        for (let char of text) {
            const span = document.createElement('span');
            span.textContent = char;
            item3.appendChild(span);
        }
        
        const spans = Array.from(item3.querySelectorAll('span'));
        const span3 = spans[0]; // '3'
        const spanJe = spans[3]; // '제' (3, ), ' ', 제)
        // Find where line 2 starts
        let line2First = null;
        for (let i = 4; i < spans.length; i++) {
            if (spans[i].offsetTop > spans[0].offsetTop + 2) {
                line2First = spans[i];
                break;
            }
        }
        
        return {
            char3_left: span3.offsetLeft,
            charJe_left: spanJe.offsetLeft,
            charJe_char: spanJe.textContent,
            line2_char: line2First ? line2First.textContent : 'none',
            line2_left: line2First ? line2First.offsetLeft : 0,
            diff_to_je: line2First ? spanJe.offsetLeft - line2First.offsetLeft : 0
        };
    }""")
    print("Positions without indent:", res)
    page.close()
    browser.close()

