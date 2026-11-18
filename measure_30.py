import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={'width': 1000, 'height': 800})
        await page.goto('file:///C:/Users/master/monsmecta_landing/public/assets/labels/01_monsmecta_original_modern.html?size=30')
        await page.wait_for_timeout(200)
        
        legal = await page.locator('.legal').bounding_box()
        head = await page.locator('.lg-head').bounding_box()
        body = await page.locator('.lg-body').bounding_box()
        dose = await page.locator('.dose').bounding_box()
        warn = await page.locator('.warn').bounding_box()
        meta = await page.locator('.meta').bounding_box()
        foot = await page.locator('.lg-foot').bounding_box()
        
        print(f"Legal box height: {legal['height']:.2f}px")
        print(f"  head: {head['height']:.2f}px")
        print(f"  body: {body['height']:.2f}px")
        print(f"  dose: {dose['height']:.2f}px")
        print(f"  warn: {warn['height']:.2f}px")
        print(f"  meta: {meta['height']:.2f}px")
        print(f"  foot: {foot['height']:.2f}px")
        total = head['height'] + body['height'] + dose['height'] + warn['height'] + meta['height'] + foot['height']
        print(f"Total elements: {total:.2f}px")
        print(f"Overflow: {total - legal['height']:.2f}px")
        
        # Check actual visible position of foot within sticker
        sticker = await page.locator('.sticker').bounding_box()
        foot_bottom = foot['y'] + foot['height']
        sticker_bottom = sticker['y'] + sticker['height']
        print(f"Sticker bottom: {sticker_bottom:.2f}px vs Foot bottom: {foot_bottom:.2f}px")
        print(f"Cutoff amount: {foot_bottom - sticker_bottom:.2f}px")
        
        await browser.close()

asyncio.run(main())

