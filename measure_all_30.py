import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={'width': 1000, 'height': 800})
        
        products = [
            '01_monsmecta_original_modern.html',
            '02_monsmecta_hepamax_modern.html',
            '03_monsmecta_renal_modern.html',
            '04_monsmecta_cancercare_modern.html',
            '05_monsmecta_coldzero_modern.html',
            '06_monsmecta_skincare_modern.html',
            '07_monsmecta_heartcare_modern.html',
            '08_monsmecta_jointcare_modern.html',
            '09_monsmecta_powerase_modern.html',
            '10_monsmecta_probiotics_modern.html',
            '11_monsmecta_vitaplus_modern.html'
        ]
        
        for fname in products:
            url = f'file:///C:/Users/master/monsmecta_landing/public/assets/labels/{fname}?size=30'
            await page.goto(url)
            await page.wait_for_timeout(100)
            
            legal = await page.locator('.legal').bounding_box()
            foot = await page.locator('.lg-foot').bounding_box()
            sticker = await page.locator('.sticker').bounding_box()
            
            foot_bottom = foot['y'] + foot['height']
            legal_bottom = legal['y'] + legal['height']
            sticker_bottom = sticker['y'] + sticker['height']
            
            diff_legal = foot_bottom - legal_bottom
            diff_sticker = foot_bottom - sticker_bottom
            
            print(f"{fname[:2]}: legal_h={legal['height']:.1f}px, foot_bottom_rel_legal={diff_legal:+.1f}px, rel_sticker={diff_sticker:+.1f}px")
            
        await browser.close()

asyncio.run(main())

