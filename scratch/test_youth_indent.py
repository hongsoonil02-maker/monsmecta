from playwright.sync_api import sync_playwright
import pathlib

with open("public/assets/labels/01_monsmecta_original_youth.html", "r", encoding="utf-8") as f:
    orig = f.read()

# Replace HTML
old_html = """            <div class="dose">
              <div class="dose-t">용법 및 용량: <span>1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</span></div>
              <div class="dose-sub">- 증상에 따라 조절 가능</div>
            </div>"""

new_html = """            <div class="dose">
              <span class="dose-lbl">용법 및 용량:</span>
              <div class="dose-body">
                <div class="dose-t"><span>1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</span></div>
                <div class="dose-sub">- 증상에 따라 조절 가능</div>
              </div>
            </div>"""

test_youth = orig.replace(old_html, new_html)

# CSS updates:
# Base CSS:
old_base_css = """.dose { background: #eff6ff; border-radius: 1.200mm; border-left: 0.800mm solid #3b82f6; display: flex; flex-direction: column; text-align: left; }
.dose-t { font-weight: 900; color: #1d4ed8; }
.dose-t span { font-weight: 900; }
.dose-sub { font-weight: 700; color: #4b5563; text-align: left; }"""

new_base_css = """.dose { background: #eff6ff; border-radius: 1.200mm; border-left: 0.800mm solid #3b82f6; display: flex; align-items: flex-start; text-align: left; }
.dose-lbl { font-weight: 900; color: #1d4ed8; white-space: nowrap; flex-shrink: 0; }
.dose-body { display: flex; flex-direction: column; text-align: left; }
.dose-t { font-weight: 900; color: #1d4ed8; }
.dose-t span { font-weight: 900; color: #111827; }
.dose-sub { font-weight: 700; color: #4b5563; text-align: left; white-space: nowrap; }"""

test_youth = test_youth.replace(old_base_css, new_base_css)

# Size 100 CSS:
old_100_css = """.dose { padding: 0.350mm 0.800mm; gap: 0.150mm; }
.dose-t { font-size: 1.350mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.400mm; white-space: nowrap; }
.dose-t span:first-child { font-size: 1.380mm; font-weight: 900; }
.dose-sub { font-size: 1.150mm; font-weight: 700; color: #4b5563; text-align: left; }"""

new_100_css = """.dose { padding: 0.350mm 0.800mm; gap: 0.400mm; }
.dose-lbl { font-size: 1.350mm; line-height: 1.25; }
.dose-body { gap: 0.150mm; line-height: 1.25; }
.dose-t span { font-size: 1.350mm; }
.dose-sub { font-size: 1.150mm; font-weight: 700; color: #4b5563; text-align: left; line-height: 1.20; }"""

test_youth = test_youth.replace(old_100_css, new_100_css)

# Size 30 CSS:
old_30_css = """.dose { padding: 0.200mm 0.500mm; gap: 0.100mm; }
.dose-t { font-size: 0.950mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.250mm; white-space: nowrap; }
.dose-t span:first-child { font-size: 0.980mm; font-weight: 900; }
.dose-sub { font-size: 0.800mm; font-weight: 700; color: #4b5563; text-align: left; }"""

new_30_css = """.dose { padding: 0.200mm 0.500mm; gap: 0.300mm; }
.dose-lbl { font-size: 0.950mm; line-height: 1.20; }
.dose-body { gap: 0.100mm; line-height: 1.20; }
.dose-t span { font-size: 0.950mm; }
.dose-sub { font-size: 0.800mm; font-weight: 700; color: #4b5563; text-align: left; line-height: 1.15; }"""

test_youth = test_youth.replace(old_30_css, new_30_css)

with open("scratch/test_youth_indent.html", "w", encoding="utf-8") as f:
    f.write(test_youth)

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 1200})
    
    # Test Size 100
    page.goto(pathlib.Path("scratch/test_youth_indent.html").resolve().as_uri() + "?size=100")
    page.wait_for_timeout(300)
    res100 = page.evaluate("""() => {
        const desc = document.querySelector('.dose-t span');
        const sub = document.querySelector('.dose-sub');
        const r = document.querySelector('.r') || document.querySelector('.col-r') || document.querySelector('.panel-r') || document.body;
        return {
            diff: r ? r.scrollHeight - r.clientHeight : 0,
            descX: desc ? desc.getBoundingClientRect().left : 0,
            subX: sub ? sub.getBoundingClientRect().left : 0,
            xDiff: desc && sub ? Math.abs(desc.getBoundingClientRect().left - sub.getBoundingClientRect().left) : 999,
        };
    }""")
    print("Youth 100ml Test Result:", res100)
    dose_100 = page.query_selector('.dose')
    if dose_100:
        dose_100.screenshot(path="scratch/test_dose_indent_youth_100.png")

    # Test Size 30
    page.goto(pathlib.Path("scratch/test_youth_indent.html").resolve().as_uri() + "?size=30")
    page.wait_for_timeout(300)
    res30 = page.evaluate("""() => {
        const desc = document.querySelector('.dose-t span');
        const sub = document.querySelector('.dose-sub');
        const r = document.querySelector('.r') || document.querySelector('.col-r') || document.querySelector('.panel-r') || document.body;
        return {
            diff: r ? r.scrollHeight - r.clientHeight : 0,
            descX: desc ? desc.getBoundingClientRect().left : 0,
            subX: sub ? sub.getBoundingClientRect().left : 0,
            xDiff: desc && sub ? Math.abs(desc.getBoundingClientRect().left - sub.getBoundingClientRect().left) : 999,
        };
    }""")
    print("Youth 30ml Test Result:", res30)
    dose_30 = page.query_selector('.dose')
    if dose_30:
        dose_30.screenshot(path="scratch/test_dose_indent_youth_30.png")
        
    browser.close()
