import asyncio
import os
from playwright.async_api import async_playwright

async def generate_comparison_board():
    artifact_dir = r"C:\Users\master\.gemini\antigravity\brain\cacb210e-6377-4186-9128-20025d75e8f6"
    scratch_dir = r"c:\Users\master\monsmecta_landing\scratch"
    board_html_path = os.path.join(scratch_dir, "watercolor_comparison_board.html")
    
    html = f"""<!DOCTYPE html>
    <html lang="ko">
    <head>
    <meta charset="UTF-8">
    <title>수채화 스타일 비교 보드</title>
    <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@500;700;800;900&display=swap" rel="stylesheet">
    <style>
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            background: #0f172a;
            color: #f8fafc;
            font-family: 'Noto Sans KR', sans-serif;
            padding: 35px 25px;
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 30px;
            width: 1400px;
        }}
        .header {{
            text-align: center;
            display: flex;
            flex-direction: column;
            gap: 8px;
        }}
        h1 {{ font-size: 26px; font-weight: 900; color: #ffffff; letter-spacing: -0.02em; }}
        p.desc {{ font-size: 15px; color: #94a3b8; }}
        
        .row-option {{
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 14px;
            padding: 20px;
            width: 100%;
            display: flex;
            flex-direction: column;
            gap: 14px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.4);
        }}
        .opt-title {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding-bottom: 10px;
            border-bottom: 1px solid #334155;
        }}
        .opt-title h2 {{ font-size: 17px; font-weight: 800; }}
        .opt-badge {{
            font-size: 12px;
            font-weight: 700;
            padding: 4px 10px;
            border-radius: 6px;
        }}
        .labels-pair {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
        }}
        .label-wrap {{
            display: flex;
            flex-direction: column;
            gap: 6px;
            align-items: center;
        }}
        .label-wrap span.lbl-tag {{
            font-size: 13px;
            font-weight: 800;
            color: #cbd5e1;
        }}
        .label-wrap img {{
            width: 100%;
            border-radius: 4px;
            box-shadow: 0 8px 20px rgba(0,0,0,0.5);
        }}
    </style>
    </head>
    <body>
        <div class="header">
            <h1>몬스멕타 헤파맥스(레드) & 레날디톡스(블루) 수채화(Watercolor) 3대 스타일 비교</h1>
            <p class="desc">사용자 요청: "헤파맥스는 레드, 레날디톡스는 블루 / 수채화같은 느낌" 3가지 해석 시안</p>
        </div>
        
        <!-- 옵션 1 -->
        <div class="row-option">
            <div class="opt-title">
                <h2>[시안 1] 딥 잉크 수채화 (Deep Luminous Watercolor)</h2>
                <span class="opt-badge" style="background:#be123c; color:#fff;">중후하고 맑은 잉크 워시 &bull; 프리미엄 제약 톤</span>
            </div>
            <div class="labels-pair">
                <div class="label-wrap">
                    <span class="lbl-tag">헤파맥스 100ml (카민 레드 잉크 워시)</span>
                    <img src="file:///{artifact_dir.replace(os.sep, '/')}/showcase_1_deep_ink_hepamax.png">
                </div>
                <div class="label-wrap">
                    <span class="lbl-tag">레날 디톡스 100ml (코발트 블루 잉크 워시)</span>
                    <img src="file:///{artifact_dir.replace(os.sep, '/')}/showcase_1_deep_ink_renal.png">
                </div>
            </div>
        </div>

        <!-- 옵션 2 (추천) -->
        <div class="row-option" style="border: 2px solid #38bdf8; background:#162032;">
            <div class="opt-title">
                <h2 style="color:#38bdf8;">[시안 2 - 추천] 소프트 비비드 수채화 (Soft Vivid Bloom Watercolor)</h2>
                <span class="opt-badge" style="background:#0284c7; color:#fff;">물기가 촉촉하게 번지는 맑은 수채화 &bull; 시인성 & 감성 최고</span>
            </div>
            <div class="labels-pair">
                <div class="label-wrap">
                    <span class="lbl-tag" style="color:#fb7185;">헤파맥스 100ml (맑은 수채화 루비 카민 레드)</span>
                    <img src="file:///{artifact_dir.replace(os.sep, '/')}/showcase_2_soft_vivid_hepamax.png">
                </div>
                <div class="label-wrap">
                    <span class="lbl-tag" style="color:#38bdf8;">레날 디톡스 100ml (맑은 수채화 세룰리안 오션 블루)</span>
                    <img src="file:///{artifact_dir.replace(os.sep, '/')}/showcase_2_soft_vivid_renal.png">
                </div>
            </div>
        </div>

        <!-- 옵션 3 -->
        <div class="row-option">
            <div class="opt-title">
                <h2>[시안 3] 맑은 수채화지 캔버스 (Pure Watercolor Canvas)</h2>
                <span class="opt-badge" style="background:#f43f5e; color:#fff;">화이트 캔버스에 맑은 붓터치가 스며든 내추럴 아트 톤</span>
            </div>
            <div class="labels-pair">
                <div class="label-wrap">
                    <span class="lbl-tag">헤파맥스 100ml (파스텔 로즈 수채화 캔버스)</span>
                    <img src="file:///{artifact_dir.replace(os.sep, '/')}/showcase_3_canvas_wash_hepamax.png">
                </div>
                <div class="label-wrap">
                    <span class="lbl-tag">레날 디톡스 100ml (아이스 세룰리안 수채화 캔버스)</span>
                    <img src="file:///{artifact_dir.replace(os.sep, '/')}/showcase_3_canvas_wash_renal.png">
                </div>
            </div>
        </div>
    </body>
    </html>
    """
    
    with open(board_html_path, "w", encoding="utf-8") as f:
        f.write(html)
        
    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        page = await browser.new_page(viewport={"width": 1450, "height": 1800}, device_scale_factor=1.5)
        await page.goto(f"file:///{board_html_path.replace(os.sep, '/')}")
        await page.wait_for_timeout(600)
        await page.screenshot(path=os.path.join(artifact_dir, "watercolor_comparison_board.png"), full_page=True)
        await browser.close()
        
    print("Comparison board rendered and captured!")

if __name__ == "__main__":
    asyncio.run(generate_comparison_board())

