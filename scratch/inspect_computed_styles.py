import os, sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1400, "height": 900})
    path = os.path.abspath("public/assets/labels/monsmecta_30ml_modern.html")
    page.goto(f"file:///{path.replace(os.sep, '/')}")
    page.wait_for_timeout(200)
    
    styles = page.evaluate("""() => {
        function getS(sel) {
            const el = document.querySelector(sel);
            if (!el) return null;
            const cs = window.getComputedStyle(el);
            return {
                fontFamily: cs.fontFamily,
                fontWeight: cs.fontWeight,
                fontSize: cs.fontSize,
                lineHeight: cs.lineHeight,
                color: cs.color,
                letterSpacing: cs.letterSpacing
            };
        }
        return {
            badge_t: getS('.badge .t'),
            tag: getS('.tag'),
            title: getS('.title-orig'),
            sub: getS('.sub-orig'),
            fx_tab: getS('.fx-tab'),
            fx_item: getS('.fx-item'),
            ing_ti: getS('.ing-h .ti'),
            ing_ref: getS('.ing-h .ref'),
            no: getS('.no'),
            rm_name: getS('.rm-name'),
            rm_val: getS('.rm-val'),
            pack: getS('.pack')
        };
    }""")
    for k, v in styles.items():
        print(f"{k}: {v}")
    browser.close()

