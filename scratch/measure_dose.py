import pathlib
from playwright.sync_api import sync_playwright

uri = pathlib.Path("public/assets/labels/01_monsmecta_original_youth.html").resolve().as_uri()

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 1200})
    page.goto(f"{uri}?size=30")
    page.wait_for_timeout(400)
    
    # Test dosage single line
    res = page.evaluate("""() => {
        const dose = document.querySelector('.dose');
        const doseT = document.querySelector('.dose-t');
        const doseS = document.querySelector('.dose-s');
        
        // Test combining
        const testDose = document.createElement('div');
        testDose.className = 'dose';
        testDose.innerHTML = '<div class=\"dose-t\">용법 및 용량: <span>1일 1~2ml / 체중 5kg</span> <span class=\"dose-opt\">- 증상에 따라 조절 가능</span></div>';
        
        document.body.appendChild(testDose);
        const rect = testDose.getBoundingClientRect();
        const textW = testDose.querySelector('.dose-t').scrollWidth;
        testDose.remove();
        
        return {
            doseW: rect.width,
            textW: textW
        };
    }""")
    print("Dose measurement:", res)
    browser.close()

