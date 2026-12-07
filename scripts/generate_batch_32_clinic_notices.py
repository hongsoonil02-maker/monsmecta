import asyncio
import base64
import csv
import re
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from playwright.async_api import async_playwright

ROOT = Path(r"c:\Users\master\monsmecta_landing")
OUT_DIR = ROOT / "output" / "202612_샘플발송_32개병원_알림판"
PER_CLINIC_DIR = OUT_DIR / "병원별_3종_PDF"
OUT_DIR.mkdir(parents=True, exist_ok=True)
PER_CLINIC_DIR.mkdir(parents=True, exist_ok=True)

SNJ_LOGO_B64_PATH = ROOT / "scripts" / "extracted_logo_b64.txt"
raw_snj = SNJ_LOGO_B64_PATH.read_text(encoding="utf-8").strip()
SNJ_LOGO_URI = raw_snj if raw_snj.startswith("data:") else f"data:image/png;base64,{raw_snj}"

# 32개 발송 대상 동물병원 (주소록 순서 그대로 01~32, 누락된 대표유선전화 13건 전수 교차검증 보완)
CLINICS = [
    # (no, hospital_name, director, zip, road_addr, detail_addr, tel, tel_source)
    (1,  "차지우동물병원", "차지우", "07583", "서울특별시 강서구 강서로62길 10", "한울빌딩 1층 (등촌동)", "02-2235-1533", "주소록"),
    (2,  "한솔동물병원", "연규정", "03730", "서울특별시 서대문구 통일로 397", "B428호 (홍제동, 인왕산 한신휴플러스)", "02-737-8375", "대표유선 검증보완"),
    (3,  "문산동물의료센터", "김원규", "10824", "경기도 파주시 문산읍 문향로 52-1", "우리들빌딩 2층 201호", "031-953-7570", "주소록"),
    (4,  "용문조아동물병원", "문기인", "12520", "경기도 양평군 용문면 용문로 334", "1층", "031-771-7585", "주소록"),
    (5,  "녹번동물병원", "변선윤", "03375", "서울특별시 은평구 통일로 697", "(녹번동, 남영빌라)", "02-354-4110", "대표유선 검증보완"),
    (6,  "오주동물병원", "이병섭", "05735", "서울특별시 송파구 마천로 264", "흥일빌딩 (거여동)", "02-443-8083", "주소록"),
    (7,  "진실로동물의료센터", "최고은", "16943", "경기도 용인시 수지구 광교중앙로 310", "2층 201, 202호 (상현동)", "031-895-4088", "주소록"),
    (8,  "평택시 동물보호센터 동물병원", "박희만", "17791", "경기도 평택시 청북읍 청북로 497", "평택시 동물보호센터 1층", "031-8024-8070", "주소록"),
    (9,  "경기동물병원", "안민규", "11332", "경기도 동두천시 중앙로 229", "(생연동)", "031-865-2137", "대표유선 검증보완"),
    (10, "중곡동물병원", "이상범", "04909", "서울특별시 광진구 긴고랑로 47", "(중곡1동 241-34)", "02-462-5595", "주소록"),
    (11, "새은평동물의료센터", "이상철", "03395", "서울특별시 은평구 서오릉로 80", "(대조동, 북한산 포레스트)", "02-358-7566", "대표유선 검증보완"),
    (12, "닥터호오동물병원", "오현민", "04162", "서울특별시 마포구 대흥로 24", "(용강동, 서강빌딩 1~2층)", "02-715-0075", "주소록"),
    (13, "엘림동물의료센터", "임용규", "07391", "서울특별시 영등포구 가마산로 584", "제흥한의원 1층 (신길동)", "02-749-6750", "대표유선 검증보완"),
    (14, "일마레동물메디컬센터", "이승준", "06075", "서울특별시 강남구 영동대로 708", "별관(정화빌딩) 4층 (청담동)", "02-3445-7275", "주소록"),
    (15, "펫인쥬동물메디컬센터", "박우대", "11693", "경기도 의정부시 호국로 1336", "탑빌딩 2층 (의정부동)", "031-851-0901", "주소록"),
    (16, "로얄동물병원", "심준수", "11457", "경기도 양주시 고암길 58", "(고암동 129-1)", "031-857-7570", "주소록"),
    (17, "김정태동물병원", "김정태", "15538", "경기도 안산시 상록구 본오로 133", "우성상가 116호 (본오동)", "031-409-7582", "대표유선 검증보완"),
    (18, "오류동물병원", "김광태", "08270", "서울특별시 구로구 경인로 236", "1층 (오류동, 예성라온팰리스)", "02-2612-3232", "주소록"),
    (19, "베베동물병원", "김원욱", "05326", "서울특별시 강동구 올림픽로78길 60", "중흥S클래스 상가 102동 206호 (천호동)", "02-475-7579", "주소록"),
    (20, "서울종합동물병원", "황범태", "13951", "경기도 안양시 동안구 흥안대로 492", "1층 (관양동)", "031-422-7565", "주소록"),
    (21, "참동물병원", "장욱", "01674", "서울특별시 노원구 동일로 1530", "다모아빌딩 108호 (상계동)", "02-952-0089", "대표유선 검증보완"),
    (22, "의정부 에이스동물병원", "김구용", "11693", "경기도 의정부시 태평로 102-1", "2층 (의정부동)", "031-875-8090", "주소록"),
    (23, "운정힐링동물병원", "고선준", "10907", "경기도 파주시 와석순환로 70", "신운정프라자2 106호 (야당동)", "031-8071-0075", "대표유선 검증보완"),
    (24, "모모동물병원", "최하진", "07807", "서울특별시 강서구 마곡중앙1로 20", "마곡엠시그니처 205호 (마곡동)", "02-2662-7975", "주소록"),
    (25, "동물사랑동물병원", "최일규", "04013", "서울특별시 마포구 월드컵로 73", "1층 (망원동)", "02-3142-0008", "주소록"),
    (26, "25시동물병원", "오상혁", "01738", "서울특별시 노원구 한글비석로8길 16", "대림벽산상가 102호 (중계동 363)", "02-935-0075", "대표유선 검증보완"),
    (27, "서울동물메디컬센터", "김현재", "12821", "경기도 광주시 신현로 89", "1, 2층 (신현동)", "031-8022-7582", "주소록"),
    (28, "디테일 동물의료센터", "소하연", "14215", "경기도 광명시 시청로 67", "201호 (철산동 160)", "02-6952-7988", "대표유선 검증보완"),
    (29, "하나동물병원", "김명규", "17370", "경기도 이천시 중리천로 99", "(창전동)", "031-637-2543", "대표유선 검증보완"),
    (30, "플러스동물메디컬센터", "", "07222", "서울특별시 영등포구 양평로12가길 14", "르네상스 한강 오피스텔 1층 103호 (양평동4가)", "02-3662-3533", "대표유선 검증보완"),
    (31, "한성동물병원", "", "16245", "경기도 수원시 팔달구 세지로 279-1", "101호 (지동, 포레스트)", "031-232-5831", "주소록"),
    (32, "사랑동물병원", "김동준", "12957", "경기도 하남시 하남대로 809", "1층 (신장동, 경림빌딩)", "031-795-7524", "대표유선 검증보완"),
    (33, "동원동물병원", "이동원", "36964", "경상북도 문경시 중앙로 201", "(흥덕동)", "054-552-1663", "대표유선 검증보완"),
]

