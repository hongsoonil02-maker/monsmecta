import os, sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

# Candidate CSS overrides to test
css_100_candidate = """
body.size-100 .badge { gap: 1.100mm; padding: 0.850mm 2.800mm; }
body.size-100 .badge .t { font-size: 1.820mm; font-weight: 900; letter-spacing: .04em; }
body.size-100 .badge svg { width: 2.200mm; height: 2.200mm; }

body.size-100 .tag { font-size: 1.880mm; font-weight: 900; padding: 0.650mm 2.400mm; line-height: 1.15; margin-bottom: 0.900mm; }
body.size-100 .hero-row { gap: 1.100mm; }
body.size-100 .pet { width: 8.200mm; height: 8.200mm; flex: 0 0 8.200mm; }

body.size-100 .title-orig { font-size: 8.600mm; margin-bottom: 0.450mm; font-weight: 900; }
body.size-100 .title-orig sup.tm { font-size: 3.800mm; }
body.size-100 .sub-orig { font-size: 2.200mm; font-weight: 900; padding: 0.500mm 2.000mm 0.500mm calc(2.000mm + .15em); }

body.size-100 .brand-sub-main { font-size: 5.800mm; margin-bottom: 0.250mm; font-weight: 900; }
body.size-100 .brand-sub-name { font-size: 4.600mm; margin-bottom: 0.350mm; font-weight: 900; }
body.size-100 .brand-sub-en { font-size: 1.650mm; font-weight: 800; padding: 0.350mm 1.800mm; }

body.size-100 .fx { margin-top: 1.200mm; }
body.size-100 .fx-tab { top: -1.800mm; left: 2.200mm; font-size: 1.750mm; font-weight: 900; padding: 0.500mm 2.000mm; line-height: 1.1; }
body.size-100 .fx-card { padding: 2.200mm 1.800mm 1.500mm; gap: 0.950mm; border-radius: 2.600mm; }
body.size-100 .fx-item { gap: 1.100mm; font-size: 1.880mm; font-weight: 900; line-height: 1.22; }
body.size-100 .chk { width: 2.300mm; height: 2.300mm; font-size: 1.400mm; flex: 0 0 2.300mm; }

body.size-100 .ing { padding: 1.200mm 1.600mm 1.100mm; border-radius: 2.600mm; }
body.size-100 .ing-h { padding-bottom: 0.500mm; margin-bottom: 0.600mm; }
body.size-100 .ing-h .ti { font-size: 1.820mm; font-weight: 900; }
body.size-100 .ing-h .ref { font-size: 1.420mm; font-weight: 900; padding: 0.350mm 1.400mm; }
body.size-100 .row { gap: 0.900mm; margin-bottom: 0.450mm; }
body.size-100 .no { width: 2.000mm; height: 2.000mm; font-size: 1.350mm; font-weight: 900; flex: 0 0 2.000mm; }
body.size-100 .rm-name { font-size: 1.650mm; font-weight: 800; }
body.size-100 .rm-val { font-size: 1.680mm; font-weight: 900; }
body.size-100 .rn { font-size: 1.250mm; font-weight: 700; line-height: 1.20; padding-left: 0.200mm; }

body.size-100 .pack { padding: 0.900mm 3.200mm; font-size: 2.200mm; font-weight: 900; gap: 1.000mm; margin-bottom: 0.400mm; }
body.size-100 .pack::before { width: 2.500mm; height: 2.500mm; }
"""

