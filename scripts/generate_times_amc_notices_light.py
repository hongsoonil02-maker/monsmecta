import asyncio
import base64
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from playwright.async_api import async_playwright

ROOT = Path(r"c:\Users\master\monsmecta_landing")
OUT_DIR = ROOT / "output" / "24타임즈동물의료센터_알림판_라이트"
OUT_DIR.mkdir(parents=True, exist_ok=True)

TIMES_LOGO_PATH = ROOT / "scripts" / "times_amc_logo.png"
SNJ_LOGO_B64_PATH = ROOT / "scripts" / "extracted_logo_b64.txt"

with open(TIMES_LOGO_PATH, "rb") as f:
    TIMES_LOGO_URI = "data:image/png;base64," + base64.b64encode(f.read()).decode("ascii")

raw_snj = SNJ_LOGO_B64_PATH.read_text(encoding="utf-8").strip()
SNJ_LOGO_URI = raw_snj if raw_snj.startswith("data:") else f"data:image/png;base64,{raw_snj}"

CLINIC = {
    "name_ko": "24타임즈동물의료센터",
    "name_en": "24H TIMES ANIMAL MEDICAL CENTER",
    "address": "경기도 수원시 팔달구 경수대로 486",
    "tel": "031-232-3500",
    "logo_uri": TIMES_LOGO_URI,
}