PRODUCTS = [
    {
        "code": "ORIGINAL",
        "badge_top": "🐾 수의사 추천 장 건강 솔루션",
        "headline_accent": "가장 먼저 꺼내는 동물용 활기명수, 몬스멕타™",
        "headline_main": "구토·복통·설사·소화불량·식욕부진·섭취거부",
        "headline_sub": "모든 반려동물의 소화기 트러블을 한 번에 케어하세요!",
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
        "label_name_sub": "",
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
        "cta_desc_tmpl": "우리 아이 체중(kg)과 소화기 증상에 맞춘 급여법(5kg 기준 1회 2ml)을<br>{clinic} 수의사 선생님께서 직접 친절히 상담해 드립니다.",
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
        "cta_desc_tmpl": "우리 아이 간 수치·체중(kg)과 복용 약물에 맞춘 급여법(5kg 기준 1회 2ml)을<br>{clinic} 수의사 선생님께서 직접 친절히 상담해 드립니다.",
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
        "cta_desc_tmpl": "우리 아이 신장 수치(BUN/Cre)·체중(kg)에 맞춘 급여법(5kg 기준 1회 2ml)을<br>{clinic} 수의사 선생님께서 직접 친절히 상담해 드립니다.",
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
        items = "".join(
            f'<div class="c5-item"><div class="c5-title">{t}</div><div class="c5-sub">- {s}</div></div>'
            for t, s in p["label_ingredients"]
        )
        return f'<div class="c5-list">{items}</div>'
    rows = "".join(
        f'<div class="ing-row"><div class="ing-top"><span class="ing-name">{n}</span><span class="ing-val">{v}</span></div><div class="ing-desc">{d}</div></div>'
        for n, v, d in p["label_ingredients"]
    )
    return f'<div class="ing-table">{rows}</div>'


def render_sheet_html(clinic_name, road_addr, detail_addr, tel, p):
    th = p["theme"]
    vars_css = ";".join([
        f"--primary:{th['primary']}",
        f"--primary-vivid:{th['primary_vivid']}",
        f"--headline-color:{th['headline_color']}",
        f"--tint-soft:{th['tint_soft']}",
        f"--tint-mid:{th['tint_mid']}",
        f"--border-soft:{th['border_soft']}",
        f"--border-strong:{th['border_strong']}",
        f"--cta-accent:{th['cta_accent']}",
        f"--cta-tint:{th['cta_tint']}",
        f"--cta-border:{th['cta_border']}",
        f"--cta-title:{th['cta_title']}",
        f"--cta-desc:{th['cta_desc']}",
    ])

    full_addr = f"{road_addr} {detail_addr}".strip() if detail_addr else road_addr
    # Adapt font size for extra-long clinic names or long bottom footer lines
    name_size = "20px" if len(clinic_name) >= 13 else ("22px" if len(clinic_name) >= 10 else "24px")
    addr_size = "9.8px" if len(full_addr) > 36 else "10.6px"
    footer_left = f"✔ 처방·구매 문의: {clinic_name} ({road_addr}) | TEL: {tel}"
    footer_size = "10.2px" if len(footer_left) > 54 else "10.8px"

    symptoms_html = "".join(
        f'<div class="sym-chip"><span class="sym-ico">{ico}</span><span class="sym-txt">{txt}</span></div>'
        for ico, txt in p["symptoms"]
    )
    front_effs_html = "".join(
        f'<li><span class="ef-dot"></span><span>{ef}</span></li>'
        for ef in p["label_front_effects"]
    )
    brand_title_html = (
        f'<div class="lbl-brand-2tier"><span class="lbl-brand-top">{p["label_name_ko"]}</span><span class="lbl-brand-sub">{p["label_name_sub"]}</span></div>'
        if p["label_name_sub"]
        else f'<div class="lbl-brand-main">{p["label_name_ko"]}</div>'
    )
    ing_html = render_ingredients_html(p)
    cta_desc = p["cta_desc_tmpl"].format(clinic=clinic_name)

    # Crisp clean veterinary hospital crest SVG (pure vector, theme-matched, zero banding)
    vet_crest_svg = f'''<svg class="clinic-crest" viewBox="0 0 42 42" xmlns="http://www.w3.org/2000/svg">
      <rect x="1.5" y="1.5" width="39" height="39" rx="10" fill="{th['tint_mid']}" stroke="{th['primary']}" stroke-width="2.2"/>
      <path d="M18 10.5h6v7.5h7.5v6H24v7.5h-6V24h-7.5v-6H18v-7.5z" fill="{th['primary']}"/>
    </svg>'''

    return f'''<div class="a4-sheet" style="{vars_css}">
      <header class="clinic-header">
        <div class="clinic-brand">
          {vet_crest_svg}
          <div class="clinic-text">
            <div class="clinic-name-ko" style="font-size:{name_size};">{clinic_name}</div>
            <div class="clinic-subline" style="font-size:{addr_size};">{full_addr}</div>
          </div>
        </div>
        <div class="clinic-right">
          <div class="vet-badge">{p["badge_top"]}</div>
          <div class="clinic-tel">TEL: {tel}</div>
        </div>
      </header>

      <section class="hero-block">
        <div class="hero-accent">{p["headline_accent"]}</div>
        <div class="hero-main">{p["headline_main"]}</div>
        <div class="hero-sub">{p["headline_sub"]}</div>
        <div class="symptom-row">{symptoms_html}</div>
      </section>

      <section class="price-banner">
        <div class="price-left">
          <div class="price-sub">{p["price_sub"]}</div>
          <div class="price-title">{p["price_title"]}</div>
        </div>
        <div class="price-right">
          <span class="price-num">{p["price_val"]}</span>
          <span class="price-unit">원</span>
        </div>
      </section>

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
            <ul class="lbl-effects-list">{front_effs_html}</ul>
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

      <section class="cta-banner">
        <div class="cta-copy">
          <h3>{p["cta_title"]}</h3>
          <p>{cta_desc}</p>
        </div>
        <div class="cta-btn">지금 데스크 문의 ➔</div>
      </section>

      <footer class="bottom-bar">
        <div class="bb-left" style="font-size:{footer_size};">{footer_left}</div>
        <div class="bb-right">공급원: 에스앤제이동물병원 · monsmecta.kr</div>
      </footer>
    </div>'''


BASE_HTML_SHELL = '''<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;800;900&family=Outfit:wght@700;800;900&display=swap" rel="stylesheet">
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; word-break: keep-all; -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important; }
    html, body { width: 210mm; margin: 0; padding: 0; background: #FFFFFF; font-family: 'Pretendard', 'Noto Sans KR', 'Malgun Gothic', sans-serif; color: #0F172A; }
    @page { size: A4 portrait; margin: 0; }
    .a4-sheet {
      width: 210mm; height: 297mm; max-width: 210mm; max-height: 297mm;
      background: #FFFFFF;
      border-top: 5px solid var(--primary); border-bottom: 5px solid var(--primary);
      padding: 20px 34px 18px;
      display: flex; flex-direction: column; justify-content: space-between;
      position: relative; overflow: hidden;
      page-break-inside: avoid; break-inside: avoid;
      page-break-after: always; break-after: page;
    }
    .a4-sheet:last-child { page-break-after: avoid; break-after: auto; }

    .clinic-header { display: flex; justify-content: space-between; align-items: center; padding-bottom: 10px; border-bottom: 1.8px solid #E2E8F0; gap: 12px; }
    .clinic-brand { display: flex; align-items: center; gap: 11px; min-width: 0; flex: 1; }
    .clinic-crest { width: 40px; height: 40px; flex-shrink: 0; }
    .clinic-text { display: flex; flex-direction: column; gap: 2.5px; min-width: 0; }
    .clinic-name-ko { font-weight: 900; color: var(--primary); letter-spacing: -0.7px; line-height: 1.15; }
    .clinic-subline { font-weight: 700; color: #64748B; letter-spacing: -0.15px; line-height: 1.25; }
    .clinic-right { text-align: right; display: flex; flex-direction: column; align-items: flex-end; gap: 4px; flex-shrink: 0; }
    .vet-badge { background: #FFFFFF; color: var(--primary); border: 1.6px solid var(--border-strong); font-size: 11.2px; font-weight: 800; padding: 3.5px 11px; border-radius: 999px; letter-spacing: -0.2px; white-space: nowrap; }
    .clinic-tel { font-family: 'Outfit', 'Pretendard', sans-serif; font-size: 15.5px; font-weight: 800; color: #0F172A; letter-spacing: -0.2px; white-space: nowrap; }

    .hero-block { text-align: center; display: flex; flex-direction: column; align-items: center; gap: 5px; padding: 4px 0 2px; }
    .hero-accent { font-size: 23.5px; font-weight: 900; color: var(--headline-color); letter-spacing: -0.9px; line-height: 1.2; }
    .hero-main { font-size: 21.5px; font-weight: 900; color: #0F172A; letter-spacing: -0.9px; line-height: 1.22; }
    .hero-sub { font-size: 15.5px; font-weight: 800; color: var(--primary); letter-spacing: -0.5px; line-height: 1.25; margin-top: 1px; }
    .symptom-row { display: flex; justify-content: space-between; gap: 6px; width: 100%; margin-top: 6px; }
    .sym-chip { flex: 1 1 auto; background: #FFFFFF; border: 1.5px solid var(--border-soft); border-radius: 10px; padding: 6px 7px; display: flex; align-items: center; justify-content: center; gap: 4px; white-space: nowrap; }
    .sym-ico { font-size: 14px; line-height: 1; }
    .sym-txt { font-size: 11.5px; font-weight: 800; color: #1E293B; letter-spacing: -0.4px; }

    .price-banner { background: var(--tint-soft); border: 2.4px solid var(--border-strong); border-left: 8px solid var(--primary); border-radius: 15px; padding: 15px 26px; display: flex; justify-content: space-between; align-items: center; }
    .price-left { display: flex; flex-direction: column; gap: 4px; }
    .price-sub { font-size: 13px; font-weight: 800; color: var(--primary-vivid); letter-spacing: -0.3px; }
    .price-title { font-size: 17.5px; font-weight: 900; color: #0F172A; letter-spacing: -0.5px; }
    .price-right { display: flex; align-items: baseline; gap: 3px; line-height: 1; padding-left: 20px; border-left: 2px dashed var(--border-soft); }
    .price-num { font-family: 'Outfit', 'Pretendard', sans-serif; font-size: 46px; font-weight: 900; letter-spacing: -1.5px; color: var(--primary); }
    .price-unit { font-size: 22px; font-weight: 900; color: var(--primary-vivid); }

    .label-showcase { background: #FFFFFF; border: 2.2px solid var(--primary); border-radius: 16px; padding: 12px; display: grid; grid-template-columns: 44.5% 55.5%; gap: 12px; align-items: stretch; }
    .label-front { background: var(--tint-soft); border: 1.6px solid var(--border-soft); border-top: 4.5px solid var(--primary); border-radius: 11px; padding: 13px 14px 11px; color: #0F172A; display: flex; flex-direction: column; justify-content: space-between; gap: 8px; }
    .lbl-top-pill { background: #FFFFFF; border: 1.3px solid var(--border-strong); border-radius: 999px; padding: 3.5px 10px; font-size: 9.5px; font-weight: 900; color: var(--primary); text-align: center; letter-spacing: 0.3px; }
    .lbl-hero { text-align: left; padding: 2px 0; }
    .lbl-tagline { font-size: 10px; font-weight: 700; color: #475569; line-height: 1.32; margin-bottom: 4px; }
    .lbl-brand-main { font-size: 32px; font-weight: 900; color: var(--primary); letter-spacing: -1px; line-height: 1.05; }
    .lbl-brand-2tier { display: flex; align-items: baseline; gap: 7px; flex-wrap: wrap; line-height: 1.08; }
    .lbl-brand-top { font-size: 25px; font-weight: 900; color: #0F172A; letter-spacing: -0.8px; }
    .lbl-brand-sub { font-size: 25px; font-weight: 900; color: var(--primary-vivid); letter-spacing: -0.8px; }
    .lbl-brand-en { font-family: 'Outfit', sans-serif; font-size: 11px; font-weight: 800; color: var(--primary-vivid); letter-spacing: 1px; margin-top: 3px; }
    .lbl-effects-box { background: #FFFFFF; border: 1.3px solid var(--border-soft); border-left: 4px solid var(--primary-vivid); border-radius: 9px; padding: 7px 10px; }
    .lbl-effects-title { font-size: 10px; font-weight: 900; color: var(--primary); margin-bottom: 4px; }
    .lbl-effects-list { list-style: none; display: grid; grid-template-columns: 1fr; gap: 2.5px; }
    .lbl-effects-list li { display: flex; align-items: center; gap: 6px; font-size: 10.5px; font-weight: 800; color: #1E293B; line-height: 1.25; }
    .ef-dot { width: 5.5px; height: 5.5px; border-radius: 50%; background: var(--primary-vivid); flex-shrink: 0; }
    .lbl-ing-box { background: #FFFFFF; border: 1.3px solid #CBD5E1; border-radius: 10px; padding: 8px 10px; flex: 1; display: flex; flex-direction: column; gap: 5px; }
    .lbl-ing-header { display: flex; justify-content: space-between; align-items: center; padding-bottom: 4px; border-bottom: 1.5px solid var(--primary); }
    .lbl-ing-header .t-left { font-size: 11px; font-weight: 900; color: var(--primary); }
    .lbl-ing-header .t-right { font-size: 9.5px; font-weight: 800; color: #64748B; }
    .c5-list { flex: 1; display: flex; flex-direction: column; justify-content: space-between; gap: 5px; }
    .c5-title { font-size: 10.7px; font-weight: 800; color: #0F172A; line-height: 1.26; }
    .c5-sub { font-size: 9.4px; font-weight: 600; color: #475569; line-height: 1.3; padding-left: 8px; }
    .ing-table { display: flex; flex-direction: column; gap: 4.5px; }
    .ing-row { display: flex; flex-direction: column; gap: 1px; padding-bottom: 3.5px; border-bottom: 1px dashed #CBD5E1; }
    .ing-row:last-child { border-bottom: none; padding-bottom: 0; }
    .ing-top { display: flex; justify-content: space-between; align-items: baseline; gap: 6px; }
    .ing-name { font-size: 10px; font-weight: 800; color: #0F172A; letter-spacing: -0.2px; }
    .ing-val { font-size: 10.2px; font-weight: 900; color: var(--primary-vivid); white-space: nowrap; }
    .ing-desc { font-size: 8.8px; font-weight: 600; color: #475569; line-height: 1.2; }
    .lbl-front-footer { display: flex; justify-content: space-between; align-items: center; border: 1.3px solid var(--border-soft); border-radius: 7px; padding: 4.5px 9px; background: #FFFFFF; }
    .lbl-ff-left { font-size: 9px; font-weight: 800; color: var(--primary); letter-spacing: 0.2px; }
    .lbl-ff-pill { border: 1.4px solid var(--primary); color: var(--primary); background: var(--tint-mid); font-size: 8.8px; font-weight: 900; padding: 1px 7px; border-radius: 4px; }

    .label-back { background: #FFFFFF; border: 1.2px solid #E2E8F0; border-radius: 11px; padding: 13px 15px 11px; color: #0F172A; display: flex; flex-direction: column; justify-content: space-between; gap: 6.5px; }
    .reg-header { display: flex; justify-content: space-between; align-items: center; padding-bottom: 5px; border-bottom: 1.6px solid #0F172A; }
    .reg-label { font-size: 11px; font-weight: 900; color: #0F172A; }
    .reg-num { font-size: 12px; font-weight: 900; color: var(--primary); letter-spacing: -0.2px; }
    .tm-row { display: flex; justify-content: space-between; align-items: center; font-size: 9.2px; font-weight: 700; color: #475569; background: #FFFFFF; border: 1px solid #CBD5E1; border-radius: 6px; padding: 4px 8px; }
    .tm-row b { color: #0F172A; font-weight: 800; }
    .spec-group { display: flex; flex-direction: column; gap: 4.5px; }
    .spec-item { line-height: 1.32; }
    .spec-k { font-size: 9.8px; font-weight: 900; color: #0F172A; margin-bottom: 1px; }
    .spec-v { font-size: 9.8px; font-weight: 600; color: #334155; line-height: 1.35; }
    .stat-effects { border-top: 1px solid #E2E8F0; padding-top: 5px; }
    .stat-effects-title { font-size: 10.2px; font-weight: 900; color: var(--primary); margin-bottom: 3px; }
    .stat-effects ol { list-style: none; display: flex; flex-direction: column; gap: 2px; }
    .stat-effects li { font-size: 9.8px; font-weight: 700; color: #1E293B; line-height: 1.3; }
    .usage-grid { display: grid; grid-template-columns: 40% 60%; gap: 8px; background: var(--tint-soft); border: 1.4px solid var(--border-soft); border-radius: 9px; padding: 7px 10px; }
    .usage-col .u-k { font-size: 9.5px; font-weight: 900; color: var(--primary); margin-bottom: 2px; }
    .usage-col .u-v { font-size: 9.8px; font-weight: 800; color: #0F172A; line-height: 1.32; }
    .usage-col .u-sub { font-size: 8.8px; font-weight: 600; color: #475569; margin-top: 1px; }
    .warn-box { background: #FFFFFF; border: 1.3px solid #FCA5A5; border-left: 3.5px solid #DC2626; border-radius: 8px; padding: 6px 10px; }
    .warn-title { font-size: 9.6px; font-weight: 900; color: #DC2626; margin-bottom: 2.5px; }
    .warn-box ul { list-style: none; display: flex; flex-direction: column; gap: 1.5px; }
    .warn-box li { font-size: 9px; font-weight: 600; color: #334155; line-height: 1.3; }
    .warn-box li b { color: #B91C1C; font-weight: 800; }
    .label-meta-footer { border-top: 1px solid #CBD5E1; padding-top: 6px; display: flex; flex-direction: column; gap: 4px; }
    .meta-row { display: flex; justify-content: space-between; align-items: center; font-size: 9.3px; font-weight: 700; color: #334155; }
    .meta-row b { color: var(--primary); font-weight: 900; }
    .mfg-row { display: flex; align-items: center; gap: 7px; padding-top: 3px; border-top: 1px dashed #E2E8F0; }
    .mfg-logo { width: 22px; height: 22px; object-fit: contain; flex-shrink: 0; }
    .mfg-text { font-size: 8px; font-weight: 600; color: #475569; line-height: 1.42; letter-spacing: -0.25px; }
    .mfg-text b { color: #0F172A; font-weight: 800; }
    .nowrap { white-space: nowrap; }

    .cta-banner { background: var(--cta-tint); border: 1.8px solid var(--cta-border); border-radius: 15px; padding: 13px 20px; display: flex; justify-content: space-between; align-items: center; gap: 14px; }
    .cta-copy { flex: 1; display: flex; flex-direction: column; gap: 3px; }
    .cta-copy h3 { font-size: 16px; font-weight: 900; color: var(--cta-title); letter-spacing: -0.4px; }
    .cta-copy p { font-size: 12px; font-weight: 700; color: var(--cta-desc); line-height: 1.4; letter-spacing: -0.3px; }
    .cta-btn { background: #FFFFFF; color: var(--cta-accent); border: 2.5px solid var(--cta-accent); font-size: 14px; font-weight: 900; padding: 10px 18px; border-radius: 11px; white-space: nowrap; }

    .bottom-bar { display: flex; justify-content: space-between; align-items: center; padding-top: 8px; border-top: 1.5px solid #E2E8F0; font-weight: 800; color: #334155; letter-spacing: -0.2px; gap: 8px; }
    .bottom-bar .bb-left { color: #0F172A; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .bottom-bar .bb-right { font-size: 9.8px; font-weight: 700; color: #64748B; white-space: nowrap; flex-shrink: 0; }
  </style>
</head>
<body><div id="mount"></div></body>
</html>'''


def safe_filename(s):
    return re.sub(r'[\\/:*?"<>|]+', "", s).replace(" ", "_")


async def build_all():
    shell_path = OUT_DIR / "_shell.html"
    shell_path.write_text(BASE_HTML_SHELL, encoding="utf-8")
    shell_url = "file:///" + str(shell_path.resolve()).replace("\\", "/")

    preview_dir = Path(r"C:\Users\master\.gemini\antigravity\brain\932d03b2-aa8e-4d41-93d4-ce21efa459e2\scratch\verify_32_batch")
    preview_dir.mkdir(parents=True, exist_ok=True)

    writer = PdfWriter()
    checklist_rows = []
    overflow_issues = []

    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        page = await browser.new_page(viewport={"width": 794, "height": 1123}, device_scale_factor=2)
        await page.goto(shell_url, wait_until="networkidle")
        await page.evaluate("() => document.fonts.ready")
        await page.emulate_media(media="print")

        for no, clinic_name, director, zipcode, road_addr, detail_addr, tel, tel_src in CLINICS:
            sheets_html = "".join(render_sheet_html(clinic_name, road_addr, detail_addr, tel, p) for p in PRODUCTS)
            await page.evaluate("(html) => { document.getElementById('mount').innerHTML = html; }", sheets_html)
            await page.wait_for_timeout(40)

            metrics = await page.evaluate("""() => Array.from(document.querySelectorAll('.a4-sheet')).map(s => ({
                sh: s.scrollHeight, ch: s.clientHeight
            }))""")
            for idx_m, m in enumerate(metrics):
                if m["sh"] > m["ch"] + 2:
                    overflow_issues.append((no, clinic_name, idx_m + 1, m))

            pdf_name = f"{no:02d}_{safe_filename(clinic_name)}_3종알림판.pdf"
            pdf_path = PER_CLINIC_DIR / pdf_name
            await page.pdf(
                path=str(pdf_path),
                format="A4",
                print_background=True,
                margin={"top": "0mm", "right": "0mm", "bottom": "0mm", "left": "0mm"},
                prefer_css_page_size=True,
            )

            pages_cnt = len(PdfReader(str(pdf_path)).pages)
            if pages_cnt != 3:
                overflow_issues.append((no, clinic_name, "PDF_PAGES", pages_cnt))
            writer.append(str(pdf_path))

            # Render visual QA samples for #1 (first), #8 (longest name), #19 (longest addr), #30 (verified missing tel)
            if no in (33,):
                await page.locator(".a4-sheet").nth(0).screenshot(
                    path=str(preview_dir / f"sample_{no:02d}_{safe_filename(clinic_name)}.png")
                )

            checklist_rows.append({
                "순번": f"{no:02d}",
                "병원명": clinic_name,
                "원장님": director,
                "우편번호": zipcode,
                "도로명주소": road_addr,
                "상세주소": detail_addr,
                "알림판_대표전화": tel,
                "전화확인구분": tel_src,
                "PDF페이지수": pages_cnt,
                "개별PDF파일": pdf_name,
            })
            print(f"[{no:02d}/32] {clinic_name} ({tel}) -> {pages_cnt}p | metrics={metrics}")

        await browser.close()

    shell_path.unlink(missing_ok=True)

    master_pdf = OUT_DIR / "00_전체_33개병원_99페이지_통합인쇄용.pdf"
    with open(master_pdf, "wb") as f:
        writer.write(f)
    master_pages = len(PdfReader(str(master_pdf)).pages)

    csv_path = OUT_DIR / "00_33개병원_발송리스트_연락처검수표.csv"
    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(checklist_rows[0].keys()))
        w.writeheader()
        w.writerows(checklist_rows)

    print(f"\n=== DONE ===")
    print(f"Master PDF: {master_pdf} -> {master_pages} pages")
    print(f"Checklist CSV: {csv_path}")
    print(f"Overflow/Page Issues: {overflow_issues}")


if __name__ == "__main__":
    asyncio.run(build_all())

