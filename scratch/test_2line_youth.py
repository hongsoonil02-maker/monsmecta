import os, sys, pathlib
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

# Test modern and youth with 2 lines
with open("public/assets/labels/01_monsmecta_original_youth.html", "r", encoding="utf-8") as f:
    text = f.read()

# Replace dose in 01_monsmecta_original_youth.html
old_dose = '<div class="dose-t">용법 및 용량: <span>1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</span> <span class="dose-opt">- 증상에 따라 조절 가능</span></div>'
new_dose = '<div class="dose-t">용법 및 용량: <span>1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</span></div><div class="dose-sub">- 증상에 따라 조절 가능</div>'
text = text.replace(old_dose, new_dose)

# Add CSS for .dose-sub
css_addition = """
    body.size-100 .dose { padding: 0.350mm 0.800mm; display: flex; flex-direction: column; gap: 0.150mm; }
    body.size-100 .dose-t { font-size: 1.350mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.400mm; white-space: nowrap; }
    body.size-100 .dose-t span:first-child { font-size: 1.380mm; font-weight: 900; }
    body.size-100 .dose-sub { font-size: 1.150mm; font-weight: 700; color: #4b5563; text-align: left; }

    body.size-30 .dose { padding: 0.200mm 0.500mm; display: flex; flex-direction: column; gap: 0.100mm; }
    body.size-30 .dose-t { font-size: 0.950mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.250mm; white-space: nowrap; }
    body.size-30 .dose-t span:first-child { font-size: 0.980mm; font-weight: 900; }
    body.size-30 .dose-sub { font-size: 0.800mm; font-weight: 700; color: #4b5563; text-align: left; }
"""
text = text.replace("</style>", css_addition + "\n</style>")

with open("scratch/test_2line_youth.html", "w", encoding="utf-8") as f:
    f.write(text)

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 1200})
    
    for size in ["30", "100"]:
        page.goto(pathlib.Path("scratch/test_2line_youth.html").resolve().as_uri() + f"?size={size}")
        page.wait_for_timeout(200)
        res = page.evaluate("""() => {
            const l = document.querySelector('.col-left');
            const r = document.querySelector('.col-right');
            const d = document.querySelector('.dose-t');
            const ds = document.querySelector('.dose-sub');
            return {
                lDiff: l ? l.scrollHeight - l.clientHeight : 0,
                rDiff: r ? r.scrollHeight - r.clientHeight : 0,
                doseText: d ? d.innerText : '',
                doseSubText: ds ? ds.innerText : '',
            };
        }""")
        print(f"Size {size}ml:", res)
    browser.close()

