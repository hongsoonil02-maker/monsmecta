import os, sys, pathlib
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

html_path = pathlib.Path("public/assets/labels/01_monsmecta_original_youth.html").resolve()

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 1200}, device_scale_factor=3)
    page.goto(f"{html_path.as_uri()}?size=100")
    page.wait_for_timeout(300)
    
    # Test different indent values
    for indent_val in ["1.700mm", "1.750mm", "1.800mm", "6.5px", "7px", "1.1em", "1.15em", "1.2em"]:
        page.add_style_tag(content=f"""
        body.size-100 .warn-b > div {{
            padding-left: {indent_val} !important;
            text-indent: -{indent_val} !important;
        }}
        """)
        page.wait_for_timeout(100)
        
        info = page.evaluate("""() => {
            const item3 = document.querySelector('.warn-b > div:nth-child(3)');
            const text = item3.textContent;
            
            // Temporary span wrapper to check wrapping lines
            const range = document.createRange();
            const textNode = item3.firstChild;
            
            // Let's get the client rects of text
            // Or wrap characters
            const clone = item3.cloneNode(true);
            clone.style.position = 'absolute';
            clone.style.visibility = 'hidden';
            document.body.appendChild(clone);
            
            // Character wrapping
            const chars = text.split('');
            clone.innerHTML = chars.map(c => `<span>${c}</span>`).join('');
            const spans = Array.from(clone.querySelectorAll('span'));
            
            const span3 = spans[0];
            const spanJe = spans[3]; // '제'
            
            let line1Last = null;
            let line2First = null;
            for (let i = 1; i < spans.length; i++) {
                if (spans[i].offsetTop > spans[0].offsetTop + 2) {
                    line2First = spans[i];
                    line1Last = spans[i-1];
                    break;
                }
            }
            
            const res = {
                je_left: spanJe.getBoundingClientRect().left,
                line2_char: line2First ? line2First.textContent : 'none',
                line2_left: line2First ? line2First.getBoundingClientRect().left : 0,
                line1_last_char: line1Last ? line1Last.textContent : 'none',
                total_height: item3.getBoundingClientRect().height,
                warn_diff: document.querySelector('.col-right').scrollHeight - document.querySelector('.col-right').clientHeight
            };
            clone.remove();
            return res;
        }""")
        diff = round(info['je_left'] - info['line2_left'], 2)
        print(f"Indent {indent_val:8s} -> Je_left: {info['je_left']:.2f}, Line2 ('{info['line2_char']}'): {info['line2_left']:.2f}, Diff: {diff:+.2f}px, Line1 end: '{info['line1_last_char']}', ColRight diff: {info['warn_diff']}")
        
    page.close()
    browser.close()

