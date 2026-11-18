import asyncio
import os
from playwright.async_api import async_playwright

async def verify_and_capture_restored():
    base_dir = r"c:\Users\master\monsmecta_landing\public\assets\labels"
    artifact_dir = r"C:\Users\master\.gemini\antigravity\brain\cacb210e-6377-4186-9128-20025d75e8f6"
    
    files = [
        ("02", "02_몬스멕타_헤파맥스_100ml_라벨.html", "restored_02_hepamax_orange"),
        ("03", "03_몬스멕타_레날_디톡스_100ml_라벨.html", "restored_03_renal_blue")
    ]
    
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1400, "height": 1000}, device_scale_factor=2)
        
        for num, fname, out_prefix in files:
            path = os.path.join(base_dir, fname)
            await page.goto(f"file:///{path.replace(os.sep, '/')}")
            await page.wait_for_timeout(500)
            
            # Overflow check
            for card_id in ["card-white", "card-dark"]:
                metrics = await page.evaluate(f'''() => {{
                    const el = document.querySelector("#{card_id} .label-sheet");
                    const legal = document.querySelector("#{card_id} .legal-panel");
                    return {{
                        sheetDiff: el.scrollHeight - el.clientHeight,
                        legalDiff: legal ? legal.scrollHeight - legal.clientHeight : 0
                    }};
                }}''')
                print(f"[{num} - {card_id}] Sheet diff: {metrics['sheetDiff']}px, Legal diff: {metrics['legalDiff']}px")
                
            # White card screenshot
            card_white = await page.query_selector("#card-white .label-sheet")
            if card_white:
                await card_white.screenshot(path=os.path.join(artifact_dir, f"{out_prefix}_white.png"))
                
            # Dark card screenshot
            card_dark = await page.query_selector("#card-dark .label-sheet")
            if card_dark:
                await card_dark.screenshot(path=os.path.join(artifact_dir, f"{out_prefix}_dark.png"))
                
        await browser.close()
    print("Restored verification and capture completed!")

if __name__ == "__main__":
    asyncio.run(verify_and_capture_restored())