css_30_candidate = """
body.size-30 .col-left { top: 0.900mm; bottom: 0.900mm; }
body.size-30 .badge { gap: 0.600mm; padding: 0.400mm 1.600mm; }
body.size-30 .badge .t { font-size: 1.300mm; font-weight: 900; letter-spacing: .03em; }
body.size-30 .badge svg { width: 1.600mm; height: 1.600mm; }

body.size-30 .tag { font-size: 1.320mm; font-weight: 900; padding: 0.300mm 1.400mm; line-height: 1.1; margin-bottom: 0.300mm; }
body.size-30 .hero-row { gap: 0.700mm; }
body.size-30 .pet { width: 5.100mm; height: 5.100mm; flex: 0 0 5.100mm; }

body.size-30 .title-orig { font-size: 6.000mm; margin-bottom: 0.200mm; font-weight: 900; }
body.size-30 .title-orig sup.tm { font-size: 2.400mm; }
body.size-30 .sub-orig { font-size: 1.500mm; font-weight: 900; padding: 0.250mm 1.100mm 0.250mm calc(1.100mm + .12em); }

body.size-30 .brand-sub-main { font-size: 4.100mm; font-weight: 900; }
body.size-30 .brand-sub-name { font-size: 3.150mm; margin-top: 0.100mm; font-weight: 900; }
body.size-30 .brand-sub-en { font-size: 1.150mm; font-weight: 800; padding: 0.180mm 0.900mm; margin-top: 0.120mm; }

body.size-30 .fx { margin-top: 0.400mm; }
body.size-30 .fx-tab { top: -1.200mm; left: 1.400mm; font-size: 1.180mm; font-weight: 900; padding: 0.250mm 1.100mm; }
body.size-30 .fx-card { padding: 1.150mm 1.000mm 0.700mm; gap: 0.300mm; border-radius: 1.600mm; }
body.size-30 .fx-item { gap: 0.650mm; font-size: 1.320mm; font-weight: 900; line-height: 1.12; }
body.size-30 .chk { width: 1.500mm; height: 1.500mm; font-size: 0.950mm; flex: 0 0 1.500mm; }

body.size-30 .ing { padding: 0.500mm 0.800mm 0.400mm; border-radius: 1.600mm; }
body.size-30 .ing-h { padding-bottom: 0.200mm; margin-bottom: 0.200mm; }
body.size-30 .ing-h .ti { font-size: 1.220mm; font-weight: 900; }
body.size-30 .ing-h .ref { font-size: 0.950mm; font-weight: 900; padding: 0.150mm 0.700mm; }
body.size-30 .row { gap: 0.500mm; margin-bottom: 0.120mm; line-height: 1.10; }
body.size-30 .no { width: 1.250mm; height: 1.250mm; font-size: 0.850mm; font-weight: 900; flex: 0 0 1.250mm; }
body.size-30 .rm-name { font-size: 1.050mm; font-weight: 800; letter-spacing: -0.035em; }
body.size-30 .rm-val { font-size: 1.080mm; font-weight: 900; letter-spacing: -0.02em; }
body.size-30 .rn { display: none; }

body.size-30 .pack { padding: 0.450mm 2.000mm; font-size: 1.480mm; font-weight: 900; gap: 0.600mm; margin-bottom: 0.100mm; }
body.size-30 .pack::before { width: 1.700mm; height: 1.700mm; }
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
    
    print("=== TESTING 100ML CANDIDATE CSS ===")
    all_100_ok = True
    for path in html_files:
        full_path = os.path.abspath(path)
        page.goto(f"file:///{full_path.replace(os.sep, '/')}")
        page.evaluate("document.body.className = 'size-100'")
        page.add_style_tag(content=css_100_candidate)
        page.wait_for_timeout(30)
        
        info = page.evaluate("""() => {
            const el = document.querySelector('.col-left');
            return {
                sh: el.scrollHeight,
                ch: el.clientHeight,
                diff: el.scrollHeight - el.clientHeight,
                badgeH: document.querySelector('.badge').offsetHeight,
                heroH: document.querySelector('.hero').offsetHeight,
                fxH: document.querySelector('.fx').offsetHeight,
                ingH: document.querySelector('.ing').offsetHeight,
                packH: document.querySelector('.pack').offsetHeight
            };
        }""")
        fname = os.path.basename(path)
        diff = info['diff']
        ok = (diff <= 0)
        if not ok: all_100_ok = False
        print(f"[{fname} 100ml] diff={diff} (sh={info['sh']} ch={info['ch']}) | sum={info['badgeH']+info['heroH']+info['fxH']+info['ingH']+info['packH']} {'PASS' if ok else 'FAIL'}")

    print("100ML ALL PASS?", all_100_ok)

    print("\n=== TESTING 30ML CANDIDATE CSS ===")
    all_30_ok = True
    for path in html_files:
        full_path = os.path.abspath(path)
        page.goto(f"file:///{full_path.replace(os.sep, '/')}")
        page.evaluate("""() => {
            if (typeof setVolume === 'function') {
                setVolume('30');
            } else {
                document.body.className = 'size-30';
                document.querySelectorAll('.fx-card-100').forEach(e => e.style.display = 'none');
                document.querySelectorAll('.fx-card-30').forEach(e => e.style.display = 'flex');
                document.querySelectorAll('.ing-body-100').forEach(e => e.style.display = 'none');
                document.querySelectorAll('.ing-body-30').forEach(e => e.style.display = 'block');
                const p = document.getElementById('pack-vol'); if (p) p.innerText = '30ml';
                const iv = document.getElementById('ing-vol-tag'); if (iv) iv.innerText = '30ml 정품 규격';
            }
        }""")
        page.add_style_tag(content=css_30_candidate)
        page.wait_for_timeout(30)
        
        info = page.evaluate("""() => {
            const el = document.querySelector('.col-left');
            return {
                sh: el.scrollHeight,
                ch: el.clientHeight,
                diff: el.scrollHeight - el.clientHeight,
                badgeH: document.querySelector('.badge').offsetHeight,
                heroH: document.querySelector('.hero').offsetHeight,
                fxH: document.querySelector('.fx').offsetHeight,
                ingH: document.querySelector('.ing').offsetHeight,
                packH: document.querySelector('.pack').offsetHeight
            };
        }""")
        fname = os.path.basename(path)
        diff = info['diff']
        ok = (diff <= 0)
        if not ok: all_30_ok = False
        print(f"[{fname} 30ml] diff={diff} (sh={info['sh']} ch={info['ch']}) | sum={info['badgeH']+info['heroH']+info['fxH']+info['ingH']+info['packH']} {'PASS' if ok else 'FAIL'}")

    print("30ML ALL PASS?", all_30_ok)

    # Take screenshot of p01, p02 in 100ml and 30ml
    for p_id in ["01_monsmecta_original_modern.html", "02_monsmecta_hepamax_modern.html"]:
        full_path = os.path.abspath(f"public/assets/labels/{p_id}")
        page.goto(f"file:///{full_path.replace(os.sep, '/')}")
        page.evaluate("document.body.className = 'size-100'")
        page.add_style_tag(content=css_100_candidate)
        page.wait_for_timeout(50)
        sticker = page.query_selector(".sticker")
        sticker.screenshot(path=f"scratch/test_{p_id[:2]}_100ml.png")
        
        # 30ml
        page.evaluate("""() => {
            if (typeof setVolume === 'function') {
                setVolume('30');
            } else {
                document.body.className = 'size-30';
                document.querySelectorAll('.fx-card-100').forEach(e => e.style.display = 'none');
                document.querySelectorAll('.fx-card-30').forEach(e => e.style.display = 'flex');
                document.querySelectorAll('.ing-body-100').forEach(e => e.style.display = 'none');
                document.querySelectorAll('.ing-body-30').forEach(e => e.style.display = 'block');
                const p = document.getElementById('pack-vol'); if (p) p.innerText = '30ml';
                const iv = document.getElementById('ing-vol-tag'); if (iv) iv.innerText = '30ml 정품 규격';
            }
        }""")
        page.add_style_tag(content=css_30_candidate)
        page.wait_for_timeout(50)
        sticker = page.query_selector(".sticker")
        sticker.screenshot(path=f"scratch/test_{p_id[:2]}_30ml.png")

    browser.close()
    print("Done testing!")

