import asyncio
import os
from playwright.async_api import async_playwright

async def verify_and_capture():
    base_dir = r"c:\Users\master\monsmecta_landing\public\assets\labels"
    artifact_dir = r"C:\Users\master\.gemini\antigravity\brain\cacb210e-6377-4186-9128-20025d75e8f6"
    
    files = [
        ("01", "01_몬스멕타_100ml_라벨.html", "final_check_01_original"),
        ("02", "02_몬스멕타_헤파맥스_100ml_라벨.html", "final_check_02_hepamax"),
        ("03", "03_몬스멕타_레날_디톡스_100ml_라벨.html", "final_check_03_renal")
    ]
    
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1400, "height": 1000}, device_scale_factor=2)
        
        for num, fname, out_prefix in files:
            path = os.path.join(base_dir, fname)
            if not os.path.exists(path):
                print(f"File not found: {path}")
                continue
                
            await page.goto(f"file:///{path.replace(os.sep, '/')}")
            await page.wait_for_timeout(500)
            
            # Check overflow on both cards
            for card_id in ["card-dark", "card-white"]:
                card = await page.query_selector(f"#{card_id} .label-sheet")
                if card:
                    metrics = await page.evaluate(f'''() => {{
                        const el = document.querySelector("#{card_id} .label-sheet");
                        const legal = document.querySelector("#{card_id} .legal-panel");
                        const feedVal1 = document.querySelector("#{card_id} .feed-val-box span:nth-child(1)");
                        const feedVal2 = document.querySelector("#{card_id} .feed-val-box span:nth-child(2)");
                        const ingVal = document.querySelector("#{card_id} .ing-lines");
                        const doseSub = document.querySelector("#{card_id} .dose-sub");
                        const doseVal = document.querySelector("#{card_id} .dose-val");
                        
                        let feedXDiff = null;
                        if (feedVal1 && feedVal2) {{
                            const r1 = feedVal1.getBoundingClientRect();
                            const r2 = feedVal2.getBoundingClientRect();
                            feedXDiff = r2.left - r1.left;
                        }}
                        
                        let doseXDiff = null;
                        if (doseVal && doseSub) {{
                            const rVal = doseVal.getBoundingClientRect();
                            const rSub = doseSub.getBoundingClientRect();
                            doseXDiff = rSub.left - rVal.left;
                        }}
                        
                        let ingLinesCount = 0;
                        if (ingVal) {{
                            ingLinesCount = ingVal.children.length;
                        }}
                        
                        return {{
                            sheetScrollHeight: el.scrollHeight,
                            sheetClientHeight: el.clientHeight,
                            legalScrollHeight: legal ? legal.scrollHeight : 0,
                            legalClientHeight: legal ? legal.clientHeight : 0,
                            feedXDiff: feedXDiff,
                            doseXDiff: doseXDiff,
                            ingLinesCount: ingLinesCount
                        }};
                    }}''')
                    
                    sheet_diff = metrics['sheetScrollHeight'] - metrics['sheetClientHeight']
                    legal_diff = metrics['legalScrollHeight'] - metrics['legalClientHeight']
                    print(f"[{num} - {card_id}] Sheet diff: {sheet_diff}px, Legal diff: {legal_diff}px | feedXDiff: {metrics['feedXDiff']}px | doseXDiff: {metrics['doseXDiff']}px | ingLines: {metrics['ingLinesCount']}")
                    
            # Capture White Card full preview
            white_card = await page.query_selector("#card-white .label-sheet")
            if white_card:
                await white_card.screenshot(path=os.path.join(artifact_dir, f"{out_prefix}_white_full.png"))
                
            # Capture Dark Card full preview
            dark_card = await page.query_selector("#card-dark .label-sheet")
            if dark_card:
                await dark_card.screenshot(path=os.path.join(artifact_dir, f"{out_prefix}_dark_full.png"))
                
            # Capture Legal Panel close-up (White card)
            legal_panel = await page.query_selector("#card-white .legal-panel")
            if legal_panel:
                await legal_panel.screenshot(path=os.path.join(artifact_dir, f"{out_prefix}_white_legal.png"))

        await browser.close()
    print("Verification and screenshots completed!")

if __name__ == "__main__":
    asyncio.run(verify_and_capture())

