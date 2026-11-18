from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.set_content("""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@700;800;900&display=swap" rel="stylesheet">
<style>
body { font-family: 'Noto Sans KR', sans-serif; margin: 0; padding: 10px; }
.card-100 { width: 54.4mm; border: 1px solid red; overflow: hidden; }
.dose-100 { background: #eff6ff; padding: 0.400mm 0.800mm; border-left: 0.800mm solid #3b82f6; }
.dose-t-100 { font-size: 1.260mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.350mm; white-space: nowrap; }
.dose-t-100 span:first-child { font-size: 1.300mm; font-weight: 900; color: #1d4ed8; }
.dose-opt-100 { font-size: 1.020mm; font-weight: 700; color: #4b5563; }

.card-30 { width: 37.4mm; border: 1px solid blue; overflow: hidden; }
.dose-30 { background: #eff6ff; padding: 0.220mm 0.500mm; border-left: 0.600mm solid #3b82f6; }
.dose-t-30 { font-size: 0.900mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.220mm; white-space: nowrap; }
.dose-t-30 span:first-child { font-size: 0.920mm; font-weight: 900; color: #1d4ed8; }
.dose-opt-30 { font-size: 0.760mm; font-weight: 700; color: #4b5563; }
</style>
</head>
<body>
<div class="card-100">
  <div class="dose-100">
    <div class="dose-t-100">용법 및 용량: <span>1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</span> <span class="dose-opt-100">- 증상에 따라 조절 가능</span></div>
  </div>
</div>
<div style="height:10px;"></div>
<div class="card-30">
  <div class="dose-30">
    <div class="dose-t-30">용법 및 용량: <span>1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</span> <span class="dose-opt-30">- 증상에 따라 조절 가능</span></div>
  </div>
</div>
</body>
</html>""")
    page.wait_for_timeout(400)
    r100 = page.evaluate("() => { const d = document.querySelector('.dose-t-100'); const c = document.querySelector('.card-100'); return { dScroll: d.scrollWidth, cClient: c.clientWidth, fits: d.scrollWidth <= c.clientWidth }; }")
    r30 = page.evaluate("() => { const d = document.querySelector('.dose-t-30'); const c = document.querySelector('.card-30'); return { dScroll: d.scrollWidth, cClient: c.clientWidth, fits: d.scrollWidth <= c.clientWidth }; }")
    print("100ml fits:", r100)
    print("30ml fits:", r30)
    browser.close()