PRODUCTS = [
    {
        "slug": "01_24타임즈동물의료센터_몬스멕타_오리지널_알림판_라이트",
        "code": "ORIGINAL",
        "badge_top": "🐾 수의사 추천 장 건강 솔루션",
        "headline_accent": "가장 먼저 꺼내는 동물용 활기명수, 몬스멕타™",
        "headline_main": "구토·복통·설사·소화불량·식욕부진·섭취거부",
        "headline_sub": "모든 동물의 소화기 트러블을 한 번에 케어하세요!",
        "symptoms": [
            ("🤢", "구토·메스꺼움"),
            ("💧", "연변·설사"),
            ("😖", "복통·장트러블"),
            ("🍽️", "식욕부진·거부"),
            ("🛡️", "장 면역 강화"),
        ],
        "price_sub": "수의사 임상 처방 프리미엄 정장 지사제",
        "price_title": "몬스멕타™ 오리지널 (100ml 액상) 정상 판매가",
        "price_val": "18,000",
        "label_top_badge": "S&J ADVANCED VET FORMULA · 장 건강 솔루션",
        "label_tagline": "구토·복통·설사·소화불량 시 가장 먼저 꺼내는 동물용 활기명수",
        "label_name_ko": "몬스멕타™",
        "label_name_sub": "오리지널",
        "label_name_en": "MONSMECTA™ ORIGINAL",
        "label_front_effects": [
            "장 관련 질환 저항력 향상",
            "면역 기능 및 건강 상태 유지",
            "장 기능 개선 및 정장 작용",
        ],
        "label_ing_mode": "complex5",
        "label_ing_title": "성분 (5가지 복합체)",
        "label_ing_ref": "특허균주 배합",
        "label_ingredients": [
            ("1) 항균·항바이러스 작용", "1-deoxynojirimycin (DNJ) 천연성분 함유 · 특허균주 Bacillus subtilis MORI 균주 (Patent No. 201180042602.8)"),
            ("2) 장 기능 개선 및 정장 작용", "포도당"),
            ("3) 상피세포의 회복", "비타민 A"),
            ("4) 전해질제", "Sodium acetate, Sodium propionate"),
            ("5) 연변·설사 개선 및 독소 제거", "고순도 초미세 나노 몬모릴로나이트 (곰팡이 독소 제거, 면역 증강 및 장 환경 개선)"),
        ],
        "raw_materials": "바실러스 서브틸리스, 몬모릴로나이트, 비타민A, 치킨향, 아세트산 나트륨, 프로피온산 나트륨, 포도당, 정제수",
        "target_animals": "개·고양이·조류·소형포유류(토끼·햄스터)·파충류 등 반려동물",
        "dosage_main": "1일 2~3회, 1회 2ml (5kg 기준)",
        "dosage_sub": "1 펌프 = 약 1ml · 증상에 따라 조절 가능",
        "cta_title": "💡 투약 용량 및 구매 안내는 안내 데스크에 문의하세요!",
        "cta_desc": "우리 아이 체중(kg)과 소화기 증상에 맞춘 급여법(5kg 기준 1회 2ml)을<br>24타임즈동물의료센터 수의사 선생님께서 직접 친절히 상담해 드립니다.",
        "theme": {
            "primary": "#005C43",
            "primary_vivid": "#059669",
            "headline_color": "#DC2626",
            "tint_soft": "#F4FBF8",
            "tint_mid": "#E7F7F0",
            "border_soft": "#A7F3D0",
            "border_strong": "#059669",
            "cta_accent": "#E11D48",
            "cta_tint": "#FFF8F9",
            "cta_border": "#FDA4AF",
            "cta_title": "#9F1239",
            "cta_desc": "#881337",
        },
    },
    {
        "slug": "02_24타임즈동물의료센터_몬스멕타_헤파맥스_알림판_라이트",
        "code": "HEPAMAX",
        "badge_top": "🐾 수의사 추천 간 건강·해독 솔루션",
        "headline_accent": "지친 간을 깨우는 장-간 해독 솔루션, 몬스멕타™ 헤파맥스",
        "headline_main": "간 수치 상승·지방간·장기 투약·노령기 간 피로",
        "headline_sub": "간 기능 보호와 장내 독소 배출을 한 번에 케어하세요!",
        "symptoms": [
            ("🧬", "간 수치 관리"),
            ("💛", "지방간 개선"),
            ("🛡️", "장-간 해독"),
            ("💊", "장기 투약 보조"),
            ("⚡", "기력·회복 증진"),
        ],
        "price_sub": "수의사 임상 처방 프리미엄 간 기능 보호·해독 보조제",
        "price_title": "몬스멕타™ 헤파맥스 (100ml 액상) 정상 판매가",
        "price_val": "20,000",
        "label_top_badge": "S&J ADVANCED VET FORMULA · 간 건강 솔루션",
        "label_tagline": "간 기능 보호 및 해독 활성화 · 장-간 축(Gut-Liver Axis) 케어",
        "label_name_ko": "몬스멕타™",
        "label_name_sub": "헤파맥스",
        "label_name_en": "MONSMECTA™ HEPAMAX",
        "label_front_effects": [
            "간 건강 개선",
            "지방간 개선",
            "장 건강 개선",
            "항병력 증진 (*등의 개선에 도움)",
        ],
        "label_ing_mode": "table",
        "label_ing_title": "주요 성분량",
        "label_ing_ref": "본제 1L 기준",
        "label_ingredients": [
            ("고순도 초미세 Montmorillonite (몬모릴로나이트)", "고함량", "장내 독소 흡착·간 부담 경감"),
            ("Taurine (타우린)", "2,000mg", "간 해독 작용 및 항산화 보호"),
            ("D-Sorbitol (D-소르비톨)", "45g", "지방간 개선 및 대사 에너지 공급"),
            ("L-lysine HCl", "300mg", "필수 아미노산·면역 기능 지원"),
            ("L-methionine", "300mg", "간세포 보호 및 지방 축적 억제"),
            ("Vitamin B1", "1,000μg", "간 에너지 대사 활성화"),
            ("기타 식물추출물 및 부형제 (치킨향)", "적량", "뛰어난 기호성 액상 제형"),
        ],
        "raw_materials": "바실러스 서브틸리스, 몬모릴로나이트, 비타민A, 비타민B1, 타우린, D-소르비톨, 아세트산 나트륨, 프로피온산 나트륨, L-lysine HCl, L-methionine, 포도당, 치킨향, 정제수",
        "target_animals": "반려견, 반려묘",
        "dosage_main": "1일 2~3회, 1회 2ml (5kg 기준)",
        "dosage_sub": "1 펌프 = 약 1ml · 간 수치·증상에 따라 조절 가능",
        "cta_title": "💡 투약 용량 및 구매 안내는 안내 데스크에 문의하세요!",
        "cta_desc": "우리 아이 간 수치·체중(kg)과 복용 약물에 맞춘 급여법(5kg 기준 1회 2ml)을<br>24타임즈동물의료센터 수의사 선생님께서 직접 친절히 상담해 드립니다.",
        "theme": {
            "primary": "#9A3412",
            "primary_vivid": "#EA580C",
            "headline_color": "#C2410C",
            "tint_soft": "#FFFBF5",
            "tint_mid": "#FFF4E6",
            "border_soft": "#FDBA74",
            "border_strong": "#EA580C",
            "cta_accent": "#C2410C",
            "cta_tint": "#FFFBF5",
            "cta_border": "#FDBA74",
            "cta_title": "#9A3412",
            "cta_desc": "#7C2D12",
        },
    },
    {
        "slug": "03_24타임즈동물의료센터_몬스멕타_레날디톡스_알림판_라이트",
        "code": "RENAL DETOX",
        "badge_top": "🐾 수의사 추천 신장·요독 케어 솔루션",
        "headline_accent": "신장 수치 지키는 장-신장 요독 케어, 몬스멕타™ 레날 디톡스",
        "headline_main": "BUN·크레아티닌 상승·만성 신부전·요독증·노령기 신장 관리",
        "headline_sub": "B. longum 1,000억 CFU + 나노 몬모릴로나이트 듀얼 요독 배출!",
        "symptoms": [
            ("💧", "요소·요독 배출"),
            ("🧲", "인독실설페이트 흡착"),
            ("📉", "BUN·Cre 관리 보조"),
            ("🦠", "B. longum 1,000억"),
            ("✨", "신장 항산화 케어"),
        ],
        "price_sub": "수의사 임상 처방 프리미엄 장-신장 요독 디톡스 보조제",
        "price_title": "몬스멕타™ 레날 디톡스 (100ml 액상) 정상 판매가",
        "price_val": "24,000",
        "label_top_badge": "S&J ADVANCED VET FORMULA · 신장·요독 솔루션",
        "label_tagline": "비뇨기 및 신장 건강 보조 · 장-신장 축(Gut-Kidney Axis) 디톡스",
        "label_name_ko": "몬스멕타™",
        "label_name_sub": "레날 디톡스",
        "label_name_en": "MONSMECTA™ RENAL DETOX",
        "label_front_effects": [
            "요소(Urea) 및 요독 배출 촉진",
            "인독실설페이트 흡착 제거",
            "신장 수치 안정화 보조",
            "활력 증진 및 에너지 대사 (*등의 개선에 도움)",
        ],
        "label_ing_mode": "table",
        "label_ing_title": "주요 성분량",
        "label_ing_ref": "본제 1L 기준",
        "label_ingredients": [
            ("Montmorillonite (몬모릴로나이트)", "고함량", "인독실설페이트·요독소 강력 흡착"),
            ("Bifidobacterium longum", "1.0 × 10¹¹ cfu", "초고농도 장-신장 요독 분해균"),
            ("비타민 A (Vitamin A)", "400,000 IU", "신장·요로계 점막 상피세포 보호"),
            ("비타민 D3 (Vitamin D3)", "80,000 IU", "칼슘·인 대사 조절 및 면역 유지"),
            ("비타민 E (Vitamin E)", "200 IU", "신장 세포 지질 과산화 방어·항산화"),
            ("기타 식물추출물 및 부형제 (치킨향)", "적량", "뛰어난 기호성 액상 제형"),
        ],
        "raw_materials": "바실러스 서브틸리스, 몬모릴로나이트, 비피도박테리움 롱검, 비타민A, 비타민D3, 비타민E, 아세트산 나트륨, 프로피온산 나트륨, 포도당, 치킨향, 정제수",
        "target_animals": "반려견, 반려묘",
        "dosage_main": "1일 2~3회, 1회 2ml (5kg 기준)",
        "dosage_sub": "1 펌프 = 약 1ml · 신장 수치·증상에 따라 조절 가능",
        "cta_title": "💡 투약 용량 및 구매 안내는 안내 데스크에 문의하세요!",
        "cta_desc": "우리 아이 신장 수치(BUN/Cre)·체중(kg)에 맞춘 급여법(5kg 기준 1회 2ml)을<br>24타임즈동물의료센터 수의사 선생님께서 직접 친절히 상담해 드립니다.",
        "theme": {
            "primary": "#1E3A8A",
            "primary_vivid": "#2563EB",
            "headline_color": "#1D4ED8",
            "tint_soft": "#F5F9FF",
            "tint_mid": "#EBF3FF",
            "border_soft": "#93C5FD",
            "border_strong": "#2563EB",
            "cta_accent": "#1D4ED8",
            "cta_tint": "#F5F9FF",
            "cta_border": "#93C5FD",
            "cta_title": "#1E3A8A",
            "cta_desc": "#1E40AF",
        },
    },
]


