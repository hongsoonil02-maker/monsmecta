import os
import sys
import asyncio
from playwright.async_api import async_playwright

scripts_dir = r"c:\Users\master\monsmecta_landing\scripts"
sys.path.insert(0, scripts_dir)

import build_all_100ml_tight_labels as builder
from generate_all_30ml_labels import PRODUCTS
from statutory_effects_db import STATUTORY_EFFECTS_BY_ID

async def render_wc_samples():
    artifact_dir = r"C:\Users\master\.gemini\antigravity\brain\cacb210e-6377-4186-9128-20025d75e8f6"
    scratch_dir = r"c:\Users\master\monsmecta_landing\scratch"
    
    # 1. 헤파맥스 수채화 레드 팔레트 주입
    p_hepamax = None
    p_renal = None
    for p in PRODUCTS:
        if p["id"] == "hepamax":
            p_hepamax = p.copy()
        elif p["id"] == "urinary":
            p_renal = p.copy()
            
    # 헤파맥스 수채화 레드 (Watercolor Carmine / Ruby Red)
    p_hepamax["neon"] = "#f43f5e"
    p_hepamax["neon_sub"] = "#fb7185"
    p_hepamax["neon_pale"] = "#ffe4e6"
    p_hepamax["border"] = "#e11d48"
    p_hepamax["bg_gradient"] = (
        "radial-gradient(ellipse at 15% 20%, rgba(244, 63, 94, 0.45) 0%, transparent 55%), "
        "radial-gradient(ellipse at 85% 75%, rgba(225, 29, 72, 0.5) 0%, transparent 60%), "
        "radial-gradient(circle at 50% 50%, rgba(159, 18, 57, 0.65) 0%, transparent 75%), "
        "linear-gradient(135deg, #2b0610 0%, #1a0309 50%, #0d0104 100%)"
    )
    p_hepamax["top_bar"] = "linear-gradient(90deg, #be123c, #f43f5e, #fecdd3, #be123c)"
    
    # 레날디톡스 수채화 블루 (Watercolor Ocean / Cerulean Blue)
    p_renal["neon"] = "#38bdf8"
    p_renal["neon_sub"] = "#60a5fa"
    p_renal["neon_pale"] = "#e0f2fe"
    p_renal["border"] = "#0284c7"
    p_renal["bg_gradient"] = (
        "radial-gradient(ellipse at 15% 20%, rgba(56, 189, 248, 0.45) 0%, transparent 55%), "
        "radial-gradient(ellipse at 85% 75%, rgba(37, 99, 235, 0.55) 0%, transparent 60%), "
        "radial-gradient(circle at 50% 50%, rgba(29, 78, 216, 0.65) 0%, transparent 75%), "
        "linear-gradient(135deg, #071933 0%, #040e1f 50%, #020712 100%)"
    )
    p_renal["top_bar"] = "linear-gradient(90deg, #1d4ed8, #0ea5e9, #bae6fd, #1d4ed8)"

    html_hepamax = builder.render_tight_100ml_label_html(p_hepamax)
    html_renal = builder.render_tight_100ml_label_html(p_renal)
    
    # grid overlay를 부드러운 수채화 번짐 오버레이로 교체
    wc_overlay_css = """
        .grid-overlay {
            position: absolute;
            inset: 0;
            opacity: 0.35;
            background-image: 
                radial-gradient(ellipse at 25% 35%, rgba(255, 255, 255, 0.12) 0%, transparent 50%),
                radial-gradient(ellipse at 75% 65%, rgba(255, 255, 255, 0.08) 0%, transparent 60%);
            pointer-events: none;
            z-index: 1;
            mix-blend-mode: overlay;
        }
    """
    
    html_hepamax = html_hepamax.replace(".grid-overlay {", wc_overlay_css + "\n .old-grid-disabled {")
    html_renal = html_renal.replace(".grid-overlay {", wc_overlay_css + "\n .old-grid-disabled {")

    path_h = os.path.join(scratch_dir, "test_wc_hepamax_100ml.html")
    path_r = os.path.join(scratch_dir, "test_wc_renal_100ml.html")
    
    with open(path_h, "w", encoding="utf-8") as f:
        f.write(html_hepamax)
    with open(path_r, "w", encoding="utf-8") as f:
        f.write(html_renal)
        
    print("Rendered test HTML files.")

    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        page = await browser.new_page(viewport={"width": 1400, "height": 1000}, device_scale_factor=2)
        
        # 1. Hepamax
        await page.goto(f"file:///{path_h.replace(os.sep, '/')}")
        await page.wait_for_timeout(500)
        card_white = await page.query_selector("#card-white .label-sheet")
        if card_white:
            await card_white.screenshot(path=os.path.join(artifact_dir, "wc_hepamax_red_white_card.png"))
        card_dark = await page.query_selector("#card-dark .label-sheet")
        if card_dark:
            await card_dark.screenshot(path=os.path.join(artifact_dir, "wc_hepamax_red_dark_card.png"))
            
        # 2. Renal Detox
        await page.goto(f"file:///{path_r.replace(os.sep, '/')}")
        await page.wait_for_timeout(500)
        card_white = await page.query_selector("#card-white .label-sheet")
        if card_white:
            await card_white.screenshot(path=os.path.join(artifact_dir, "wc_renal_blue_white_card.png"))
        card_dark = await page.query_selector("#card-dark .label-sheet")
        if card_dark:
            await card_dark.screenshot(path=os.path.join(artifact_dir, "wc_renal_blue_dark_card.png"))

        await browser.close()
        
    print("Watercolor screenshots generated successfully!")

if __name__ == "__main__":
    asyncio.run(render_wc_samples())

