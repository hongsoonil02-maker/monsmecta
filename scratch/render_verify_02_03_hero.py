import asyncio
from playwright.async_api import async_playwright
import os
from PIL import Image

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1600, "height": 1000})

        # 1. Hepamax 100ml
        path_02 = os.path.abspath('public/assets/labels/02_몬스멕타_헤파맥스_100ml_118x76mm.html')
        await page.goto(f'file:///{path_02.replace(os.sep, "/")}')
        await page.wait_for_timeout(1000)
        out_02 = 'C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/verify_02_hepamax_full.png'
        await page.screenshot(path=out_02, full_page=True)

        # 2. Renal Detox 100ml
        path_03 = os.path.abspath('public/assets/labels/03_몬스멕타_레날_디톡스_100ml_118x76mm.html')
        await page.goto(f'file:///{path_03.replace(os.sep, "/")}')
        await page.wait_for_timeout(1000)
        out_03 = 'C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/verify_03_renal_full.png'
        await page.screenshot(path=out_03, full_page=True)

        await browser.close()

    # Crop hero center area
    # In 118x76mm (rendered around center), let's inspect element or crop center
    im2 = Image.open(out_02)
    w2, h2 = im2.size
    # crop center hero
    crop2 = im2.crop((int(w2*0.30), int(h2*0.08), int(w2*0.70), int(h2*0.48)))
    crop2.save('C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/crop_hero_02_hepamax_white.png')

    im3 = Image.open(out_03)
    w3, h3 = im3.size
    crop3 = im3.crop((int(w3*0.30), int(h3*0.08), int(w3*0.70), int(h3*0.48)))
    crop3.save('C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/crop_hero_03_renal_white.png')
    print("Screenshots and crops saved successfully.")

if __name__ == '__main__':
    asyncio.run(main())