def render_ingredients_html(p):
    if p["label_ing_mode"] == "complex5":
        items = []
        for title, sub in p["label_ingredients"]:
            items.append(
                f'''<div class="c5-item">
                  <div class="c5-title">{title}</div>
                  <div class="c5-sub">- {sub}</div>
                </div>'''
            )
        return '<div class="c5-list">' + "".join(items) + "</div>"
    else:
        rows = []
        for name, val, desc in p["label_ingredients"]:
            rows.append(
                f'''<div class="ing-row">
                  <div class="ing-top">
                    <span class="ing-name">{name}</span>
                    <span class="ing-val">{val}</span>
                  </div>
                  <div class="ing-desc">{desc}</div>
                </div>'''
            )
        return '<div class="ing-table">' + "".join(rows) + "</div>"


def render_poster_html(p):
    th = p["theme"]
    symptoms_html = "".join(
        f'''<div class="sym-chip">
          <span class="sym-ico">{ico}</span>
          <span class="sym-txt">{txt}</span>
        </div>'''
        for ico, txt in p["symptoms"]
    )

    front_effs_html = "".join(
        f'<li><span class="ef-dot"></span><span>{ef}</span></li>'
        for ef in p["label_front_effects"]
    )

    ing_html = render_ingredients_html(p)

    if p["code"] == "ORIGINAL":
        brand_title_html = f'<div class="lbl-brand-main">{p["label_name_ko"]}</div>'
    else:
        brand_title_html = f'''<div class="lbl-brand-2tier">
          <span class="lbl-brand-top">{p["label_name_ko"]}</span>
          <span class="lbl-brand-sub">{p["label_name_sub"]}</span>
        </div>'''

    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{CLINIC["name_ko"]} - {p["label_name_ko"]} {p["label_name_sub"] if p["code"] != "ORIGINAL" else "오리지널"} A4 알림판 (라이트 인쇄용)</title>
  <link rel="preconnect" href="https://cdn.jsdelivr.net">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;800;900&family=Outfit:wght@700;800;900&display=swap" rel="stylesheet">
  <style>
    :root {{
      --primary: {th["primary"]};
      --primary-vivid: {th["primary_vivid"]};
      --headline-color: {th["headline_color"]};
      --tint-soft: {th["tint_soft"]};
      --tint-mid: {th["tint_mid"]};
      --border-soft: {th["border_soft"]};
      --border-strong: {th["border_strong"]};
      --cta-accent: {th["cta_accent"]};
      --cta-tint: {th["cta_tint"]};
      --cta-border: {th["cta_border"]};
      --cta-title: {th["cta_title"]};
      --cta-desc: {th["cta_desc"]};
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      word-break: keep-all;
      -webkit-print-color-adjust: exact !important;
      print-color-adjust: exact !important;
    }}

    body {{
      font-family: 'Pretendard', 'Noto Sans KR', 'Malgun Gothic', sans-serif;
      background: #E2E8F0;
      color: #0F172A;
      display: flex;
      flex-direction: column;
      align-items: center;
      padding: 20px;
      min-height: 100vh;
    }}

    .screen-toolbar {{
      width: 794px;
      background: #0F172A;
      color: #FFFFFF;
      border-radius: 12px;
      padding: 12px 20px;
      margin-bottom: 18px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}
    .screen-toolbar .tb-info {{
      display: flex;
      flex-direction: column;
      gap: 2px;
    }}
    .screen-toolbar .tb-title {{
      font-size: 14px;
      font-weight: 800;
    }}
    .screen-toolbar .tb-sub {{
      font-size: 11px;
      color: #94A3B8;
    }}
    .screen-toolbar .tb-actions {{
      display: flex;
      align-items: center;
      gap: 10px;
    }}
    .screen-toolbar input.price-input {{
      width: 96px;
      padding: 7px 10px;
      border-radius: 7px;
      border: 1px solid #334155;
      background: #1E293B;
      color: #FFFFFF;
      font-size: 13px;
      font-weight: 700;
      text-align: right;
    }}
    .screen-toolbar .btn-print {{
      background: var(--primary-vivid);
      color: #FFFFFF;
      border: none;
      border-radius: 8px;
      padding: 8px 16px;
      font-size: 13px;
      font-weight: 800;
      cursor: pointer;
    }}

    /* A4 정밀 캔버스 (잉크젯 밴딩 방지 클린 화이트 에디션) */
    .a4-sheet {{
      width: 794px;
      height: 1123px;
      background: #FFFFFF;
      border-top: 5px solid var(--primary);
      border-bottom: 5px solid var(--primary);
      padding: 20px 34px 18px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      position: relative;
      overflow: hidden;
      box-shadow: 0 20px 50px rgba(15, 23, 42, 0.18);
    }}

    /* 1. 병원 헤더 */
    .clinic-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding-bottom: 11px;
      border-bottom: 1.8px solid #E2E8F0;
    }}
    .clinic-brand {{
      display: flex;
      flex-direction: column;
      gap: 3px;
    }}
    .clinic-logo-img {{
      height: 40px;
      width: auto;
      object-fit: contain;
      object-position: left center;
      display: block;
    }}
    .clinic-subline {{
      font-size: 10.5px;
      font-weight: 700;
      color: #64748B;
      letter-spacing: 0.3px;
      padding-left: 2px;
    }}
    .clinic-right {{
      text-align: right;
      display: flex;
      flex-direction: column;
      align-items: flex-end;
      gap: 4px;
    }}
    .vet-badge {{
      background: #FFFFFF;
      color: var(--primary);
      border: 1.6px solid var(--border-strong);
      font-size: 11.5px;
      font-weight: 800;
      padding: 3.5px 11px;
      border-radius: 999px;
      letter-spacing: -0.2px;
    }}
    .clinic-tel {{
      font-family: 'Outfit', 'Pretendard', sans-serif;
      font-size: 15.5px;
      font-weight: 800;
      color: #0F172A;
      letter-spacing: -0.2px;
    }}

    /* 2. 메인 헤드라인 + 증상 칩 */
    .hero-block {{
      text-align: center;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 5px;
      padding: 4px 0 2px;
    }}
    .hero-accent {{
      font-size: 23.5px;
      font-weight: 900;
      color: var(--headline-color);
      letter-spacing: -0.9px;
      line-height: 1.2;
    }}
    .hero-main {{
      font-size: 21.5px;
      font-weight: 900;
      color: #0F172A;
      letter-spacing: -0.9px;
      line-height: 1.22;
    }}
    .hero-sub {{
      font-size: 15.5px;
      font-weight: 800;
      color: var(--primary);
      letter-spacing: -0.5px;
      line-height: 1.25;
      margin-top: 1px;
    }}
    .symptom-row {{
      display: flex;
      justify-content: space-between;
      gap: 6px;
      width: 100%;
      margin-top: 6px;
    }}
    .sym-chip {{
      flex: 1 1 auto;
      background: #FFFFFF;
      border: 1.5px solid var(--border-soft);
      border-radius: 10px;
      padding: 6px 7px;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 4px;
      white-space: nowrap;
    }}
    .sym-ico {{
      font-size: 14px;
      line-height: 1;
    }}
    .sym-txt {{
      font-size: 11.5px;
      font-weight: 800;
      color: #1E293B;
      letter-spacing: -0.4px;
    }}

    /* 3. 클린 고대비 정상 판매가 박스 (진한 배경 채움 ZERO -> 밴딩 0%) */
    .price-banner {{
      background: var(--tint-soft);
      border: 2.4px solid var(--border-strong);
      border-left: 8px solid var(--primary);
      border-radius: 15px;
      padding: 15px 26px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}
    .price-left {{
      display: flex;
      flex-direction: column;
      gap: 4px;
    }}
    .price-sub {{
      font-size: 13px;
      font-weight: 800;
      color: var(--primary-vivid);
      letter-spacing: -0.3px;
    }}
    .price-title {{
      font-size: 17.5px;
      font-weight: 900;
      color: #0F172A;
      letter-spacing: -0.5px;
    }}
    .price-right {{
      display: flex;
      align-items: baseline;
      gap: 3px;
      line-height: 1;
      padding-left: 20px;
      border-left: 2px dashed var(--border-soft);
    }}
    .price-num {{
      font-family: 'Outfit', 'Pretendard', sans-serif;
      font-size: 46px;
      font-weight: 900;
      letter-spacing: -1.5px;
      color: var(--primary);
    }}
    .price-unit {{
      font-size: 22px;
      font-weight: 900;
      color: var(--primary-vivid);
    }}

    /* 4. 중앙 정품 라벨 앞·뒷면 쇼케이스 카드 (클린 라이트 화이트 프레임) */
    .label-showcase {{
      background: #FFFFFF;
      border: 2.2px solid var(--primary);
      border-radius: 16px;
      padding: 12px;
      display: grid;
      grid-template-columns: 44.5% 55.5%;
      gap: 12px;
      align-items: stretch;
    }}

    /* 좌측: 클린 라이트 제품 핵심 정보 패널 (어두운 배경 ZERO -> 잉크젯 줄무늬 완전 차단) */
    .label-front {{
      background: var(--tint-soft);
      border: 1.6px solid var(--border-soft);
      border-top: 4.5px solid var(--primary);
      border-radius: 11px;
      padding: 13px 14px 11px;
      color: #0F172A;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 8px;
    }}
    .lbl-top-pill {{
      background: #FFFFFF;
      border: 1.3px solid var(--border-strong);
      border-radius: 999px;
      padding: 3.5px 10px;
      font-size: 9.5px;
      font-weight: 900;
      color: var(--primary);
      text-align: center;
      letter-spacing: 0.3px;
    }}
    .lbl-hero {{
      text-align: left;
      padding: 2px 0;
    }}
    .lbl-tagline {{
      font-size: 10px;
      font-weight: 700;
      color: #475569;
      line-height: 1.32;
      margin-bottom: 4px;
    }}
    .lbl-brand-main {{
      font-size: 32px;
      font-weight: 900;
      color: var(--primary);
      letter-spacing: -1px;
      line-height: 1.05;
    }}
    .lbl-brand-2tier {{
      display: flex;
      align-items: baseline;
      gap: 7px;
      flex-wrap: wrap;
      line-height: 1.08;
    }}
    .lbl-brand-top {{
      font-size: 25px;
      font-weight: 900;
      color: #0F172A;
      letter-spacing: -0.8px;
    }}
    .lbl-brand-sub {{
      font-size: 25px;
      font-weight: 900;
      color: var(--primary-vivid);
      letter-spacing: -0.8px;
    }}
    .lbl-brand-en {{
      font-family: 'Outfit', sans-serif;
      font-size: 11px;
      font-weight: 800;
      color: var(--primary-vivid);
      letter-spacing: 1px;
      margin-top: 3px;
    }}

    /* 앞면 핵심 효능 박스 */
    .lbl-effects-box {{
      background: #FFFFFF;
      border: 1.3px solid var(--border-soft);
      border-left: 4px solid var(--primary-vivid);
      border-radius: 9px;
      padding: 7px 10px;
    }}
    .lbl-effects-title {{
      font-size: 10px;
      font-weight: 900;
      color: var(--primary);
      margin-bottom: 4px;
      letter-spacing: -0.2px;
    }}
    .lbl-effects-list {{
      list-style: none;
      display: grid;
      grid-template-columns: 1fr;
      gap: 2.5px;
    }}
    .lbl-effects-list li {{
      display: flex;
      align-items: center;
      gap: 6px;
      font-size: 10.5px;
      font-weight: 800;
      color: #1E293B;
      line-height: 1.25;
    }}
    .ef-dot {{
      width: 5.5px;
      height: 5.5px;
      border-radius: 50%;
      background: var(--primary-vivid);
      flex-shrink: 0;
    }}

    /* 앞면 성분 박스 (화이트 배경 + 컬러 강조 수치) */
    .lbl-ing-box {{
      background: #FFFFFF;
      border: 1.3px solid #CBD5E1;
      border-radius: 10px;
      padding: 8px 10px;
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 5px;
    }}
    .lbl-ing-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding-bottom: 4px;
      border-bottom: 1.5px solid var(--primary);
    }}
    .lbl-ing-header .t-left {{
      font-size: 11px;
      font-weight: 900;
      color: var(--primary);
    }}
    .lbl-ing-header .t-right {{
      font-size: 9.5px;
      font-weight: 800;
      color: #64748B;
    }}

    .c5-list {{
      flex: 1;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 5px;
    }}
    .c5-title {{
      font-size: 10.7px;
      font-weight: 800;
      color: #0F172A;
      line-height: 1.26;
    }}
    .c5-sub {{
      font-size: 9.4px;
      font-weight: 600;
      color: #475569;
      line-height: 1.3;
      padding-left: 8px;
    }}

    .ing-table {{
      display: flex;
      flex-direction: column;
      gap: 4.5px;
    }}
    .ing-row {{
      display: flex;
      flex-direction: column;
      gap: 1px;
      padding-bottom: 3.5px;
      border-bottom: 1px dashed #CBD5E1;
    }}
    .ing-row:last-child {{
      border-bottom: none;
      padding-bottom: 0;
    }}
    .ing-top {{
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      gap: 6px;
    }}
    .ing-name {{
      font-size: 10px;
      font-weight: 800;
      color: #0F172A;
      letter-spacing: -0.2px;
    }}
    .ing-val {{
      font-size: 10.2px;
      font-weight: 900;
      color: var(--primary-vivid);
      white-space: nowrap;
    }}
    .ing-desc {{
      font-size: 8.8px;
      font-weight: 600;
      color: #475569;
      line-height: 1.2;
    }}

    .lbl-front-footer {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      border: 1.3px solid var(--border-soft);
      border-radius: 7px;
      padding: 4.5px 9px;
      background: #FFFFFF;
    }}
    .lbl-ff-left {{
      font-size: 9px;
      font-weight: 800;
      color: var(--primary);
      letter-spacing: 0.2px;
    }}
    .lbl-ff-pill {{
      border: 1.4px solid var(--primary);
      color: var(--primary);
      background: var(--tint-mid);
      font-size: 8.8px;
      font-weight: 900;
      padding: 1px 7px;
      border-radius: 4px;
    }}

    /* 우측: 화이트 법정 표시사항 뒷면 라벨 */
    .label-back {{
      background: #FFFFFF;
      border: 1.2px solid #E2E8F0;
      border-radius: 11px;
      padding: 13px 15px 11px;
      color: #0F172A;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 6.5px;
    }}
    .reg-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding-bottom: 5px;
      border-bottom: 1.6px solid #0F172A;
    }}
    .reg-label {{
      font-size: 11px;
      font-weight: 900;
      color: #0F172A;
    }}
    .reg-num {{
      font-size: 12px;
      font-weight: 900;
      color: var(--primary);
      letter-spacing: -0.2px;
    }}
    .tm-row {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 9.2px;
      font-weight: 700;
      color: #475569;
      background: #FFFFFF;
      border: 1px solid #CBD5E1;
      border-radius: 6px;
      padding: 4px 8px;
    }}
    .tm-row b {{
      color: #0F172A;
      font-weight: 800;
    }}
    .spec-group {{
      display: flex;
      flex-direction: column;
      gap: 4.5px;
    }}
    .spec-item {{
      line-height: 1.32;
    }}
    .spec-k {{
      font-size: 9.8px;
      font-weight: 900;
      color: #0F172A;
      margin-bottom: 1px;
    }}
    .spec-v {{
      font-size: 9.8px;
      font-weight: 600;
      color: #334155;
      line-height: 1.35;
    }}
    .stat-effects {{
      border-top: 1px solid #E2E8F0;
      padding-top: 5px;
    }}
    .stat-effects-title {{
      font-size: 10.2px;
      font-weight: 900;
      color: var(--primary);
      margin-bottom: 3px;
    }}
    .stat-effects ol {{
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 2px;
    }}
    .stat-effects li {{
      font-size: 9.8px;
      font-weight: 700;
      color: #1E293B;
      line-height: 1.3;
    }}

    .usage-grid {{
      display: grid;
      grid-template-columns: 40% 60%;
      gap: 8px;
      background: var(--tint-soft);
      border: 1.4px solid var(--border-soft);
      border-radius: 9px;
      padding: 7px 10px;
    }}
    .usage-col .u-k {{
      font-size: 9.5px;
      font-weight: 900;
      color: var(--primary);
      margin-bottom: 2px;
    }}
    .usage-col .u-v {{
      font-size: 9.8px;
      font-weight: 800;
      color: #0F172A;
      line-height: 1.32;
    }}
    .usage-col .u-sub {{
      font-size: 8.8px;
      font-weight: 600;
      color: #475569;
      margin-top: 1px;
    }}

    .warn-box {{
      background: #FFFFFF;
      border: 1.3px solid #FCA5A5;
      border-left: 3.5px solid #DC2626;
      border-radius: 8px;
      padding: 6px 10px;
    }}
    .warn-title {{
      font-size: 9.6px;
      font-weight: 900;
      color: #DC2626;
      margin-bottom: 2.5px;
    }}
    .warn-box ul {{
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 1.5px;
    }}
    .warn-box li {{
      font-size: 9px;
      font-weight: 600;
      color: #334155;
      line-height: 1.3;
    }}
    .warn-box li b {{
      color: #B91C1C;
      font-weight: 800;
    }}

    .label-meta-footer {{
      border-top: 1px solid #CBD5E1;
      padding-top: 6px;
      display: flex;
      flex-direction: column;
      gap: 4px;
    }}
    .meta-row {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 9.3px;
      font-weight: 700;
      color: #334155;
    }}
    .meta-row b {{
      color: var(--primary);
      font-weight: 900;
    }}
    .mfg-row {{
      display: flex;
      align-items: center;
      gap: 7px;
      padding-top: 3px;
      border-top: 1px dashed #E2E8F0;
    }}
    .mfg-logo {{
      width: 22px;
      height: 22px;
      object-fit: contain;
      flex-shrink: 0;
    }}
    .mfg-text {{
      font-size: 8px;
      font-weight: 600;
      color: #475569;
      line-height: 1.42;
      letter-spacing: -0.25px;
    }}
    .mfg-text b {{
      color: #0F172A;
      font-weight: 800;
    }}
    .nowrap {{
      white-space: nowrap;
    }}

    /* 5. 안내 데스크 문의 CTA 배너 (아웃라인 버튼으로 버튼 밴딩까지 0% 차단) */
    .cta-banner {{
      background: var(--cta-tint);
      border: 1.8px solid var(--cta-border);
      border-radius: 15px;
      padding: 13px 20px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 14px;
    }}
    .cta-copy {{
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 3px;
    }}
    .cta-copy h3 {{
      font-size: 16px;
      font-weight: 900;
      color: var(--cta-title);
      letter-spacing: -0.4px;
    }}
    .cta-copy p {{
      font-size: 12px;
      font-weight: 700;
      color: var(--cta-desc);
      line-height: 1.4;
      letter-spacing: -0.3px;
    }}
    .cta-btn {{
      background: #FFFFFF;
      color: var(--cta-accent);
      border: 2.5px solid var(--cta-accent);
      font-size: 14px;
      font-weight: 900;
      padding: 10px 18px;
      border-radius: 11px;
      white-space: nowrap;
    }}

    /* 6. 최하단 병원 안내 바 */
    .bottom-bar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding-top: 8px;
      border-top: 1.5px solid #E2E8F0;
      font-size: 11px;
      font-weight: 800;
      color: #334155;
      letter-spacing: -0.2px;
    }}
    .bottom-bar .bb-left {{
      color: #0F172A;
    }}
    .bottom-bar .bb-right {{
      font-size: 10px;
      font-weight: 700;
      color: #64748B;
    }}

    @media print {{
      @page {{
        size: A4 portrait;
        margin: 0 !important;
      }}
      html, body {{
        width: 210mm !important;
        height: 297mm !important;
        margin: 0 !important;
        padding: 0 !important;
        background: #FFFFFF !important;
        overflow: hidden !important;
      }}
      .screen-toolbar {{
        display: none !important;
      }}
      .a4-sheet {{
        width: 210mm !important;
        height: 297mm !important;
        box-shadow: none !important;
        margin: 0 !important;
        page-break-after: avoid !important;
        break-after: avoid !important;
      }}
    }}
  </style>
