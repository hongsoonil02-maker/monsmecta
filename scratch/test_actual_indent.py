import os, sys, pathlib
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

html_path = pathlib.Path("public/assets/labels/01_monsmecta_original_youth.html").resolve()
out_dir = pathlib.Path(r"C:\Users\master\.gemini\antigravity\brain\cacb210e-6377-4186-9128-20025d75e8f6")

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 1200}, device_scale_factor=4)
    page.goto(f"{html_path.as_uri()}?size=100")
    page.wait_for_timeout(300)
    
    # Check with different CSS approaches
    test_css = """
    body.size-100 .warn-b > div {
        padding-left: 1.850mm !important;
        text-indent: -1.850mm !important;
    }
    """
    page.add_style_tag(content=test_css)
    page.wait_for_timeout(200)
    
    page.locator(".warn").screenshot(path=str(out_dir / "test_warn_indent_100ml.png"))
    
    lines_info = page.evaluate("""() => {
        const item3 = document.querySelector('.warn-b > div:nth-child(3)');
        const r = document.querySelector('.col-right');
        
        // Find line breaks using Range API
        const textNode = item3.firstChild;
        const text = textNode.textContent;
        
        let jePos = null;
        let line2FirstPos = null;
        let line2Char = '';
        
        for (let i = 0; i < text.length; i++) {
            const range = document.createRange();
            range.setStart(textNode, i);
            range.setEnd(textNode, i + 1);
            const rect = range.getBoundingClientRect();
            
            if (text[i] === '제' && !jePos) {
                jePos = rect;
            }
            if (jePos && rect.top > jePos.top + 2 && !line2FirstPos) {
                line2FirstPos = rect;
                line2Char = text[i];
            }
        }
        
        return {
            jeLeft: jePos ? jePos.left : 0,
            line2Char: line2Char,
            line2Left: line2FirstPos ? line2FirstPos.left : 0,
            diff: line2FirstPos && jePos ? jePos.left - line2FirstPos.left : 0,
            colRightDiff: r.scrollHeight - r.clientHeight
        };
    }""")
    print("Lines info:", lines_info)
    page.close()
    browser.close()

