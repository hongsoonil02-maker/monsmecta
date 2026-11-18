import asyncio
import os
import subprocess
from playwright.async_api import async_playwright

async def verify_with_server():
    artifact_dir = r"C:\Users\master\.gemini\antigravity\brain\cacb210e-6377-4186-9128-20025d75e8f6"
    
    # Start vite preview server with shell=True
    proc = subprocess.Popen("npx vite preview --port 4173", shell=True)
    await asyncio.sleep(3.0) # wait for server
    
    try:
        async with async_playwright() as pw:
            browser = await pw.chromium.launch()
            page = await browser.new_page(viewport={"width": 1400, "height": 1000}, device_scale_factor=1.5)
            
            await page.goto("http://localhost:4173")
            await page.wait_for_timeout(1500)
            
            # 1. Navbar & Hero capture
            await page.screenshot(path=os.path.join(artifact_dir, "web_01_nav_and_hero.png"))
            
            # 2. Collaboration section capture
            collab_el = await page.query_selector("#collaboration")
            if collab_el:
                await collab_el.scroll_into_view_if_needed()
                await page.wait_for_timeout(500)
                await collab_el.screenshot(path=os.path.join(artifact_dir, "web_02_vet_collaboration_section.png"))
                
                # Test code apply
                code_input = await page.query_selector("#collaboration input")
                submit_btn = await page.query_selector("#collaboration button[type='submit']")
                if code_input and submit_btn:
                    await code_input.fill("vettalk")
                    await submit_btn.click()
                    await page.wait_for_timeout(500)
                    await collab_el.screenshot(path=os.path.join(artifact_dir, "web_04_promo_code_applied.png"))

            # 3. Lineup prices capture
            lineup_el = await page.query_selector("#lineup")
            if lineup_el:
                await lineup_el.scroll_into_view_if_needed()
                await page.wait_for_timeout(500)
                await lineup_el.screenshot(path=os.path.join(artifact_dir, "web_03_lineup_retail_prices.png"))
                
            # 4. Test Vet Inquiry Modal open
            vet_btn = await page.query_selector("button:has-text('병원 입점 문의')")
            if vet_btn:
                await page.evaluate("window.scrollTo(0, 0)")
                await page.wait_for_timeout(300)
                await vet_btn.click()
                await page.wait_for_timeout(500)
                await page.screenshot(path=os.path.join(artifact_dir, "web_05_vet_inquiry_modal.png"))

            await browser.close()
    finally:
        subprocess.run("taskkill /f /im node.exe", shell=True)
        
    print("All server preview captures completed!")

if __name__ == "__main__":
    asyncio.run(verify_with_server())
