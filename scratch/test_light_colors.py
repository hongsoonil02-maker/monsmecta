import asyncio
from playwright.async_api import async_playwright
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Let's test color palettes for Hepamax and Renal Detox:
# Hepamax:
# Current: Deep Orange (neon: #ea580c, bg: #3d1406)
# Light Var 1: Bright Soft Orange / Peach (neon: #fb923c, neon_sub: #fdba74, border: #f97316, bg: #261205)
# Light Var 2: Pastel Light Amber (neon: #f59e0b, neon_sub: #fcd34d, border: #d97706, bg: #1c1404)
# Light Var 3: Apricot Light Coral (neon: #ff8a65, neon_sub: #ffccbc, border: #ff7043, bg: #24100b)

# Renal Detox:
# Current: Deep Blue (neon: #3b82f6, bg: #0b203d)
# Light Var 1: Sky / Cerulean Blue (neon: #38bdf8, neon_sub: #7dd3fc, border: #0284c7, bg: #06192a)
# Light Var 2: Soft Pastel Ice Blue (neon: #60a5fa, neon_sub: #93c5fd, border: #3b82f6, bg: #0b1a30)
# Light Var 3: Light Cyan Blue (neon: #22d3ee, neon_sub: #67e8f9, border: #06b6d4, bg: #041c24)

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1400, "height": 1000})

        # Load Hepamax
        with open('public/assets/labels/02_몬스멕타_헤파맥스_100ml_라벨.html', encoding='utf-8') as f:
            hep_html = f.read()

        # Hepamax Light 1: Bright Soft Orange / Apricot
        # Replace neon colors
        # Old: #ea580c, sub: #fb923c, pale: #fed7aa, border: #c2410c, bg: #3d1406
        hep_l1 = hep_html.replace('#ea580c', '#fb923c')\
                         .replace('#c2410c', '#f97316')\
                         .replace('#3d1406', '#221107')\
                         .replace('#230b02', '#140803')\
                         .replace('#150601', '#0b0401')
        await page.set_content(hep_l1)
        await page.wait_for_load_state("networkidle")
        await page.locator("#card-white .col-left").screenshot(path="scratch/color_hep_l1_white_front.png")
        await page.locator("#card-dark .label-sheet").screenshot(path="scratch/color_hep_l1_dark_full.png")

        # Hepamax Light 2: Soft Coral Peach
        hep_l2 = hep_html.replace('#ea580c', '#ff7a45')\
                         .replace('#fb923c', '#ffa39e')\
                         .replace('#fed7aa', '#ffd8d2')\
                         .replace('#c2410c', '#fa541c')\
                         .replace('#3d1406', '#260e09')
        await page.set_content(hep_l2)
        await page.wait_for_load_state("networkidle")
        await page.locator("#card-white .col-left").screenshot(path="scratch/color_hep_l2_white_front.png")

        # Load Renal Detox
        with open('public/assets/labels/03_몬스멕타_레날_디톡스_100ml_라벨.html', encoding='utf-8') as f:
            renal_html = f.read()

        # Renal Light 1: Sky Blue / Soft Azure (neon: #38bdf8, sub: #7dd3fc, border: #0284c7)
        renal_l1 = renal_html.replace('#3b82f6', '#38bdf8')\
                             .replace('#2563eb', '#0284c7')\
                             .replace('#1d4ed8', '#0369a1')\
                             .replace('#60a5fa', '#7dd3fc')\
                             .replace('#bfdbfe', '#e0f2fe')\
                             .replace('#0b203d', '#082136')\
                             .replace('#06152a', '#041524')\
                             .replace('#030c18', '#020d17')
        await page.set_content(renal_l1)
        await page.wait_for_load_state("networkidle")
        await page.locator("#card-white .col-left").screenshot(path="scratch/color_renal_l1_white_front.png")
        await page.locator("#card-dark .label-sheet").screenshot(path="scratch/color_renal_l1_dark_full.png")

        # Renal Light 2: Soft Pastel Ice Blue (neon: #60a5fa, sub: #93c5fd)
        renal_l2 = renal_html.replace('#3b82f6', '#60a5fa')\
                             .replace('#2563eb', '#3b82f6')\
                             .replace('#60a5fa', '#93c5fd')\
                             .replace('#0b203d', '#0d1b33')
        await page.set_content(renal_l2)
        await page.wait_for_load_state("networkidle")
        await page.locator("#card-white .col-left").screenshot(path="scratch/color_renal_l2_white_front.png")

        await browser.close()
        print("Done capturing color variations!")

asyncio.run(main())

