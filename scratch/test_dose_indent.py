from playwright.sync_api import sync_playwright
import pathlib

html = """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@500;700;800;900&display=swap" rel="stylesheet">
<style>
* { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Noto Sans KR', sans-serif; }
body { background: #fff; padding: 20px; }
.dose-box-single {
    width: 54.3mm;
    border: 1px solid #000;
    display: flex;
    align-items: flex-start;
    gap: 0.40mm;
    padding: 0.35mm 0.85mm;
}
.title {
    font-size: 1.35mm;
    font-weight: 900;
    white-space: nowrap;
    flex-shrink: 0;
    line-height: 1.20;
    color: #0369a1;
}
.dose-content {
    display: flex;
    flex-direction: column;
    gap: 0.15mm;
    line-height: 1.20;
}
.desc {
    font-size: 1.35mm;
    font-weight: 800;
    white-space: nowrap;
}
.sub {
    font-size: 1.20mm;
    font-weight: 700;
    white-space: nowrap;
    color: #334155;
}
</style>
</head>
<body>
<div class="dose-box-single">
    <span class="title">용법 및 용량 :</span>
    <div class="dose-content">
        <div class="desc">1일 2~3회, 1회 2ml ( 1 펌프 = 약 2ml ) / 5kg 기준</div>
        <div class="sub">- 증상에 따라 조절 가능</div>
    </div>
</div>
</body>
</html>
"""

with open("scratch/test_dose_indent.html", "w", encoding="utf-8") as f:
    f.write(html)

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto(pathlib.Path("scratch/test_dose_indent.html").resolve().as_uri())
    page.wait_for_timeout(300)
    
    info = page.evaluate("""() => {
        const box = document.querySelector('.dose-box-single');
        const title = document.querySelector('.title');
        const desc = document.querySelector('.desc');
        const sub = document.querySelector('.sub');
        
        return {
            boxWidth: box.getBoundingClientRect().width,
            titleWidth: title.getBoundingClientRect().width,
            descWidth: desc.getBoundingClientRect().width,
            subWidth: sub.getBoundingClientRect().width,
            totalContentWidth: title.getBoundingClientRect().width + desc.getBoundingClientRect().width,
            descScrollDiff: desc.scrollWidth - desc.clientWidth,
            descX: desc.getBoundingClientRect().left,
            subX: sub.getBoundingClientRect().left,
        };
    }""")
    print("Measurement:", info)
    page.screenshot(path="scratch/test_dose_indent.png")
    browser.close()

