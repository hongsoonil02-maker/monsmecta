import asyncio
from playwright.async_api import async_playwright
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1400, "height": 1000})

        # Load Hepamax
        with open('public/assets/labels/02_몬스멕타_헤파맥스_100ml_라벨.html', encoding='utf-8') as f:
            hep_deep_html = f.read()

        # Hepamax Light Palette
        # Light Orange: neon=#fb923c, neon_sub=#fdba74, neon_pale=#ffedd5, border=#f97316
        # Background gradient: softer, lighter warm tones
        hep_light_html = hep_deep_html.replace('#ea580c', '#fb923c')\
                                      .replace('#c2410c', '#f97316')\
                                      .replace('#3d1406', '#2a1408')\
                                      .replace('#230b02', '#1a0c05')\
                                      .replace('#150601', '#100703')\
                                      .replace('#fed7aa', '#ffedd5')

        # Load Renal Detox
        with open('public/assets/labels/03_몬스멕타_레날_디톡스_100ml_라벨.html', encoding='utf-8') as f:
            renal_deep_html = f.read()

        # Renal Detox Light Palette
        # Light Blue: neon=#38bdf8 (Sky blue), neon_sub=#7dd3fc, neon_pale=#e0f2fe, border=#0284c7
        # Background gradient: lighter navy / slate blue
        renal_light_html = renal_deep_html.replace('#3b82f6', '#38bdf8')\
                                          .replace('#2563eb', '#0284c7')\
                                          .replace('#1d4ed8', '#0369a1')\
                                          .replace('#60a5fa', '#7dd3fc')\
                                          .replace('#bfdbfe', '#e0f2fe')\
                                          .replace('#0b203d', '#0b2642')\
                                          .replace('#06152a', '#06192d')\
                                          .replace('#030c18', '#03101e')

        # Render Deep Hepamax
        await page.set_content(hep_deep_html)
        await page.wait_for_load_state("networkidle")
        await page.locator("#card-white .label-sheet").screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/compare_hepamax_deep.png")

        # Render Light Hepamax
        await page.set_content(hep_light_html)
        await page.wait_for_load_state("networkidle")
        await page.locator("#card-white .label-sheet").screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/compare_hepamax_light.png")

        # Render Deep Renal
        await page.set_content(renal_deep_html)
        await page.wait_for_load_state("networkidle")
        await page.locator("#card-white .label-sheet").screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/compare_renal_deep.png")

        # Render Light Renal
        await page.set_content(renal_light_html)
        await page.wait_for_load_state("networkidle")
        await page.locator("#card-white .label-sheet").screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/compare_renal_light.png")

        # Also capture Dark cards
        await page.set_content(hep_light_html)
        await page.wait_for_load_state("networkidle")
        await page.locator("#card-dark .label-sheet").screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/compare_hepamax_light_darkcard.png")

        await page.set_content(renal_light_html)
        await page.wait_for_load_state("networkidle")
        await page.locator("#card-dark .label-sheet").screenshot(path="C:/Users/master/.gemini/antigravity/brain/cacb210e-6377-4186-9128-20025d75e8f6/compare_renal_light_darkcard.png")

        await browser.close()
        print("Done rendering all comparison screenshots!")

asyncio.run(main())

