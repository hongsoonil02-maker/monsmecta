import asyncio
import os
import subprocess
from playwright.async_api import async_playwright

async def verify_with_http_server():
    artifact_dir = r"C:\Users\master\.gemini\antigravity\brain\cacb210e-6377-4186-9128-20025d75e8f6"
    
    # Run python http.server in dist directory
    proc = subprocess.Popen(["python", "-m", "http.server", "8092", "--directory", "dist"])
    await asyncio.sleep(1.5)
    
    try:
        async with async_playwright() as pw:
            browser = await pw.chromium.launch()
            page = await browser.new_page(viewport={"width": 1400, "height": 1000}, device_scale_factor=1.5)
            
            await page.route("**/*.woff*", lambda route: route.abort())
            await page.route("**/*.woff2", lambda route: route.abort())
            await page.route("**/*.ttf", lambda route: route.abort())
            await page.route("*jsdelivr*", lambda route: route.abort())
            await page.add_init_script("const today = new Date().toISOString().slice(0, 10); localStorage.setItem('hide_monsmecta_general_notice', today);")
            await page.goto("http://localhost:8092", wait_until="domcontentloaded")
            await page.wait_for_timeout(1000)
            
            # 1. Lineup prices capture
            lineup_el = page.locator("#lineup")
            if await lineup_el.count() > 0:
                await lineup_el.scroll_into_view_if_needed()
                await page.wait_for_timeout(500)
                await lineup_el.screenshot(path=os.path.join(artifact_dir, "web_03_lineup_retail_prices.png"))
                
            # 2. Order form capture
            order_el = page.locator("#order")
            if await order_el.count() > 0:
                await order_el.scroll_into_view_if_needed()
                await page.wait_for_timeout(500)
                
                # Add product to see the card view
                add_btn = page.locator("#order button:has-text('추가하기')").first
                if await add_btn.count() > 0:
                    await add_btn.click()
                    await page.wait_for_timeout(400)
                    
                await order_el.screenshot(path=os.path.join(artifact_dir, "web_06_order_form_negotiation.png"))

            # 3. Vet Inquiry Modal
            vet_btn = page.locator("button:has-text('병원 입점 문의')").first
            if await vet_btn.count() > 0:
                await page.evaluate("window.scrollTo(0, 0)")
                await page.wait_for_timeout(300)
                await vet_btn.click()
                await page.wait_for_timeout(500)
                await page.screenshot(path=os.path.join(artifact_dir, "web_05_vet_inquiry_modal.png"))

            await browser.close()
    finally:
        proc.terminate()
        
    print("Verification captures completed successfully!")

if __name__ == "__main__":
    asyncio.run(verify_with_http_server())
