import os, sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

# Python simulation script to test both changes on real files
patch_js = """
() => {
    // 1. Group .badge and .hero into .front-head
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
    
    // 2. In 01_monsmecta_original, ensure patent note is in row 1 of ing-body-30
    const row1Rb = document.querySelector('.ing-body-30 .row:nth-child(1) .rb');
    if (row1Rb && !row1Rb.querySelector('.rn')) {
        const rn = document.createElement('div');
        rn.className = 'rn';
        rn.innerHTML = '· 특허균주 Bacillus subtilis MORI (Patent No. 201180042602.8)';
        row1Rb.appendChild(rn);
    }
}
"""

patch_css = """
.front-head { display: flex; flex-direction: column; align-items: center; width: 100%; }
body.size-30 .front-head { gap: 0.250mm; }
body.size-30 .tag { margin-bottom: 0.200mm !important; }

body.size-30 .rn {
    display: block !important;
    font-size: 0.880mm;
    font-weight: 900 !important;
    color: currentColor;
    line-height: 1.15;
    letter-spacing: -0.04em;
    white-space: nowrap;
    margin-top: 0.080mm;
    -webkit-text-stroke: 0.025mm currentColor;
}

body.size-100 .front-head { gap: 0.650mm; }
"""

html_files = [
    f"public/assets/labels/{i:02d}_{name}_modern.html"
    for i, name in [
        (1, "monsmecta_original"),
        (2, "monsmecta_hepamax"),
        (3, "monsmecta_renal"),
        (4, "monsmecta_cancercare"),
        (5, "monsmecta_coldzero"),
        (6, "monsmecta_skincare"),
        (7, "monsmecta_heartcare"),
        (8, "monsmecta_jointcare"),
        (9, "monsmecta_powerase"),
        (10, "monsmecta_probiotics"),
        (11, "monsmecta_vitaplus"),
    ]
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1400, "height": 900})
    
    print("=== TESTING 30ML LABELS WITH FRONT-HEAD & PATENT NOTE ===")
    all_30_ok = True
    for path in html_files:
        full_path = os.path.abspath(path)
        page.goto(f"file:///{full_path.replace(os.sep, '/')}")
        page.evaluate("if (typeof setSize === 'function') setSize('30'); else document.body.className = 'size-30';")
        page.evaluate(patch_js)
        page.add_style_tag(content=patch_css)
        page.wait_for_timeout(30)
        
        info = page.evaluate("""() => {
            const l = document.querySelector('.col-left');
            const r = document.querySelector('.col-right');
            const badge = document.querySelector('.badge');
            const tag = document.querySelector('.tag');
            const gap = tag.getBoundingClientRect().top - badge.getBoundingClientRect().bottom;
            return {
                lDiff: l ? l.scrollHeight - l.clientHeight : 0,
                rDiff: r ? r.scrollHeight - r.clientHeight : 0,
                lSh: l ? l.scrollHeight : 0,
                lCh: l ? l.clientHeight : 0,
                gapPx: gap
            };
        }""")
        fname = os.path.basename(path)
        ok = (info['lDiff'] <= 0 and info['rDiff'] <= 0)
        if not ok: all_30_ok = False
        print(f"[{'PASS' if ok else 'FAIL'}] {fname:<35} | front diff={info['lDiff']:+2d} | gap={info['gapPx']:.1f}px")

    print(f"\n30ML ALL PASS: {all_30_ok}")

    print("\n=== TESTING 100ML LABELS WITH FRONT-HEAD ===")
    all_100_ok = True
    for path in html_files:
        full_path = os.path.abspath(path)
        page.goto(f"file:///{full_path.replace(os.sep, '/')}")
        page.evaluate("if (typeof setSize === 'function') setSize('100'); else document.body.className = 'size-100';")
        page.evaluate(patch_js)
        page.add_style_tag(content=patch_css)
        page.wait_for_timeout(30)
        
        info = page.evaluate("""() => {
            const l = document.querySelector('.col-left');
            const r = document.querySelector('.col-right');
            return {
                lDiff: l ? l.scrollHeight - l.clientHeight : 0,
                rDiff: r ? r.scrollHeight - r.clientHeight : 0,
                lSh: l ? l.scrollHeight : 0,
                lCh: l ? l.clientHeight : 0
            };
        }""")
        fname = os.path.basename(path)
        ok = (info['lDiff'] <= 0 and info['rDiff'] <= 0)
        if not ok: all_100_ok = False
        print(f"[{'PASS' if ok else 'FAIL'}] {fname:<35} | front diff={info['lDiff']:+2d}")

    print(f"\n100ML ALL PASS: {all_100_ok}")

    # Capture screenshots of p01, p02, p03 in 30ml
    for p_file, tag in [
        ("public/assets/labels/01_monsmecta_original_modern.html", "01_original"),
        ("public/assets/labels/02_monsmecta_hepamax_modern.html", "02_hepamax"),
        ("public/assets/labels/03_monsmecta_renal_modern.html", "03_renal")
    ]:
        full_path = os.path.abspath(p_file)
        page.goto(f"file:///{full_path.replace(os.sep, '/')}")
        page.evaluate("if (typeof setSize === 'function') setSize('30'); else document.body.className = 'size-30';")
        page.evaluate(patch_js)
        page.add_style_tag(content=patch_css)
        page.wait_for_timeout(40)
        page.query_selector(".col-left").screenshot(path=f"scratch/final_{tag}_30ml_front.png")
        page.query_selector(".sticker").screenshot(path=f"scratch/final_{tag}_30ml_full.png")

    browser.close()

