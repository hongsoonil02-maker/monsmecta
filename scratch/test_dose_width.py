import os, pathlib
from playwright.sync_api import sync_playwright

html = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@700;800;900&display=swap" rel="stylesheet">
<style>
body { font-family: 'Noto Sans KR', sans-serif; margin: 0; padding: 10px; }
.card-100 { width: 56mm; border: 1px solid red; overflow: hidden; }
.dose-100 { background: #eff6ff; padding: 0.450mm 0.900mm; border-left: 0.800mm solid #3b82f6; }
.dose-t-100 { font-size: 1.450mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.500mm; white-space: nowrap; }
.dose-t-100 span:first-child { font-size: 1.500mm; font-weight: 900; color: #1d4ed8; }
.dose-opt-100 { font-size: 1.150mm; font-weight: 700; color: #4b5563; }

.card-30 { width: 39mm; border: 1px solid blue; overflow: hidden; }
.dose-30 { background: #eff6ff; padding: 0.250mm 0.600mm; border-left: 0.600mm solid #3b82f6; }
.dose-t-30 { font-size: 0.960mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.300mm; white-space: nowrap; }
.dose-t-30 span:first-child { font-size: 0.980mm; font-weight: 900; color: #1d4ed8; }
.dose-opt-30 { font-size: 0.820mm; font-weight: 700; color: #4b5563; }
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
</html>"""

os.makedirs("scratch", exist_ok=True)
with open("scratch/test_dose_width.html", "w", encoding="utf-8") as f:
    f.write(html)

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto(pathlib.Path("scratch/test_dose_width.html").resolve().as_uri())
    page.wait_for_timeout(500)
    w100 = page.evaluate("() => { const d = document.querySelector('.dose-t-100'); return { scrollW: d.scrollWidth, clientW: d.clientWidth, parentW: document.querySelector('.card-100').clientWidth, overflow: d.scrollWidth > document.querySelector('.card-100').clientWidth }; }")
    w30 = page.evaluate("() => { const d = document.querySelector('.dose-t-30'); return { scrollW: d.scrollWidth, clientW: d.clientWidth, parentW: document.querySelector('.card-30').clientWidth, overflow: d.scrollWidth > document.querySelector('.card-30').clientWidth }; }")
    print("100ml:", w100)
    print("30ml:", w30)
    browser.close()

