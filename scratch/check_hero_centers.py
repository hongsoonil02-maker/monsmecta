from playwright.sync_api import sync_playwright
import pathlib

for file in ["02_몬스멕타_헤파맥스_100ml_라벨.html", "03_몬스멕타_레날_디톡스_100ml_라벨.html"]:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1280, "height": 1200})
        page.goto(pathlib.Path(f"public/assets/labels/{file}").resolve().as_uri())
        page.wait_for_timeout(200)
        
        info = page.evaluate("""() => {
            const hero = document.querySelector('#card-dark .hero-section');
            const subDesc = document.querySelector('#card-dark .sub-desc');
            const tMain = document.querySelector('#card-dark .t-main');
            const tSub = document.querySelector('#card-dark .t-sub');
            const enTitle = document.querySelector('#card-dark .en-title');
            const colLeft = document.querySelector('#card-dark .col-left');
            
            const colBox = colLeft.getBoundingClientRect();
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
                subDesc: getMid(subDesc),
                tMain: getMid(tMain),
                tSub: getMid(tSub),
                enTitle: getMid(enTitle),
            };
        }""")
        print(f"=== {file} ===")
        print("Hero elements alignment relative to colLeft center:")
        for k, v in info.items():
            if k != 'colMid':
                print(f"  {k}: offset = {v['offsetFromColMid'] if v else 'N/A'}px")
        browser.close()

