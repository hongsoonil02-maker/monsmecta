import os
import sys
import asyncio
from playwright.async_api import async_playwright

scripts_dir = r"c:\Users\master\monsmecta_landing\scripts"
sys.path.insert(0, scripts_dir)

import build_all_100ml_tight_labels as builder
from generate_all_30ml_labels import PRODUCTS

async def render_comparison_showcase():
    artifact_dir = r"C:\Users\master\.gemini\antigravity\brain\cacb210e-6377-4186-9128-20025d75e8f6"
    scratch_dir = r"c:\Users\master\monsmecta_landing\scratch"
    
    p_hepamax = None
    p_renal = None
    for p in PRODUCTS:
        if p["id"] == "hepamax": p_hepamax = p.copy()
        elif p["id"] == "urinary": p_renal = p.copy()
        
    # Styles to compare:
    # 1. Option 1: Deep Luminous Watercolor (풍부하고 맑은 딥 잉크 수채화 - 프리미엄 다크형)
    # 2. Option 2: Soft Vivid Watercolor (물기가 촉촉하게 번지는 소프트 수채화 - 채도 높고 맑은형)
    # 3. Option 3: Pure Watercolor Canvas (화이트 캔버스에 맑은 수채화가 번진 내추럴 아트형)
    
    variations = [
        {
            "name": "1_deep_ink",
            "title_tag": "1. 딥 잉크 수채화 (Deep Luminous Wash)",
            "desc": "짙은 밤하늘/잉크에 맑은 루비 레드와 코발트 블루가 은은하게 번지는 프리미엄 스타일",
            # Hepamax
            "h_neon": "#f43f5e",
            "h_border": "#e11d48",
            "h_bg": "radial-gradient(circle at 20% 25%, rgba(244, 63, 94, 0.45) 0%, transparent 55%), radial-gradient(circle at 80% 75%, rgba(225, 29, 72, 0.5) 0%, transparent 60%), linear-gradient(135deg, #2e0612 0%, #170208 50%, #0d0104 100%)",
            "h_top": "linear-gradient(90deg, #be123c, #f43f5e, #fecdd3, #be123c)",
            # Renal
            "r_neon": "#38bdf8",
            "r_border": "#0284c7",
            "r_bg": "radial-gradient(circle at 20% 25%, rgba(56, 189, 248, 0.45) 0%, transparent 55%), radial-gradient(circle at 80% 75%, rgba(37, 99, 235, 0.55) 0%, transparent 60%), linear-gradient(135deg, #071933 0%, #040e1f 50%, #020712 100%)",
            "r_top": "linear-gradient(90deg, #1d4ed8, #0ea5e9, #bae6fd, #1d4ed8)",
            "extra_css": ""
        },
        {
            "name": "2_soft_vivid",
            "title_tag": "2. 소프트 비비드 수채화 (Soft Vivid Bloom)",
            "desc": "물감이 화사하고 맑게 물드는 생동감 넘치는 맑은 수채화 스타일 (가장 시인성 우수)",
            # Hepamax
            "h_neon": "#fb7185",
            "h_border": "#f43f5e",
            "h_bg": "radial-gradient(circle at 25% 20%, rgba(251, 113, 133, 0.7) 0%, transparent 50%), radial-gradient(circle at 80% 75%, rgba(225, 29, 72, 0.75) 0%, transparent 60%), radial-gradient(circle at 50% 50%, rgba(190, 18, 60, 0.85) 0%, transparent 75%), linear-gradient(145deg, #4c0519 0%, #29030d 50%, #150106 100%)",
            "h_top": "linear-gradient(90deg, #e11d48, #fb7185, #ffe4e6, #e11d48)",
            # Renal
            "r_neon": "#38bdf8",
            "r_border": "#0ea5e9",
            "r_bg": "radial-gradient(circle at 25% 20%, rgba(56, 189, 248, 0.7) 0%, transparent 50%), radial-gradient(circle at 80% 75%, rgba(37, 99, 235, 0.75) 0%, transparent 60%), radial-gradient(circle at 50% 50%, rgba(29, 78, 216, 0.85) 0%, transparent 75%), linear-gradient(145deg, #0c2a55 0%, #061730 50%, #020a17 100%)",
            "r_top": "linear-gradient(90deg, #0284c7, #38bdf8, #e0f2fe, #0284c7)",
            "extra_css": ""
        },
        {
            "name": "3_canvas_wash",
            "title_tag": "3. 맑은 수채화지 캔버스 (Pure Watercolor Canvas)",
            "desc": "흰색 수채화지에 맑은 레드와 블루 물감이 붓터치로 스며든 밝고 화사한 내추럴 갤러리 스타일",
            # Hepamax
            "h_neon": "#be123c",
            "h_border": "#e11d48",
            "h_bg": "radial-gradient(circle at 20% 20%, rgba(251, 113, 133, 0.85) 0%, transparent 50%), radial-gradient(circle at 85% 75%, rgba(244, 63, 94, 0.75) 0%, transparent 55%), linear-gradient(145deg, #fff1f2 0%, #ffe4e6 45%, #fecdd3 100%)",
            "h_top": "linear-gradient(90deg, #f43f5e, #fb7185, #be123c, #f43f5e)",
            # Renal
            "r_neon": "#0369a1",
            "r_border": "#0284c7",
            "r_bg": "radial-gradient(circle at 20% 20%, rgba(125, 211, 252, 0.85) 0%, transparent 50%), radial-gradient(circle at 85% 75%, rgba(56, 189, 248, 0.75) 0%, transparent 55%), linear-gradient(145deg, #f0f9ff 0%, #e0f2fe 45%, #bae6fd 100%)",
            "r_top": "linear-gradient(90deg, #0284c7, #38bdf8, #0369a1, #0284c7)",
            "extra_css": """
                #card-white .col-left { color: #1c1917 !important; }
                #card-white .col-left .main-title, #card-white .col-left .t-main { color: #000000 !important; }
                #card-white .col-left .sub-desc, #card-white .col-left .vet-badge { color: #334155 !important; }
                #card-white .col-left .eff-item { color: #0f172a !important; font-weight: 700 !important; }
                #card-white .col-left .ing-table { background: rgba(255,255,255,0.7) !important; border-color: rgba(0,0,0,0.12) !important; }
                #card-white .col-left .ing-head { color: #0f172a !important; font-weight: 800 !important; }
                #card-white .col-left .ing-row { color: #1e293b !important; }
                #card-white .col-left .foot-pill { background: rgba(255,255,255,0.8) !important; color: #0f172a !important; border-color: rgba(0,0,0,0.15) !important; }
            """
        }
    ]

    # Generate an integrated showcase HTML
    showcase_html = """<!DOCTYPE html>
    <html lang="ko">
    <head>
    <meta charset="UTF-8">
    <title>몬스멕타 헤파맥스(레드) & 레날디톡스(블루) 수채화 스타일 종합 비교</title>
    <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;600;700;800;900&family=Orbitron:wght@700;900&display=swap" rel="stylesheet">
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            background: #090d16;
            color: #f8fafc;
            font-family: 'Noto Sans KR', sans-serif;
            padding: 40px 20px;
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 50px;
        }
        h1 { font-size: 26px; font-weight: 900; letter-spacing: -0.02em; }
        .section-box {
            display: flex;
            flex-direction: column;
            gap: 20px;
            background: #111827;
            border: 1px solid #1f2937;
            border-radius: 16px;
            padding: 24px;
            width: 1240px;
            box-shadow: 0 15px 35px rgba(0,0,0,0.6);
        }
        .sec-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 1px solid #374151;
            padding-bottom: 12px;
        }
        .sec-title { font-size: 19px; font-weight: 800; }
        .sec-desc { font-size: 13.5px; color: #9ca3af; }
        .cards-row {
            display: flex;
            justify-content: space-between;
            gap: 25px;
        }
        .card-container {
            display: flex;
            flex-direction: column;
            gap: 8px;
            align-items: center;
        }
        .card-container span.card-lbl {
            font-size: 14px;
            font-weight: 800;
            color: #e2e8f0;
        }
    </style>
    </head>
    <body>
    <h1>몬스멕타 헤파맥스(레드) & 레날디톡스(블루) 수채화(Watercolor) 스타일 3대 시안 비교</h1>
    """

    for var in variations:
        # Render Hepamax HTML
        ph = p_hepamax.copy()
        ph["neon"] = var["h_neon"]
        ph["neon_sub"] = var["h_neon"]
        ph["border"] = var["h_border"]
        ph["bg_gradient"] = var["h_bg"]
        ph["top_bar"] = var["h_top"]
        html_h = builder.render_tight_100ml_label_html(ph)
        
        # Render Renal HTML
        pr = p_renal.copy()
        pr["neon"] = var["r_neon"]
        pr["neon_sub"] = var["r_neon"]
        pr["border"] = var["r_border"]
        pr["bg_gradient"] = var["r_bg"]
        pr["top_bar"] = var["r_top"]
        html_r = builder.render_tight_100ml_label_html(pr)
        
        # Save individual htmls for rendering
        path_h = os.path.join(scratch_dir, f"showcase_{var['name']}_hepamax.html")
        path_r = os.path.join(scratch_dir, f"showcase_{var['name']}_renal.html")
        
        if var["extra_css"]:
            html_h = html_h.replace("</style>", var["extra_css"] + "\n</style>")
            html_r = html_r.replace("</style>", var["extra_css"] + "\n</style>")
            
        with open(path_h, "w", encoding="utf-8") as f:
            f.write(html_h)
        with open(path_r, "w", encoding="utf-8") as f:
            f.write(html_r)

    print("Variation HTMLs saved.")
    
    # Now use Playwright to capture white-card screenshots of each variation
    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        page = await browser.new_page(viewport={"width": 1400, "height": 1000}, device_scale_factor=2)
        
        for var in variations:
            # Hepamax
            p_h = os.path.join(scratch_dir, f"showcase_{var['name']}_hepamax.html")
            await page.goto(f"file:///{p_h.replace(os.sep, '/')}")
            await page.wait_for_timeout(400)
            card = await page.query_selector("#card-white .label-sheet")
            if card:
                await card.screenshot(path=os.path.join(artifact_dir, f"showcase_{var['name']}_hepamax.png"))
                
            # Renal
            p_r = os.path.join(scratch_dir, f"showcase_{var['name']}_renal.html")
            await page.goto(f"file:///{p_r.replace(os.sep, '/')}")
            await page.wait_for_timeout(400)
            card = await page.query_selector("#card-white .label-sheet")
            if card:
                await card.screenshot(path=os.path.join(artifact_dir, f"showcase_{var['name']}_renal.png"))
                
        await browser.close()
        
    print("All showcase captures completed!")

if __name__ == "__main__":
    asyncio.run(render_comparison_showcase())