</head>
<body>

  <div class="screen-toolbar">
    <div class="tb-info">
      <div class="tb-title">🖨️ {CLINIC["name_ko"]} 전용 A4 알림판 (라이트/밴딩방지) — {p["label_name_ko"]} {p["label_name_sub"] if p["code"] != "ORIGINAL" else "오리지널"}</div>
      <div class="tb-sub">잉크젯 가로줄(밴딩) 최소화 에디션 · A4 세로 · 실제 크기(100%) · 고품질 권장</div>
    </div>
    <div class="tb-actions">
      <label style="font-size:12px; color:#CBD5E1; font-weight:700;">판매가 수정:
        <input class="price-input" id="priceEditor" value="{p["price_val"]}" />
      </label>
      <button class="btn-print" onclick="window.print()">🖨️ A4 인쇄하기</button>
    </div>
  </div>

  <div class="a4-sheet">
    <!-- 1. 병원 헤더 -->
    <header class="clinic-header">
      <div class="clinic-brand">
        <img class="clinic-logo-img" src="{CLINIC["logo_uri"]}" alt="{CLINIC["name_ko"]} 로고" />
        <div class="clinic-subline">{CLINIC["name_en"]} · {CLINIC["address"]}</div>
      </div>
      <div class="clinic-right">
        <div class="vet-badge">{p["badge_top"]}</div>
        <div class="clinic-tel">TEL: {CLINIC["tel"]}</div>
      </div>
    </header>

    <!-- 2. 헤드라인 & 증상 칩 -->
    <section class="hero-block">
      <div class="hero-accent">{p["headline_accent"]}</div>
      <div class="hero-main">{p["headline_main"]}</div>
      <div class="hero-sub">{p["headline_sub"]}</div>
      <div class="symptom-row">
        {symptoms_html}
      </div>
    </section>

    <!-- 3. 클린 정상 판매가 박스 -->
    <section class="price-banner">
      <div class="price-left">
        <div class="price-sub">{p["price_sub"]}</div>
        <div class="price-title">{p["price_title"]}</div>
      </div>
      <div class="price-right">
        <span class="price-num" id="displayPrice">{p["price_val"]}</span>
        <span class="price-unit">원</span>
      </div>
    </section>

    <!-- 4. 정품 라벨 앞·뒷면 쇼케이스 (클린 라이트) -->
    <section class="label-showcase">
      <div class="label-front">
        <div class="lbl-top-pill">{p["label_top_badge"]}</div>

        <div class="lbl-hero">
          <div class="lbl-tagline">{p["label_tagline"]}</div>
          {brand_title_html}
          <div class="lbl-brand-en">{p["label_name_en"]}</div>
        </div>

        <div class="lbl-effects-box">
          <div class="lbl-effects-title">▶ 핵심 효능</div>
          <ul class="lbl-effects-list">
            {front_effs_html}
          </ul>
        </div>

        <div class="lbl-ing-box">
          <div class="lbl-ing-header">
            <span class="t-left">{p["label_ing_title"]}</span>
            <span class="t-right">{p["label_ing_ref"]}</span>
          </div>
          {ing_html}
        </div>

        <div class="lbl-front-footer">
          <span class="lbl-ff-left">S&amp;J VET FORMULA · 동물병원 전용 처방</span>
          <span class="lbl-ff-pill">100ml 액상</span>
        </div>
      </div>

      <div class="label-back">
        <div class="reg-header">
          <span class="reg-label">사료 성분등록번호</span>
          <span class="reg-num">제 XX9UY0145호</span>
        </div>

        <div class="tm-row">
          <span><b>KR</b> 특허청 상표출원 제40-2026-0140274호</span>
          <span><b>US</b> USPTO App No. 50/041,096</span>
        </div>

        <div class="spec-group">
          <div class="spec-item">
            <div class="spec-k">사료의 종류 및 명칭 / 형태 / 용도</div>
            <div class="spec-v">보조사료 / 미생물제 / 바실러스 서브틸리스(액상) / 반려동물용</div>
          </div>
          <div class="spec-item">
            <div class="spec-k">등록성분량</div>
            <div class="spec-v">바실러스 서브틸리스 1.0 × 10⁷ cfu/g 이상, 부형제(정제수)</div>
          </div>
          <div class="spec-item">
            <div class="spec-k">사용한 원료의 명칭</div>
            <div class="spec-v">{p["raw_materials"]}</div>
          </div>
        </div>

        <div class="stat-effects">
          <div class="stat-effects-title">▶ 법정 등록 효과</div>
          <ol>
            <li>Ⅰ. 장 관련 질병(파보, 로타, 코로나 등)에 대한 저항력 향상에 도움</li>
            <li>Ⅱ. 면역 기능 및 건강 상태 유지에 도움</li>
            <li>Ⅲ. 장 기능 개선 및 정장 작용에 도움</li>
          </ol>
        </div>

        <div class="usage-grid">
          <div class="usage-col">
            <div class="u-k">대상동물</div>
            <div class="u-v">{p["target_animals"]}</div>
          </div>
          <div class="usage-col">
            <div class="u-k">용법 및 용량</div>
            <div class="u-v">{p["dosage_main"]}</div>
            <div class="u-sub">· {p["dosage_sub"]}</div>
          </div>
        </div>

        <div class="warn-box">
          <div class="warn-title">⚠️ 주의사항</div>
          <ul>
            <li>· 직사광선을 피하여 건조하고 서늘한 곳에 보관하십시오.</li>
            <li>· 제품 특성상 가라앉는 성분들이 있어 <b>충분히 흔들어서 사용</b>하십시오.</li>
            <li>· 제품에 대하여 문의하실 경우 제조원 또는 판매원으로 연락 바랍니다.</li>
          </ul>
        </div>

        <div class="label-meta-footer">
          <div class="meta-row">
            <span>실제중량 <b>100ml</b></span>
            <span>제조일자 별도표기</span>
            <span>유통기한 제조일로부터 <b>18개월</b></span>
          </div>
          <div class="mfg-row">
            <img class="mfg-logo" src="{SNJ_LOGO_URI}" alt="에스앤제이동물병원" />
            <div class="mfg-text">
              <b>위탁제조판매원:</b> 에스앤제이동물병원 (경기도 용인시 처인구 포곡읍 선장1로 98-8) | <span class="nowrap">TEL: 031-321-6562</span><br>
              <b>제조원:</b> ㈜ 엠오바이오 (경기도 화성시 팔탄면 석포로 74번길 10-25) | <span class="nowrap">TEL: 031-458-1240</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 5. 안내 데스크 문의 배너 -->
    <section class="cta-banner">
      <div class="cta-copy">
        <h3>{p["cta_title"]}</h3>
        <p>{p["cta_desc"]}</p>
      </div>
      <div class="cta-btn">지금 데스크 문의 ➔</div>
    </section>

    <!-- 6. 최하단 병원 정보 바 -->
    <footer class="bottom-bar">
      <div class="bb-left">✔ 처방·구매 문의: {CLINIC["name_ko"]} ({CLINIC["address"]}) | TEL: {CLINIC["tel"]}</div>
      <div class="bb-right">공급원: 에스앤제이동물병원 · monsmecta.kr</div>
    </footer>
  </div>

  <script>
    document.addEventListener("DOMContentLoaded", () => {{
      const params = new URLSearchParams(window.location.search);
      const pVal = params.get("price");
      const priceEl = document.getElementById("displayPrice");
      const editor = document.getElementById("priceEditor");
      if (pVal) {{
        priceEl.textContent = pVal;
        editor.value = pVal;
      }}
      editor.addEventListener("input", (e) => {{
        priceEl.textContent = e.target.value;
      }});
    }});
  </script>
