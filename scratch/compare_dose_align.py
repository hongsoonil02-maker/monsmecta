import os, pathlib
from playwright.sync_api import sync_playwright

html = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@700;800;900&display=swap" rel="stylesheet">
<style>
body { font-family: 'Noto Sans KR', sans-serif; background: #e2e8f0; padding: 20px; }
.card { width: 56mm; background: #ffffff; padding: 3mm; border: 1px solid #ccc; margin-bottom: 10px; }

/* Option 1: Left aligned with box */
.box1 {
    background: #f1f5f9;
    border: 0.25mm solid #0284c7;
    border-radius: 0.5mm;
    padding: 0.45mm 0.85mm;
    display: flex;
    flex-direction: column;
    gap: 0.25mm;
}
.box1 .row1 { display: flex; align-items: baseline; gap: 0.40mm; font-size: 1.38mm; white-space: nowrap; }
.box1 .title { color: #0369a1; font-weight: 900; }
.box1 .desc { color: #000000; font-weight: 900; }
.box1 .row2 { font-size: 1.25mm; color: #334155; font-weight: 700; text-align: left; }

/* Option 2: Indented under 1일 */
.box2 {
    background: #f1f5f9;
    border: 0.25mm solid #0284c7;
    border-radius: 0.5mm;
    padding: 0.45mm 0.85mm;
    display: flex;
    flex-direction: column;
    gap: 0.25mm;
}
.box2 .row1 { display: flex; align-items: baseline; gap: 0.40mm; font-size: 1.38mm; white-space: nowrap; }
.box2 .title { color: #0369a1; font-weight: 900; flex-shrink: 0; }
.box2 .desc { color: #000000; font-weight: 900; }
.box2 .row2 { display: flex; font-size: 1.25mm; color: #334155; font-weight: 700; }
.box2 .row2-spacer { visibility: hidden; flex-shrink: 0; font-weight: 900; font-size: 1.38mm; }
</style>
</head>
<body>
<h3>Option 1: 좌측 맞춤 (박스 기준 좌측 정렬)</h3>
<div class="card">
  <div class="box1">
    <div class="row1"><span class="title">용법 및 용량 :</span> <span class="desc">1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</span></div>
    <div class="row2"><span class="sub">- 증상에 따라 조절 가능</span></div>
  </div>
</div>

<h3>Option 2: 내용 시작점 맞춤 ('1일' 아래 정렬)</h3>
<div class="card">
  <div class="box2">
    <div class="row1"><span class="title">용법 및 용량 :</span> <span class="desc">1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</span></div>
    <div class="row2"><span class="row2-spacer">용법 및 용량 :&nbsp;</span><span class="sub">- 증상에 따라 조절 가능</span></div>
  </div>
</div>
</body>
</html>"""

with open("scratch/compare_dose_align.html", "w", encoding="utf-8") as f:
    f.write(html)

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 800, "height": 600})
    page.goto(pathlib.Path("scratch/compare_dose_align.html").resolve().as_uri())
    page.screenshot(path="scratch/compare_dose_align.png")
    browser.close()
print("Comparison screenshot generated!")

