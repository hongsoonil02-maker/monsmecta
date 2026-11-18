import os, sys, pathlib
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

test_js = """
() => {
    // 1. Update dosage
    document.querySelectorAll('.dose').forEach(d => {
        d.innerHTML = '<div class="dose-t">용법 및 용량: <span>1일 1~2ml / 체중 5kg</span> <span class="dose-opt">- 증상에 따라 조절 가능</span></div>';
    });
    
    // 2. Update meta date
    document.querySelectorAll('.meta').forEach(m => {
        m.innerHTML = m.innerHTML.replace('별도표기', '2026.10.20');
    });
}
"""

test_css = """
/* 1. Circle & Row fixes */
.row {
    display: flex !important;
    align-items: flex-start !important;
}
body.size-30 .row {
    gap: 0.550mm !important;
    margin-bottom: 0.120mm !important;
}
body.size-30 .no {
    font-family: 'Outfit', sans-serif !important;
    width: 1.550mm !important;
    height: 1.550mm !important;
    min-width: 1.550mm !important;
    min-height: 1.550mm !important;
    flex: 0 0 1.550mm !important;
    border-radius: 50% !important;
    font-size: 0.950mm !important;
    font-weight: 900 !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    text-align: center !important;
    line-height: 1 !important;
    margin-top: 0.080mm !important;
}

body.size-100 .row {
    gap: 1.000mm !important;
    margin-bottom: 0.550mm !important;
}
body.size-100 .no {
    font-family: 'Outfit', sans-serif !important;
    width: 2.200mm !important;
    height: 2.200mm !important;
    min-width: 2.200mm !important;
    min-height: 2.200mm !important;
    flex: 0 0 2.200mm !important;
    border-radius: 50% !important;
    font-size: 1.400mm !important;
    font-weight: 900 !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    text-align: center !important;
    line-height: 1 !important;
    margin-top: 0.150mm !important;
}

/* 2. Dosage styling */
body.size-30 .dose {
    padding: 0.250mm 0.600mm !important;
    border-radius: 0.800mm !important;
    border-left: 0.600mm solid #3b82f6 !important;
}
body.size-30 .dose-t {
    font-size: 1.300mm !important;
    font-weight: 900 !important;
    display: flex !important;
    align-items: baseline !important;
    gap: 0.500mm !important;
    white-space: nowrap !important;
}
body.size-30 .dose-t span:first-child {
    font-size: 1.380mm !important;
    font-weight: 900 !important;
}
body.size-30 .dose-opt {
    font-size: 1.050mm !important;
    font-weight: 700 !important;
    color: #4b5563 !important;
}

body.size-100 .dose {
    padding: 0.450mm 0.900mm !important;
    border-radius: 1.200mm !important;
    border-left: 0.800mm solid #3b82f6 !important;
}
body.size-100 .dose-t {
    font-size: 1.950mm !important;
    font-weight: 900 !important;
    display: flex !important;
    align-items: baseline !important;
    gap: 0.800mm !important;
    white-space: nowrap !important;
}
body.size-100 .dose-t span:first-child {
    font-size: 2.100mm !important;
    font-weight: 900 !important;
}
body.size-100 .dose-opt {
    font-size: 1.550mm !important;
    font-weight: 700 !important;
    color: #4b5563 !important;
}

/* 3. Warning box uniform spacing */
body.size-30 .warn {
    padding: 0.300mm 0.600mm 0.350mm !important;
    border-radius: 0.800mm !important;
    border: 0.200mm solid #fecdd3 !important;
}
body.size-30 .warn-t {
    font-size: 1.210mm !important;
    font-weight: 900 !important;
    margin-bottom: 0.300mm !important;
}
body.size-30 .warn-b {
    display: flex !important;
    flex-direction: column !important;
    gap: 0.250mm !important;
    font-size: 1.060mm !important;
    line-height: 1.15 !important;
    font-weight: 700 !important;
    color: #334155 !important;
}
body.size-30 .warn-b > div {
    margin: 0 !important;
    padding: 0 !important;
}

body.size-100 .warn {
    padding: 0.600mm 1.000mm 0.700mm !important;
    border-radius: 1.200mm !important;
    border: 0.300mm solid #fecdd3 !important;
}
body.size-100 .warn-t {
    font-size: 1.900mm !important;
    font-weight: 900 !important;
    margin-bottom: 0.450mm !important;
}
body.size-100 .warn-b {
    display: flex !important;
    flex-direction: column !important;
    gap: 0.400mm !important;
    font-size: 1.600mm !important;
    line-height: 1.25 !important;
    font-weight: 700 !important;
    color: #334155 !important;
}
body.size-100 .warn-b > div {
    margin: 0 !important;
    padding: 0 !important;
}

/* 4. Balanced distribution of freed space in col-right */
body.size-30 .lg-head {
    padding: 0.450mm 0.700mm !important;
    gap: 0.150mm !important;
}
body.size-30 .lg-body {
    gap: 0.120mm !important;
}
body.size-30 .ir {
    padding-bottom: 0.080mm !important;
}
body.size-30 .meta {
    padding-top: 0.150mm !important;
    font-size: 1.100mm !important;
}
body.size-30 .lg-foot {
    padding-top: 0.350mm !important;
}
"""

targets = [
    ("public/assets/labels/01_monsmecta_original_youth.html", "01_original_youth"),
    ("public/assets/labels/02_monsmecta_hepamax_youth.html", "02_hepamax_youth"),
    ("public/assets/labels/03_monsmecta_renal_youth.html", "03_renal_youth"),
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    for rel_path, tag in targets:
        uri = pathlib.Path(rel_path).resolve().as_uri()
        page = browser.new_page(viewport={"width": 1280, "height": 1200}, device_scale_factor=4)
        
        # 30ml
        page.goto(f"{uri}?size=30")
        page.evaluate(test_js)
        page.add_style_tag(content=test_css)
        page.wait_for_timeout(300)
        
        diff30 = page.evaluate("""() => {
            const l = document.querySelector('.col-left');
            const r = document.querySelector('.col-right');
            return {
                lDiff: l ? l.scrollHeight - l.clientHeight : 0,
                rDiff: r ? r.scrollHeight - r.clientHeight : 0
            };
        }""")
        print(f"[{tag} 30ml] Front diff: {diff30['lDiff']:+2d} | Back diff: {diff30['rDiff']:+2d}")
        
        # 100ml
        page.goto(f"{uri}?size=100")
        page.evaluate(test_js)
        page.add_style_tag(content=test_css)
        page.wait_for_timeout(300)
        
        diff100 = page.evaluate("""() => {
            const l = document.querySelector('.col-left');
            const r = document.querySelector('.col-right');
            return {
                lDiff: l ? l.scrollHeight - l.clientHeight : 0,
                rDiff: r ? r.scrollHeight - r.clientHeight : 0
            };
        }""")
        print(f"[{tag} 100ml] Front diff: {diff100['lDiff']:+2d} | Back diff: {diff100['rDiff']:+2d}")
        
        page.close()
    browser.close()

