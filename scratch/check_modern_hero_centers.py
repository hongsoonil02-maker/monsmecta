from playwright.sync_api import sync_playwright
import pathlib

for file in ["02_monsmecta_hepamax_modern.html", "02_monsmecta_hepamax_youth.html", "03_monsmecta_renal_modern.html", "03_monsmecta_renal_youth.html"]:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1280, "height": 1200})
        page.goto(pathlib.Path(f"public/assets/labels/{file}").resolve().as_uri() + "?size=100")
        page.wait_for_timeout(200)
        
        info = page.evaluate("""() => {
            const hero = document.querySelector('.hero');
            const tag = document.querySelector('.hero .tag');
            const main = document.querySelector('.brand-sub-main');
            const name = document.querySelector('.brand-sub-name');
            const en = document.querySelector('.brand-sub-en');
            const col = document.querySelector('.col-left');
            
            const colBox = col.getBoundingClientRect();
            const colMid = colBox.left + colBox.width / 2;
            
            function getMid(el) {
                if (!el) return null;
                const r = el.getBoundingClientRect();
                return {
                    left: r.left,
                    width: r.width,
                    mid: r.left + r.width / 2,
                    offsetFromColMid: (r.left + r.width / 2) - colMid
                };
            }
            
            return {
                colMid: colMid,
                tag: getMid(tag),
                main: getMid(main),
                name: getMid(name),
                en: getMid(en),
            };
        }""")
        print(f"=== {file} ===")
        for k, v in info.items():
            if k != 'colMid':
                print(f"  {k}: offset = {v['offsetFromColMid'] if v else 'N/A'}px")
        browser.close()

