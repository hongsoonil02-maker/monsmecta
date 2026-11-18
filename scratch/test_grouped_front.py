import os, sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

test_html_patch = """
() => {
    // 1. Wrap .badge and .hero into .front-head
    const colLeft = document.querySelector('.col-left');
    const badge = document.querySelector('.badge');
    const hero = document.querySelector('.hero');
    if (badge && hero && !document.querySelector('.front-head')) {
        const head = document.createElement('div');
        head.className = 'front-head';
        colLeft.insertBefore(head, badge);
        head.appendChild(badge);
        head.appendChild(hero);
    }
    
    // 2. Add patent note to row 1 of ing-body-30 if not present
    const row1Rb = document.querySelector('.ing-body-30 .row:nth-child(1) .rb');
    if (row1Rb && !row1Rb.querySelector('.rn-30')) {
        const rn = document.createElement('div');
        rn.className = 'rn-30';
        rn.innerHTML = '· 특허균주 Bacillus subtilis MORI (Patent No. 201180042602.8)';
        row1Rb.appendChild(rn);
    }
}
"""

test_css_patch = """
/* FRONT HEAD GROUP */
.front-head {
    display: flex;
    flex-direction: column;
    align-items: center;
}

body.size-30 .front-head {
    gap: 0.350mm; /* Tight gap between badge and subtitle */
}
body.size-30 .tag {
    margin-bottom: 0.200mm !important;
}

body.size-30 .rn-30 {
    display: block !important;
    font-size: 0.900mm;
    font-weight: 900 !important;
    color: #06402f;
    line-height: 1.15;
    letter-spacing: -0.04em;
    white-space: nowrap;
    margin-top: 0.120mm;
    -webkit-text-stroke: 0.03mm currentColor;
}

body.size-100 .front-head {
    gap: 0.800mm;
}
"""

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1400, "height": 900})
    path = os.path.abspath("public/assets/labels/01_monsmecta_original_modern.html")
    page.goto(f"file:///{path.replace(os.sep, '/')}")
    page.evaluate("if (typeof setSize === 'function') setSize('30'); else document.body.className = 'size-30';")
    page.evaluate(test_html_patch)
    page.add_style_tag(content=test_css_patch)
    page.wait_for_timeout(50)
    
    info = page.evaluate("""() => {
        const l = document.querySelector('.col-left');
        const badge = document.querySelector('.badge');
        const tag = document.querySelector('.tag');
        const badgeRect = badge.getBoundingClientRect();
        const tagRect = tag.getBoundingClientRect();
        const gap = tagRect.top - badgeRect.bottom;
        return {
            sh: l.scrollHeight,
            ch: l.clientHeight,
            diff: l.scrollHeight - l.clientHeight,
            gapPx: gap,
            badgeH: badge.offsetHeight,
            heroH: document.querySelector('.hero').offsetHeight,
            fxH: document.querySelector('.fx').offsetHeight,
            ingH: document.querySelector('.ing').offsetHeight,
            packH: document.querySelector('.pack').offsetHeight
        };
    }""")
    print("30ml with grouped front-head and patent note:", info)
    
    page.query_selector(".col-left").screenshot(path="scratch/test_grouped_30ml_front.png")
    page.query_selector(".sticker").screenshot(path="scratch/test_grouped_30ml_full.png")
    browser.close()

