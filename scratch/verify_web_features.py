import asyncio
import os
from playwright.async_api import async_playwright

async def verify_site():
    artifact_dir = r"C:\Users\master\.gemini\antigravity\brain\cacb210e-6377-4186-9128-20025d75e8f6"
    dist_html = r"c:\Users\master\monsmecta_landing\dist\index.html"
    
    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        page = await browser.new_page(viewport={"width": 1400, "height": 1000}, device_scale_factor=1.5)
        
        await page.goto(f"file:///{dist_html.replace(os.sep, '/')}")
        await page.wait_for_timeout(1000)
        
        # 1. Navbar & Hero capture
        await page.screenshot(path=os.path.join(artifact_dir, "web_01_nav_and_hero.png"))
        
        # 2. Collaboration section capture
        collab_el = await page.query_selector("#collaboration")
        if collab_el:
            await collab_el.screenshot(path=os.path.join(artifact_dir, "web_02_vet_collaboration_section.png"))
            
        # 3. Lineup prices capture
        lineup_el = await page.query_selector("#lineup")
        if lineup_el:
            await lineup_el.screenshot(path=os.path.join(artifact_dir, "web_03_lineup_retail_prices.png"))
            
        # 4. Test code apply interaction
        code_input = await page.query_selector("#collaboration input")
        submit_btn = await page.query_selector("#collaboration button[type='submit']")
        if code_input and submit_btn:
            await code_input.fill("vettalk")
            await submit_btn.click()
            await page.wait_for_timeout(500)
            await collab_el.screenshot(path=os.path.join(artifact_dir, "web_04_promo_code_applied.png"))
            
        # 5. Test Vet Inquiry Modal open
        # find button with "병원 입점 문의"
        vet_btn = await page.query_selector("button:has-text('병원 입점 문의')")
        if vet_btn:
            await vet_btn.click()
            await page.wait_for_timeout(500)
            await page.screenshot(path=os.path.join(artifact_dir, "web_05_vet_inquiry_modal.png"))

        await browser.close()
        
    print("All site screenshots captured successfully!")

if __name__ == "__main__":
    asyncio.run(verify_site())

