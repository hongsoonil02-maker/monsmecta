import os
import asyncio
from playwright.async_api import async_playwright

# Test HTML generator for Watercolor Hepamax (Red) and Renal Detox (Blue)
test_html_path = r"C:\Users\master\monsmecta_landing\scratch\test_watercolor.html"

html_content = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<title>수채화 스타일 비교 테스트 (헤파맥스 레드 vs 레날디톡스 블루)</title>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;600;700;800;900&family=Orbitron:wght@700;900&display=swap" rel="stylesheet">
<style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
        background: #0b0f19;
        font-family: 'Noto Sans KR', sans-serif;
        color: #fff;
        padding: 40px 20px;
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 40px;
    }
    h1 { font-size: 24px; color: #f8fafc; font-weight: 800; margin-bottom: 5px; }
    p.sub { font-size: 14px; color: #94a3b8; margin-bottom: 25px; }
    
    .compare-grid {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 30px;
        width: 1200px;
    }
    
    .sample-box {
        background: #151d2f;
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 20px;
        display: flex;
        flex-direction: column;
        gap: 15px;
    }
    
    .sample-title {
        font-size: 16px;
        font-weight: 800;
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding-bottom: 8px;
        border-bottom: 1px solid #334155;
    }
    .badge {
        font-size: 11px;
        padding: 3px 8px;
        border-radius: 6px;
        font-weight: 700;
    }
    
    /* 110mm x 75mm label card container (scale down for preview) */
    .label-preview {
        width: 110mm;
        height: 75mm;
        border-radius: 4px;
        overflow: hidden;
        position: relative;
        display: flex;
        box-shadow: 0 10px 30px rgba(0,0,0,0.5);
    }
    
    /* Left Front Panel: 50mm */
    .front-panel {
        width: 50mm;
        height: 75mm;
        position: relative;
        padding: 2.5mm 3.0mm;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        color: #fff;
        overflow: hidden;
    }
    
    /* Right Legal Panel: 58mm (White Back) */
    .legal-panel-mock {
        flex: 1;
        height: 75mm;
        background: #ffffff;
        color: #000;
        padding: 2.5mm 2.5mm;
        font-size: 1.62mm;
        line-height: 1.3;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        border-left: 0.3mm solid rgba(0,0,0,0.1);
    }
    
    /* ============================================================
       WATERCOLOR STYLES
       ============================================================ */
    
    /* Option 1: Deep Ink Watercolor Wash (풍부하고 맑은 잉크 수채화) */
    .wash-red-deep {
        background: 
            radial-gradient(circle at 15% 20%, rgba(244, 63, 94, 0.45) 0%, transparent 50%),
            radial-gradient(circle at 85% 80%, rgba(225, 29, 72, 0.5) 0%, transparent 60%),
            radial-gradient(circle at 50% 50%, rgba(159, 18, 57, 0.7) 0%, transparent 75%),
            linear-gradient(135deg, #26050e 0%, #170208 50%, #0d0104 100%);
        border: 0.25mm solid #e11d48;
    }
    .wash-red-deep::before {
        content: '';
        position: absolute;
        inset: 0;
        background: 
            radial-gradient(ellipse at 40% 30%, rgba(251, 113, 133, 0.3) 0%, transparent 40%),
            radial-gradient(ellipse at 70% 60%, rgba(225, 29, 72, 0.25) 0%, transparent 50%);
        mix-blend-mode: screen;
        pointer-events: none;
    }

    .wash-blue-deep {
        background: 
            radial-gradient(circle at 15% 20%, rgba(56, 189, 248, 0.4) 0%, transparent 50%),
            radial-gradient(circle at 85% 80%, rgba(37, 99, 235, 0.55) 0%, transparent 60%),
            radial-gradient(circle at 50% 50%, rgba(29, 78, 216, 0.65) 0%, transparent 75%),
            linear-gradient(135deg, #071933 0%, #040e1f 50%, #020712 100%);
        border: 0.25mm solid #2563eb;
    }
    .wash-blue-deep::before {
        content: '';
        position: absolute;
        inset: 0;
        background: 
            radial-gradient(ellipse at 40% 30%, rgba(96, 165, 250, 0.35) 0%, transparent 40%),
            radial-gradient(ellipse at 70% 60%, rgba(37, 99, 235, 0.3) 0%, transparent 50%);
        mix-blend-mode: screen;
        pointer-events: none;
    }

    /* Option 2: Pure Watercolor Art Canvas (맑은 수채화지 캔버스 느낌) */
    .wash-red-canvas {
        background: 
            radial-gradient(circle at 15% 15%, rgba(244, 63, 94, 0.85) 0%, transparent 45%),
            radial-gradient(circle at 85% 75%, rgba(225, 29, 72, 0.9) 0%, transparent 55%),
            radial-gradient(ellipse at 50% 40%, rgba(251, 113, 133, 0.6) 0%, transparent 70%),
            linear-gradient(145deg, #fff5f5 0%, #ffe4e6 50%, #fecdd3 100%);
        color: #1c050b !important;
        border: 0.25mm solid #f43f5e;
    }
    
    .wash-blue-canvas {
        background: 
            radial-gradient(circle at 15% 15%, rgba(56, 189, 248, 0.8) 0%, transparent 45%),
            radial-gradient(circle at 85% 75%, rgba(37, 99, 235, 0.85) 0%, transparent 55%),
            radial-gradient(ellipse at 50% 40%, rgba(147, 197, 253, 0.6) 0%, transparent 70%),
            linear-gradient(145deg, #f0f9ff 0%, #e0f2fe 50%, #bae6fd 100%);
        color: #04142b !important;
        border: 0.25mm solid #0284c7;
    }

    /* Common Card Content Styling */
    .top-pill {
        display: flex;
        justify-content: space-between;
        align-items: center;
        border: 0.18mm solid rgba(255,255,255,0.4);
        padding: 0.4mm 1.5mm;
        border-radius: 999px;
        font-size: 1.45mm;
        font-weight: 800;
        background: rgba(0,0,0,0.25);
    }
    .wash-red-canvas .top-pill {
        border-color: rgba(225, 29, 72, 0.5);
        background: rgba(255,255,255,0.85);
        color: #9f1239;
    }
    .wash-blue-canvas .top-pill {
        border-color: rgba(2, 132, 199, 0.5);
        background: rgba(255,255,255,0.85);
        color: #0369a1;
    }
    
    .hero-center {
        text-align: center;
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 0.4mm;
        margin: 1mm 0;
    }
    .h-tag {
        font-size: 1.55mm;
        font-weight: 800;
        letter-spacing: -0.01em;
        opacity: 0.95;
    }
    .h-main {
        font-size: 5.6mm;
        font-weight: 900;
        letter-spacing: -0.03em;
        line-height: 1.05;
        text-shadow: 0 1px 4px rgba(0,0,0,0.6);
    }
    .h-sub {
        font-size: 4.0mm;
        font-weight: 900;
        letter-spacing: -0.02em;
        line-height: 1.05;
    }
    .h-en {
        font-family: 'Orbitron', sans-serif;
        font-size: 2.1mm;
        font-weight: 800;
        letter-spacing: 0.08em;
        margin-top: 0.3mm;
    }
    
    .red-glow { color: #fecdd3; text-shadow: 0 0 3mm rgba(244,63,94,0.6); }
    .blue-glow { color: #bae6fd; text-shadow: 0 0 3mm rgba(56,189,248,0.6); }
    
    .wash-red-canvas .h-main { color: #9f1239; text-shadow: none; }
    .wash-red-canvas .h-sub { color: #be123c; }
    .wash-red-canvas .h-en { color: #e11d48; }
    
    .wash-blue-canvas .h-main { color: #075985; text-shadow: none; }
    .wash-blue-canvas .h-sub { color: #0284c7; }
    .wash-blue-canvas .h-en { color: #0369a1; }

    .eff-box {
        border-radius: 0.8mm;
        padding: 0.8mm 1.2mm;
        font-size: 1.45mm;
        background: rgba(0,0,0,0.3);
        border: 0.18mm solid rgba(255,255,255,0.25);
        display: flex;
        flex-direction: column;
        gap: 0.4mm;
    }
    .wash-red-canvas .eff-box {
        background: rgba(255,255,255,0.8);
        border-color: rgba(225, 29, 72, 0.35);
        color: #1c050b;
    }
    .wash-blue-canvas .eff-box {
        background: rgba(255,255,255,0.8);
        border-color: rgba(2, 132, 199, 0.35);
        color: #04142b;
    }

    .ing-box {
        border-radius: 0.8mm;
        padding: 0.8mm 1.2mm;
        font-size: 1.42mm;
        background: rgba(0,0,0,0.35);
        border: 0.18mm solid rgba(255,255,255,0.2);
    }
    .wash-red-canvas .ing-box {
        background: rgba(255,255,255,0.85);
        border-color: rgba(225, 29, 72, 0.3);
        color: #1c050b;
    }
    .wash-blue-canvas .ing-box {
        background: rgba(255,255,255,0.85);
        border-color: rgba(2, 132, 199, 0.3);
        color: #04142b;
    }

    .btm-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-size: 1.35mm;
        font-weight: 800;
        padding-top: 0.3mm;
    }
</style>
</head>
<body>

<h1>몬스멕타 헤파맥스(레드) & 레날디톡스(블루) 수채화 스타일 시안</h1>
<p class="sub">수채화(Watercolor) 기법: 붓자국과 물감이 맑고 투명하게 번지는 레이어드 워시(Layered Wash) 효과</p>

<div class="compare-grid">

    <!-- [A1] 헤파맥스 - 딥 잉크 수채화 레드 -->
    <div class="sample-box">
        <div class="sample-title">
            <span>[시안 1-A] 헤파맥스 - 딥 잉크 수채화 레드</span>
            <span class="badge" style="background:#be123c; color:#fff;">Deep Watercolor Red</span>
        </div>
        <div class="label-preview">
            <div class="front-panel wash-red-deep">
                <div class="top-pill">
                    <span>🐱 S&J ADVANCED VET FORMULA</span>
                    <span>100ml</span>
                </div>
                <div class="hero-center">
                    <span class="h-tag">간 기능 보호 및 해독 활성화 보조제</span>
                    <span class="h-main">몬스멕타<span style="font-size:3.5mm;">™</span></span>
                    <span class="h-sub red-glow">헤파맥스</span>
                    <span class="h-en red-glow">MONSMECTA™ HEPAMAX</span>
                </div>
                <div class="eff-box">
                    <div style="font-weight:800; color:#fecdd3;">● 간 건강 개선 &bull; 체내 독소 배출</div>
                    <div style="font-weight:700; color:#ffe4e6;">● 지방간 개선 &bull; 항병력 증진</div>
                </div>
                <div class="ing-box">
                    <div style="display:flex; justify-content:space-between; font-weight:800; color:#fecdd3; border-bottom:0.15mm solid rgba(255,255,255,0.2); padding-bottom:0.3mm;">
                        <span>주요 성분량</span><span>본제 1L 기준</span>
                    </div>
                    <div style="display:flex; justify-content:space-between; padding-top:0.3mm;">
                        <span>Montmorillonite</span><span>고함량</span>
                    </div>
                    <div style="display:flex; justify-content:space-between;">
                        <span>Taurine (타우린)</span><span>200mg</span>
                    </div>
                </div>
                <div class="btm-row">
                    <span>S&J VET FORMULA &bull; 병원 처방</span>
                    <span style="background:rgba(225,29,72,0.4); padding:0.3mm 1mm; border-radius:0.4mm;">반려견&bull;반려묘</span>
                </div>
            </div>
            <div class="legal-panel-mock">
                <div style="display:flex; justify-content:space-between; font-weight:900; border-bottom:0.2mm solid #000; padding-bottom:0.4mm;">
                    <span>사료의 성분등록번호 :</span><span>제 XX9UY0145호</span>
                </div>
                <div style="border-top:0.18mm dashed #94a3b8; border-bottom:0.18mm dashed #94a3b8; padding:0.3mm 0; font-size:1.45mm;">
                    <div style="display:flex; justify-content:space-between;"><b>KR 특허청 상표출원</b><span>제40-2026-0140274호</span></div>
                    <div style="display:flex; justify-content:space-between;"><b>US 미국 USPTO 출원</b><span>App No. 50/041,096</span></div>
                </div>
                <div style="font-size:1.55mm; line-height:1.25;">
                    <b>사료의 종류/명칭 :</b> 보조사료/미생물제/<br>
                    <span style="margin-left:14.5mm;">바실러스 서브틸리스(액상)/반려동물</span>
                </div>
                <div style="font-size:1.55mm; line-height:1.25;">
                    <b>사용한 원료의 명칭 :</b> 바실러스 서브틸리스, 비타민A, 아세트산나트륨,<br>
                    <span style="margin-left:17mm;">프로피온산나트륨, 포도당, 몬모릴로나이트,</span><br>
                    <span style="margin-left:17mm;">타우린, D-소르비톨, L-라이신, 메티오닌, 정제수</span>
                </div>
                <div style="border:0.25mm solid #e11d48; background:#fff1f2; padding:0.4mm 0.8mm; border-radius:0.4mm; font-size:1.45mm;">
                    <b>용법 및 용량 : 1일 2~3회, 1회 2ml / 5kg 기준</b><br>
                    <span style="margin-left:10mm;">- 증상에 따라 조절 가능</span>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:1.35mm; font-weight:800; border-top:0.2mm solid #000; padding-top:0.4mm;">
                    <span>위탁판매: 에스엔제이 동물병원</span>
                    <span>100ml / 유통기한: 18개월</span>
                </div>
            </div>
        </div>
    </div>

    <!-- [A2] 레날디톡스 - 딥 잉크 수채화 블루 -->
    <div class="sample-box">
        <div class="sample-title">
            <span>[시안 1-B] 레날디톡스 - 딥 잉크 수채화 블루</span>
            <span class="badge" style="background:#1d4ed8; color:#fff;">Deep Watercolor Blue</span>
        </div>
        <div class="label-preview">
            <div class="front-panel wash-blue-deep">
                <div class="top-pill">
                    <span>🐱 S&J ADVANCED VET FORMULA</span>
                    <span>100ml</span>
                </div>
                <div class="hero-center">
                    <span class="h-tag">비뇨기 및 신장 건강 보조제</span>
                    <span class="h-main">몬스멕타<span style="font-size:3.5mm;">™</span></span>
                    <span class="h-sub blue-glow">레날 디톡스</span>
                    <span class="h-en blue-glow">MONSMECTA™ RENAL DETOX</span>
                </div>
                <div class="eff-box">
                    <div style="font-weight:800; color:#bae6fd;">● 요소 및 요독 배출 &bull; 인독실설페이트 제거</div>
                    <div style="font-weight:700; color:#e0f2fe;">● 신장 수치 안정화 &bull; 활력 증진</div>
                </div>
                <div class="ing-box">
                    <div style="display:flex; justify-content:space-between; font-weight:800; color:#bae6fd; border-bottom:0.15mm solid rgba(255,255,255,0.2); padding-bottom:0.3mm;">
                        <span>주요 성분량</span><span>본제 1L 기준</span>
                    </div>
                    <div style="display:flex; justify-content:space-between; padding-top:0.3mm;">
                        <span>Montmorillonite</span><span>고함량</span>
                    </div>
                    <div style="display:flex; justify-content:space-between;">
                        <span>Bifidobacterium longum</span><span>1.0 x 10¹¹ cfu</span>
                    </div>
                </div>
                <div class="btm-row">
                    <span>S&J VET FORMULA &bull; 병원 처방</span>
                    <span style="background:rgba(37,99,235,0.4); padding:0.3mm 1mm; border-radius:0.4mm;">반려견&bull;반려묘</span>
                </div>
            </div>
            <div class="legal-panel-mock">
                <div style="display:flex; justify-content:space-between; font-weight:900; border-bottom:0.2mm solid #000; padding-bottom:0.4mm;">
                    <span>사료의 성분등록번호 :</span><span>제 XX9UY0145호</span>
                </div>
                <div style="border-top:0.18mm dashed #94a3b8; border-bottom:0.18mm dashed #94a3b8; padding:0.3mm 0; font-size:1.45mm;">
                    <div style="display:flex; justify-content:space-between;"><b>KR 특허청 상표출원</b><span>제40-2026-0140274호</span></div>
                    <div style="display:flex; justify-content:space-between;"><b>US 미국 USPTO 출원</b><span>App No. 50/041,096</span></div>
                </div>
                <div style="font-size:1.55mm; line-height:1.25;">
                    <b>사료의 종류/명칭 :</b> 보조사료/미생물제/<br>
                    <span style="margin-left:14.5mm;">바실러스 서브틸리스(액상)/반려동물</span>
                </div>
                <div style="font-size:1.55mm; line-height:1.25;">
                    <b>사용한 원료의 명칭 :</b> 바실러스 서브틸리스, 비타민A, 아세트산 나트륨,<br>
                    <span style="margin-left:17mm;">프로피온산 나트륨, 포도당, 정제수</span>
                </div>
                <div style="border:0.25mm solid #0284c7; background:#f0f9ff; padding:0.4mm 0.8mm; border-radius:0.4mm; font-size:1.45mm;">
                    <b>용법 및 용량 : 1일 2~3회, 1회 2ml / 5kg 기준</b><br>
                    <span style="margin-left:10mm;">- 증상에 따라 조절 가능</span>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:1.35mm; font-weight:800; border-top:0.2mm solid #000; padding-top:0.4mm;">
                    <span>위탁판매: 에스엔제이 동물병원</span>
                    <span>100ml / 유통기한: 18개월</span>
                </div>
            </div>
        </div>
    </div>

    <!-- [B1] 헤파맥스 - 맑은 수채화 캔버스 레드 -->
    <div class="sample-box">
        <div class="sample-title">
            <span>[시안 2-A] 헤파맥스 - 맑은 수채화 캔버스 레드</span>
            <span class="badge" style="background:#f43f5e; color:#fff;">Watercolor Canvas Red</span>
        </div>
        <div class="label-preview">
            <div class="front-panel wash-red-canvas">
                <div class="top-pill">
                    <span>🐱 S&J ADVANCED VET FORMULA</span>
                    <span>100ml</span>
                </div>
                <div class="hero-center">
                    <span class="h-tag" style="color:#881337;">간 기능 보호 및 해독 활성화 보조제</span>
                    <span class="h-main">몬스멕타<span style="font-size:3.5mm;">™</span></span>
                    <span class="h-sub">헤파맥스</span>
                    <span class="h-en">MONSMECTA™ HEPAMAX</span>
                </div>
                <div class="eff-box">
                    <div style="font-weight:800; color:#881337;">● 간 건강 개선 &bull; 체내 독소 배출</div>
                    <div style="font-weight:700; color:#9f1239;">● 지방간 개선 &bull; 항병력 증진</div>
                </div>
                <div class="ing-box">
                    <div style="display:flex; justify-content:space-between; font-weight:800; color:#881337; border-bottom:0.15mm solid rgba(225,29,72,0.3); padding-bottom:0.3mm;">
                        <span>주요 성분량</span><span>본제 1L 기준</span>
                    </div>
                    <div style="display:flex; justify-content:space-between; padding-top:0.3mm; font-weight:700;">
                        <span>Montmorillonite</span><span>고함량</span>
                    </div>
                    <div style="display:flex; justify-content:space-between; font-weight:700;">
                        <span>Taurine (타우린)</span><span>200mg</span>
                    </div>
                </div>
                <div class="btm-row" style="color:#881337;">
                    <span>S&J VET FORMULA &bull; 병원 처방</span>
                    <span style="background:rgba(225,29,72,0.15); border:0.15mm solid rgba(225,29,72,0.3); padding:0.3mm 1mm; border-radius:0.4mm;">반려견&bull;반려묘</span>
                </div>
            </div>
            <div class="legal-panel-mock">
                <div style="display:flex; justify-content:space-between; font-weight:900; border-bottom:0.2mm solid #000; padding-bottom:0.4mm;">
                    <span>사료의 성분등록번호 :</span><span>제 XX9UY0145호</span>
                </div>
                <div style="border-top:0.18mm dashed #94a3b8; border-bottom:0.18mm dashed #94a3b8; padding:0.3mm 0; font-size:1.45mm;">
                    <div style="display:flex; justify-content:space-between;"><b>KR 특허청 상표출원</b><span>제40-2026-0140274호</span></div>
                    <div style="display:flex; justify-content:space-between;"><b>US 미국 USPTO 출원</b><span>App No. 50/041,096</span></div>
                </div>
                <div style="font-size:1.55mm; line-height:1.25;">
                    <b>사료의 종류/명칭 :</b> 보조사료/미생물제/<br>
                    <span style="margin-left:14.5mm;">바실러스 서브틸리스(액상)/반려동물</span>
                </div>
                <div style="font-size:1.55mm; line-height:1.25;">
                    <b>사용한 원료의 명칭 :</b> 바실러스 서브틸리스, 비타민A, 아세트산나트륨,<br>
                    <span style="margin-left:17mm;">프로피온산나트륨, 포도당, 몬모릴로나이트,</span><br>
                    <span style="margin-left:17mm;">타우린, D-소르비톨, L-라이신, 메티오닌, 정제수</span>
                </div>
                <div style="border:0.25mm solid #e11d48; background:#fff1f2; padding:0.4mm 0.8mm; border-radius:0.4mm; font-size:1.45mm;">
                    <b>용법 및 용량 : 1일 2~3회, 1회 2ml / 5kg 기준</b><br>
                    <span style="margin-left:10mm;">- 증상에 따라 조절 가능</span>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:1.35mm; font-weight:800; border-top:0.2mm solid #000; padding-top:0.4mm;">
                    <span>위탁판매: 에스엔제이 동물병원</span>
                    <span>100ml / 유통기한: 18개월</span>
                </div>
            </div>
        </div>
    </div>

    <!-- [B2] 레날디톡스 - 맑은 수채화 캔버스 블루 -->
    <div class="sample-box">
        <div class="sample-title">
            <span>[시안 2-B] 레날디톡스 - 맑은 수채화 캔버스 블루</span>
            <span class="badge" style="background:#0284c7; color:#fff;">Watercolor Canvas Blue</span>
        </div>
        <div class="label-preview">
            <div class="front-panel wash-blue-canvas">
                <div class="top-pill">
                    <span>🐱 S&J ADVANCED VET FORMULA</span>
                    <span>100ml</span>
                </div>
                <div class="hero-center">
                    <span class="h-tag" style="color:#0369a1;">비뇨기 및 신장 건강 보조제</span>
                    <span class="h-main">몬스멕타<span style="font-size:3.5mm;">™</span></span>
                    <span class="h-sub">레날 디톡스</span>
                    <span class="h-en">MONSMECTA™ RENAL DETOX</span>
                </div>
                <div class="eff-box">
                    <div style="font-weight:800; color:#0369a1;">● 요소 및 요독 배출 &bull; 인독실설페이트 제거</div>
                    <div style="font-weight:700; color:#075985;">● 신장 수치 안정화 &bull; 활력 증진</div>
                </div>
                <div class="ing-box">
                    <div style="display:flex; justify-content:space-between; font-weight:800; color:#0369a1; border-bottom:0.15mm solid rgba(2,132,199,0.3); padding-bottom:0.3mm;">
                        <span>주요 성분량</span><span>본제 1L 기준</span>
                    </div>
                    <div style="display:flex; justify-content:space-between; padding-top:0.3mm; font-weight:700;">
                        <span>Montmorillonite</span><span>고함량</span>
                    </div>
                    <div style="display:flex; justify-content:space-between; font-weight:700;">
                        <span>Bifidobacterium longum</span><span>1.0 x 10¹¹ cfu</span>
                    </div>
                </div>
                <div class="btm-row" style="color:#0369a1;">
                    <span>S&J VET FORMULA &bull; 병원 처방</span>
                    <span style="background:rgba(2,132,199,0.15); border:0.15mm solid rgba(2,132,199,0.3); padding:0.3mm 1mm; border-radius:0.4mm;">반려견&bull;반려묘</span>
                </div>
            </div>
            <div class="legal-panel-mock">
                <div style="display:flex; justify-content:space-between; font-weight:900; border-bottom:0.2mm solid #000; padding-bottom:0.4mm;">
                    <span>사료의 성분등록번호 :</span><span>제 XX9UY0145호</span>
                </div>
                <div style="border-top:0.18mm dashed #94a3b8; border-bottom:0.18mm dashed #94a3b8; padding:0.3mm 0; font-size:1.45mm;">
                    <div style="display:flex; justify-content:space-between;"><b>KR 특허청 상표출원</b><span>제40-2026-0140274호</span></div>
                    <div style="display:flex; justify-content:space-between;"><b>US 미국 USPTO 출원</b><span>App No. 50/041,096</span></div>
                </div>
                <div style="font-size:1.55mm; line-height:1.25;">
                    <b>사료의 종류/명칭 :</b> 보조사료/미생물제/<br>
                    <span style="margin-left:14.5mm;">바실러스 서브틸리스(액상)/반려동물</span>
                </div>
                <div style="font-size:1.55mm; line-height:1.25;">
                    <b>사용한 원료의 명칭 :</b> 바실러스 서브틸리스, 비타민A, 아세트산 나트륨,<br>
                    <span style="margin-left:17mm;">프로피온산 나트륨, 포도당, 정제수</span>
                </div>
                <div style="border:0.25mm solid #0284c7; background:#f0f9ff; padding:0.4mm 0.8mm; border-radius:0.4mm; font-size:1.45mm;">
                    <b>용법 및 용량 : 1일 2~3회, 1회 2ml / 5kg 기준</b><br>
                    <span style="margin-left:10mm;">- 증상에 따라 조절 가능</span>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:1.35mm; font-weight:800; border-top:0.2mm solid #000; padding-top:0.4mm;">
                    <span>위탁판매: 에스엔제이 동물병원</span>
                    <span>100ml / 유통기한: 18개월</span>
                </div>
            </div>
        </div>
    </div>

</div>

</body>
</html>
"""

with open(test_html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print("Generated test_watercolor.html")

