import os, sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1400, "height": 900})
    path = os.path.abspath("public/assets/labels/01_monsmecta_original_modern.html")
    page.goto(f"file:///{path.replace(os.sep, '/')}")
    page.evaluate("if (typeof setSize === 'function') setSize('30'); else document.body.className = 'size-30';")
    page.wait_for_timeout(50)
    
    # Try inserting the sub-note into row 1 of ing-body-30
    page.evaluate("""() => {
        const row1 = document.querySelector('.ing-body-30 .row:nth-child(1) .rb');
        if (row1) {
            const rn = document.createElement('div');
            rn.className = 'rn-30';
            rn.innerHTML = '· 특허균주 Bacillus subtilis MORI (Patent No. 201180042602.8)';
            row1.appendChild(rn);
        }
    }""")
    
    # Add candidate styles for .rn-30
    test_css = """
    body.size-30 .rn-30 {
        display: block !important;
        font-size: 0.880mm;
        font-weight: 800;
        color: #06402f;
        line-height: 1.15;
        letter-spacing: -0.04em;
        white-space: nowrap;
        margin-top: 0.100mm;
        -webkit-text-stroke: 0.02mm currentColor;
    }
    """
    page.add_style_tag(content=test_css)
    page.wait_for_timeout(50)
    
    info = page.evaluate("""() => {
        const l = document.querySelector('.col-left');
        const rn = document.querySelector('.rn-30');
        return {
            sh: l.scrollHeight,
            ch: l.clientHeight,
            diff: l.scrollHeight - l.clientHeight,
            rnW: rn ? rn.offsetWidth : 0,
            rnScrollW: rn ? rn.scrollWidth : 0,
            rnH: rn ? rn.offsetHeight : 0
        };
    }""")
    print("Measurement with patent note in 30ml:", info)
    
    # Take screenshot of col-left and sticker
    page.query_selector(".col-left").screenshot(path="scratch/test_30ml_patent_front.png")
    page.query_selector(".sticker").screenshot(path="scratch/test_30ml_patent_full.png")
    browser.close()