</body>
</html>
'''


async def build_all():
    html_files = []
    pdf_files = []

    for p in PRODUCTS:
        html_path = OUT_DIR / f'{p["slug"]}.html'
        html_path.write_text(render_poster_html(p), encoding="utf-8")
        html_files.append((p, html_path))

    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        page = await browser.new_page(viewport={"width": 794, "height": 1123}, device_scale_factor=2)

        for p, html_path in html_files:
            url = "file:///" + str(html_path.resolve()).replace("\\", "/")
            await page.goto(url, wait_until="networkidle")
            await page.evaluate("() => document.fonts.ready")
            await page.wait_for_timeout(500)

            await page.emulate_media(media="print")
            metrics = await page.evaluate("""() => {
                const sheet = document.querySelector('.a4-sheet');
                const rect = sheet.getBoundingClientRect();
                return {
                    scrollHeight: sheet.scrollHeight,
                    clientHeight: sheet.clientHeight,
                    rectW: rect.width,
                    rectH: rect.height
                };
            }""")
            print(f'[{p["code"]} LIGHT] Print metrics:', metrics)

            pdf_path = OUT_DIR / f'{p["slug"]}.pdf'
            await page.pdf(
                path=str(pdf_path),
                format="A4",
                print_background=True,
                margin={"top": "0mm", "right": "0mm", "bottom": "0mm", "left": "0mm"},
                prefer_css_page_size=True,
            )
            pdf_files.append(pdf_path)

            png_path = OUT_DIR / f'_preview_{p["slug"]}.png'
            await page.locator(".a4-sheet").screenshot(path=str(png_path))

            await page.emulate_media(media="screen")

        await browser.close()

    merged_pdf = OUT_DIR / "24타임즈동물의료센터_몬스멕타_3종_알림판_라이트_통합인쇄용.pdf"
    writer = PdfWriter()
    for pf in pdf_files:
        writer.append(str(pf))
    with open(merged_pdf, "wb") as f:
        writer.write(f)

    for pf in pdf_files + [merged_pdf]:
        reader = PdfReader(str(pf))
        print(f"PDF: {pf.name} -> {len(reader.pages)} page(s)")


if __name__ == "__main__":
    asyncio.run(build_all())
