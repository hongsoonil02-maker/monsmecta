import asyncio
from playwright.async_api import async_playwright
import os
from PIL import Image

ARTIFACT_DIR = r'C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6'

FILES = [
    (
        'public/assets/labels/01_몬스멕타_100ml_118x76mm.html',
        'verify_01_no_chicken_full.png',
        'crop_01_no_chicken_20261215.png',
    ),
    (
        'public/assets/labels/02_몬스멕타_헤파맥스_100ml_118x76mm.html',
        'verify_02_no_chicken_full.png',
        'crop_02_no_chicken_20261215.png',
    ),
    (
        'public/assets/labels/03_몬스멕타_레날_디톡스_100ml_118x76mm.html',
        'verify_03_no_chicken_full.png',
        'crop_03_no_chicken_20261215.png',
    ),
]


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1600, "height": 1000})

        for rel_path, full_name, crop_name in FILES:
            abs_path = os.path.abspath(rel_path)
            url = f'file:///{abs_path.replace(os.sep, "/")}'
            await page.goto(url)
            await page.wait_for_timeout(800)

            full_out = os.path.join(ARTIFACT_DIR, full_name)
            await page.screenshot(path=full_out, full_page=True)

            # Crop the right panel of the first label (원료명칭 + 하단 제조일자 바 포함)
            im = Image.open(full_out)
            w, h = im.size
            # In 1600px viewport, label is centered, right panel is around x: 50%~82%, y: 12%~46%
            crop = im.crop((int(w * 0.50), int(h * 0.12), int(w * 0.82), int(h * 0.46)))
            crop_out = os.path.join(ARTIFACT_DIR, crop_name)
            crop.save(crop_out)
            print(f'Saved {crop_out} ({crop.size})')

        await browser.close()


if __name__ == '__main__':
    asyncio.run(main())
