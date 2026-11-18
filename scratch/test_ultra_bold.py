import os, sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

css_30_ultra_bold = """
/* 30ml ULTRA BOLD FRONT */
body.size-30 .badge { gap: 0.600mm; padding: 0.420mm 1.800mm; }
body.size-30 .badge .t { font-size: 1.350mm; font-weight: 900 !important; letter-spacing: .02em; -webkit-text-stroke: 0.035mm currentColor; }
body.size-30 .badge svg { width: 1.600mm; height: 1.600mm; }

body.size-30 .tag { font-size: 1.380mm; font-weight: 900 !important; padding: 0.320mm 1.500mm; line-height: 1.1; margin-bottom: 0.250mm; -webkit-text-stroke: 0.03mm currentColor; }
body.size-30 .hero-row { gap: 0.700mm; }
body.size-30 .pet { width: 5.200mm; height: 5.200mm; flex: 0 0 5.200mm; }

body.size-30 .title-orig { font-size: 6.100mm; margin-bottom: 0.180mm; font-weight: 900 !important; }
body.size-30 .title-orig sup.tm { font-size: 2.400mm; font-weight: 900 !important; }
body.size-30 .sub-orig { font-size: 1.550mm; font-weight: 900 !important; padding: 0.250mm 1.100mm 0.250mm calc(1.100mm + .12em); -webkit-text-stroke: 0.03mm currentColor; }

body.size-30 .brand-sub-main { font-size: 4.150mm; font-weight: 900 !important; }
body.size-30 .brand-sub-name { font-size: 3.200mm; margin-top: 0.100mm; font-weight: 900 !important; }
body.size-30 .brand-sub-en { font-size: 1.200mm; font-weight: 900 !important; padding: 0.200mm 1.000mm; margin-top: 0.120mm; -webkit-text-stroke: 0.03mm currentColor; }

body.size-30 .fx { margin-top: 0.400mm; }
body.size-30 .fx-tab { top: -1.250mm; left: 1.500mm; font-size: 1.220mm; font-weight: 900 !important; padding: 0.250mm 1.200mm; -webkit-text-stroke: 0.03mm currentColor; }
body.size-30 .fx-card { padding: 1.200mm 1.050mm 0.750mm; gap: 0.350mm; border-radius: 1.600mm; }
body.size-30 .fx-item { gap: 0.700mm; font-size: 1.380mm; font-weight: 900 !important; line-height: 1.15; -webkit-text-stroke: 0.035mm currentColor; }
body.size-30 .chk { width: 1.600mm; height: 1.600mm; font-size: 1.000mm; font-weight: 900 !important; flex: 0 0 1.600mm; }

body.size-30 .ing { padding: 0.550mm 0.850mm 0.450mm; border-radius: 1.600mm; }
body.size-30 .ing-h { padding-bottom: 0.200mm; margin-bottom: 0.220mm; }
body.size-30 .ing-h .ti { font-size: 1.280mm; font-weight: 900 !important; -webkit-text-stroke: 0.03mm currentColor; }
body.size-30 .ing-h .ref { font-size: 1.000mm; font-weight: 900 !important; padding: 0.180mm 0.850mm; -webkit-text-stroke: 0.025mm currentColor; }
body.size-30 .row { gap: 0.550mm; margin-bottom: 0.120mm; line-height: 1.12; }
body.size-30 .no { width: 1.350mm; height: 1.350mm; font-size: 0.920mm; font-weight: 900 !important; flex: 0 0 1.350mm; }
body.size-30 .rm-name { font-size: 1.150mm; font-weight: 900 !important; letter-spacing: -0.035em; -webkit-text-stroke: 0.035mm currentColor; }
body.size-30 .rm-val { font-size: 1.180mm; font-weight: 900 !important; letter-spacing: -0.02em; -webkit-text-stroke: 0.035mm currentColor; }
body.size-30 .rn { display: none; }

body.size-30 .pack { padding: 0.500mm 2.200mm; font-size: 1.550mm; font-weight: 900 !important; gap: 0.650mm; margin-bottom: 0.100mm; -webkit-text-stroke: 0.035mm currentColor; }
body.size-30 .pack::before { width: 1.800mm; height: 1.800mm; }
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
    
    print("=== TESTING ULTRA BOLD 30ML ON ALL 11 PRODUCTS ===")
    all_ok = True
    for path in html_files:
        full_path = os.path.abspath(path)
        page.goto(f"file:///{full_path.replace(os.sep, '/')}")
        page.evaluate("if (typeof setSize === 'function') setSize('30'); else document.body.className = 'size-30';")
        page.add_style_tag(content=css_30_ultra_bold)
        page.wait_for_timeout(30)
        
        res = page.evaluate("""() => {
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
        ok = (res['lDiff'] <= 0 and res['rDiff'] <= 0)
        if not ok: all_ok = False
        print(f"[{'PASS' if ok else 'FAIL'}] {fname:<35} | front diff={res['lDiff']} (sh={res['lSh']}, ch={res['lCh']})")

    print(f"ALL 11 PRODUCTS PASS: {all_ok}")

    # Capture comparison screenshots
    for p_file, tag in [
        ("public/assets/labels/01_monsmecta_original_modern.html", "01_original"),
        ("public/assets/labels/02_monsmecta_hepamax_modern.html", "02_hepamax"),
        ("public/assets/labels/03_monsmecta_renal_modern.html", "03_renal")
    ]:
        full_path = os.path.abspath(p_file)
        page.goto(f"file:///{full_path.replace(os.sep, '/')}")
        page.evaluate("if (typeof setSize === 'function') setSize('30'); else document.body.className = 'size-30';")
        page.add_style_tag(content=css_30_ultra_bold)
        page.wait_for_timeout(40)
        page.query_selector(".col-left").screenshot(path=f"scratch/ultra_bold_{tag}_front.png")
        page.query_selector(".sticker").screenshot(path=f"scratch/ultra_bold_{tag}_full.png")

    browser.close()
    print("Screenshots captured!")

