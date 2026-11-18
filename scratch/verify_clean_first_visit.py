import asyncio
import os
import subprocess
from playwright.async_api import async_playwright

async def verify_clean():
    artifact_dir = r"C:\Users\master\.gemini\antigravity\brain\cacb210e-6377-4186-9128-20025d75e8f6"
    proc = subprocess.Popen(["python", "-m", "http.server", "8093", "--directory", "dist"])
    await asyncio.sleep(1.5)
    
    try:
        async with async_playwright() as pw:
            browser = await pw.chromium.launch()
            # Totally clean context, NO localStorage or cookies set!
            page = await browser.new_page(viewport={"width": 1400, "height": 1000}, device_scale_factor=1.5)
            
            await page.route("**/*.woff*", lambda route: route.abort())
            await page.route("**/*.woff2", lambda route: route.abort())
            await page.route("**/*.ttf", lambda route: route.abort())
            await page.route("*jsdelivr*", lambda route: route.abort())
            
            await page.goto("http://localhost:8093", wait_until="domcontentloaded")
            await page.wait_for_timeout(1500)
            
            # Capture home view as a first-time visitor
            await page.screenshot(path=os.path.join(artifact_dir, "web_07_no_barrier_first_visit.png"))
            
            # Check if any role="dialog" or backdrop is present
            dialogs = page.locator("[role='dialog']")
            dialog_count = await dialogs.count()
            print(f"Active dialog count on first visit: {dialog_count}")
            
            await browser.close()
    finally:
        proc.terminate()
        
    print("Clean first visit verification completed!")

if __name__ == "__main__":
    asyncio.run(verify_clean())

