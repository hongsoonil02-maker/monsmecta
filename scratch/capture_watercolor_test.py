import asyncio
import os
from playwright.async_api import async_playwright

async def capture():
    test_html_path = r"C:\Users\master\monsmecta_landing\scratch\test_watercolor.html"
    artifact_dir = r"C:\Users\master\.gemini\antigravity\brain\cacb210e-6377-4186-9128-20025d75e8f6"
    
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1300, "height": 1100}, device_scale_factor=2)
        await page.goto(f"file:///{test_html_path.replace(os.sep, '/')}")
        await page.wait_for_timeout(600)
        
        # 1. Capture 전체 그리드 비교
        grid = await page.query_selector(".compare-grid")
        if grid:
            await grid.screenshot(path=os.path.join(artifact_dir, "watercolor_compare_grid.png"))
            
        # 2. Individual sample captures
        boxes = await page.query_selector_all(".sample-box")
        names = ["watercolor_deep_red_hepamax", "watercolor_deep_blue_renal", "watercolor_canvas_red_hepamax", "watercolor_canvas_blue_renal"]
        for box, name in zip(boxes, names):
            preview = await box.query_selector(".label-preview")
            if preview:
                await preview.screenshot(path=os.path.join(artifact_dir, f"{name}.png"))
                
        await browser.close()
    print("Screenshots captured successfully!")

if __name__ == "__main__":
    asyncio.run(capture())

