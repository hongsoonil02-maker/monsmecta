import base64
import os
import pathlib
import re
import shutil
from playwright.sync_api import sync_playwright

ROOT = os.environ.get('MONSMECTA_ROOT', r'c:\Users\master\monsmecta_landing')
if not os.path.isdir(ROOT):
    # 사내 Windows 경로가 없는 환경(예: CI/리눅스)에서는 스크립트 위치 기준 저장소 루트를 사용
    ROOT = str(pathlib.Path(__file__).resolve().parent.parent)
LOGO_PATH = os.path.join(ROOT, 'public', 'assets', 'labels', 'monsmecta_label_sj_logo.png')
PETS_PATH = os.path.join(ROOT, 'public', 'assets', 'labels', 'monsmecta_front_pets.jpg')
OUT_DIR = os.path.join(ROOT, 'public', 'assets', 'labels')
DIST_DIR = os.path.join(ROOT, 'dist', 'assets', 'labels')
if os.name == 'nt':
    DESKTOP_PRINT_DIR = os.environ.get('MONSMECTA_PRINT_DIR', r'c:\Users\master\Desktop\몬스멕타_3종_화이트형_안2_수정본_인쇄용(117x78mm_A4_2구)')
    ART_DIR = os.environ.get('MONSMECTA_ART_DIR', r'C:\Users\master\.gemini\antigravity\brain\cacb210e-6377-4186-9128-20025d75e8f6')
else:
    DESKTOP_PRINT_DIR = os.environ.get('MONSMECTA_PRINT_DIR')
    ART_DIR = os.environ.get('MONSMECTA_ART_DIR', os.path.join(ROOT, 'scratch', '_verify_art'))


PRODUCTS = [
    {
        'num': '01',
        'badge': '01 ORIGINAL',
        'ko_brand': '몬스멕타',
        'ko_sub': '',
        'en_full': 'MONSMECTA™',
        'tagline': '장 기능 개선 및 정장 작용에 뛰어난',
        'color_name': '에메랄드 그린',
        'formula_pill': '몬모릴로나이트 · 특허균주 MORI · 5종 복합체',
        'pill_cls': '',
        'pill_ty': '0.16mm',
        'front_effects': [
            '장 관련 질환 저항력 향상에 도움',
            '면역 기능 및 건강 상태 유지에 도움',
            '장 기능 개선 및 정장 작용에 도움',
        ],
        'reg_number': '제 XX9UY0145호',
        'kr_tm': '제40-2026-0140274호 (05류/31류)',
        'feed_type': '보조사료 / 미생물제 / 바실러스 서브틸리스(액상) / 반려동물',
        'feed_ing': '바실러스 서브틸리스 1.0 x 10⁷ cfu/g 이상, <span class="nw">부형제( 정제수 )</span>',
        'feed_raw': '바실러스 서브틸리스, 몬모릴로나이트, 비타민A, 아세트산 나트륨, 프로피온산 나트륨, 포도당, 정제수',
        'legal_effs': [
            ('Ⅰ.', '장 관련 질병(파보, 로타, 코로나 등)에 대한 저항력 향상에 도움'),
            ('Ⅱ.', '면역 기능 및 건강 상태 유지에 도움'),
            ('Ⅲ.', '장 기능 개선 및 정장 작용에 도움'),
        ],
        'back_core': 'DNJ (1-deoxynojirimycin) · 특허균주<br/><span class="bk-nowrap-tight">Bacillus subtilis MORI (Patent No. 201180042602.8)</span>',
        'tokens': {
            'band': '#046c4e',
            'tint': '#d1fae5',
            'pale': '#ecfdf5',
            'border': '#34d399',
            'primary': '#065f46',
            'deep': '#022c22',
        },
    },
    {
        'num': '02',
        'badge': '02 HEPAMAX',
        'ko_brand': '몬스멕타',
        'ko_sub': '헤파맥스',
        'en_full': 'MONSMECTA™ HEPAMAX',
        'tagline': '간 기능 보호 및 해독 활성화 보조제',
        'color_name': '번트 오렌지',
        'formula_pill': '1L 기준 · 몬모릴로나이트 · 타우린 2,000mg · D-소르비톨 45g',
        'pill_cls': 'pill-dense',
        'pill_ty': '-0.02mm',
        'front_effects': [
            '간 기능 보호 및 지방간 개선에 도움',
            '간 해독 활성화 및 장 건강 개선에 도움',
            '항병력 증진 및 질병 회복 촉진에 도움',
        ],
        'reg_number': '제 XX9UY0145호',
        'kr_tm': '제40-2026-0140274호 (05류/31류)',
        'feed_type': '보조사료 / 미생물제 / 바실러스 서브틸리스(액상) / 반려동물',
        'feed_ing': '바실러스 서브틸리스 1.0 x 10⁷ cfu/g 이상, <span class="nw">부형제( 정제수 )</span>',
        'feed_raw': '바실러스 서브틸리스, 몬모릴로나이트, 비타민A, 비타민B12, 타우린, D-소르비톨, 아세트산 나트륨, 프로피온산 나트륨, L-lysine HCl, L-methionine, 포도당, 정제수',
        'legal_effs': [
            ('Ⅰ.', '간 기능 보호 및 지방간 개선에 도움'),
            ('Ⅱ.', '간 해독 활성화 및 장 건강 개선에 도움'),
            ('Ⅲ.', '항병력 증진 및 질병 회복 촉진에 도움'),
        ],
        'back_core': '1L 기준 · 몬모릴로나이트(고함량) · 타우린 2,000mg<br/>D-소르비톨 45g · L-lysine · L-methionine · Vit B12',
        'bk_gap': '0.25mm',
        'raw_tight': True,
        'tokens': {
            'band': '#ea580c',
            'tint': '#ffedd5',
            'pale': '#fff7ed',
            'border': '#fb923c',
            'primary': '#c2410c',
            'deep': '#7c2d12',
        },
    },
    {
        'num': '03',
        'badge': '03 RENAL DETOX',
        'ko_brand': '몬스멕타',
        'ko_sub': '레날 디톡스',
        'en_full': 'MONSMECTA™ RENAL DETOX',
        'tagline': '비뇨기 및 신장 건강 보조제',
        'color_name': '코발트 블루',
        'formula_pill': '1L 기준 · 몬모릴로나이트 · 비피더스 1.0×10¹¹ cfu/L · Vit A·D3·E',
        'pill_cls': 'pill-ultra',
        'pill_ty': '0.35mm',
        'front_effects': [
            '요소(Urea) 및 요독 배출 촉진에 도움',
            '인독실설페이트 흡착 제거 · 신장 안정화에 도움',
            '활력 증진 및 에너지 대사 유지에 도움',
        ],
        'reg_number': '제 XX9UY0145호',
        'kr_tm': '제40-2026-0140274호 (05류/31류)',
        'feed_type': '보조사료 / 미생물제 / 바실러스 서브틸리스(액상) / 반려동물',
        'feed_ing': '바실러스 서브틸리스 1.0 x 10⁷ cfu/g 이상, <span class="nw">부형제( 정제수 )</span>',
        'feed_raw': '바실러스 서브틸리스, 몬모릴로나이트, 비피도박테리움 롱검, 비타민A, 비타민D3, 비타민E, 아세트산 나트륨, 프로피온산 나트륨, 포도당, 정제수',
        'legal_effs': [
            ('Ⅰ.', '요소(Urea) 및 요독 배출 촉진에 도움'),
            ('Ⅱ.', '인독실설페이트 흡착 제거 · 신장 안정화에 도움'),
            ('Ⅲ.', '활력 증진 및 에너지 대사 유지에 도움'),
        ],
        'back_core': '1L 기준 · 몬모릴로나이트(고함량) · 비타민 A·D3·E<br/>Bifidobacterium longum 1.0×10¹¹ cfu/L',
        'bk_gap': '0.25mm',
        'tokens': {
            'band': '#1d4ed8',
            'tint': '#dbeafe',
            'pale': '#eff6ff',
            'border': '#60a5fa',
            'primary': '#1e40af',
            'deep': '#0f2557',
        },
    },
]


# ============================================================
# 장기 심볼 (A안: 전면 반려동물 영역 우측 상단 코너 배지)
#   - 01 오리지널: 장(intestine) · 02 헤파맥스: 간(liver) · 03 레날 디톡스: 신장(kidney)
#   - 인라인 SVG 그라데이션 id는 제품·슬롯별로 고유하게 재작성한다 (grad-organ-{num}-{a|b}-fill/stroke)
# ============================================================
ORGAN_SYMBOLS = {
    '01': {
        'label': '장 심볼',
        'ids': (('intestineFill', 'fill'), ('intestineStroke', 'stroke')),
        'svg': """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="장 심볼">
  <defs>
    <linearGradient id="intestineFill" x1="10" y1="10" x2="54" y2="56" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#E6F8EF"/>
      <stop offset="0.55" stop-color="#B4E8CF"/>
      <stop offset="1" stop-color="#7FD3AE"/>
    </linearGradient>
    <linearGradient id="intestineStroke" x1="8" y1="10" x2="56" y2="58" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#16A36A"/>
      <stop offset="1" stop-color="#046C4E"/>
    </linearGradient>
  </defs>
  <path d="M16.5 55.5 L16.5 24.5 C16.5 17.5, 22 13, 29 13 L35.5 13 C42.5 13, 48 17.5, 48 24.5 L48 55.5 L39 55.5 L39 26 C39 22.5, 37 20.5, 34 20.5 L30.5 20.5 C27.5 20.5, 25.5 22.5, 25.5 26 L25.5 55.5 Z"
        fill="url(#intestineFill)" stroke="url(#intestineStroke)" stroke-width="2.6"
        stroke-linejoin="round" stroke-linecap="round"/>
  <g fill="none" stroke="#0E8C5B" stroke-width="1.3" stroke-linecap="round" opacity="0.55">
    <path d="M17 31.8 L25 31.8"/>
    <path d="M17 40.0 L25 40.0"/>
    <path d="M17 48.2 L25 48.2"/>
    <path d="M39.5 31.8 L47.5 31.8"/>
    <path d="M39.5 40.0 L47.5 40.0"/>
    <path d="M39.5 48.2 L47.5 48.2"/>
    <path d="M29.2 13.2 L29.2 20.2"/>
    <path d="M35.2 13.2 L35.2 20.2"/>
  </g>
</svg>""",
    },
    '02': {
        'label': '간 심볼',
        'ids': (('liverFill', 'fill'), ('liverStroke', 'stroke')),
        'svg': """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="간 심볼">
  <defs>
    <linearGradient id="liverFill" x1="8" y1="10" x2="56" y2="54" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FDEBDD"/>
      <stop offset="0.55" stop-color="#F8C9A4"/>
      <stop offset="1" stop-color="#F0A369"/>
    </linearGradient>
    <linearGradient id="liverStroke" x1="6" y1="12" x2="58" y2="54" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#EA6B16"/>
      <stop offset="1" stop-color="#C24E08"/>
    </linearGradient>
  </defs>
  <path d="M33.2 16.4
           C 29.0 11.0, 18.4 9.8, 12.4 14.2
           C 6.8 18.4, 5.4 27.2, 7.2 35.8
           C 8.8 43.8, 13.2 50.6, 19.8 52.4
           C 24.0 53.6, 27.6 51.8, 30.8 51.6
           C 33.4 51.4, 34.7 48.8, 35.0 45.6
           C 38.8 44.4, 43.4 43.2, 48.6 41.6
           C 54.8 39.6, 59.2 34.8, 60.0 28.9
           C 60.6 24.3, 57.8 20.5, 53.2 20.8
           C 48.6 21.1, 45.2 24.7, 41.6 25.8
           C 38.6 26.7, 37.0 23.9, 36.0 20.9
           C 35.4 19.1, 34.2 17.5, 33.2 16.4 Z"
        fill="url(#liverFill)" stroke="url(#liverStroke)" stroke-width="2.6"
        stroke-linejoin="round" stroke-linecap="round"/>
  <path d="M34.0 18.4
           C 35.6 22.6, 34.4 27.6, 33.4 32.0
           C 32.6 36.0, 32.8 40.4, 34.3 44.4"
        fill="none" stroke="#EA6B16" stroke-width="1.5" stroke-linecap="round" opacity="0.6"/>
  <path d="M31.0 44.2
           C 28.8 44.2, 27.4 46.2, 27.7 48.4
           C 28.0 50.1, 29.8 50.9, 31.2 49.9
           C 32.7 48.8, 32.8 45.9, 31.0 44.2 Z"
        fill="#EA6B16" fill-opacity="0.22" stroke="#D85A0A" stroke-width="1.4" stroke-linejoin="round"/>
</svg>""",
    },
    '03': {
        'label': '신장 심볼',
        'ids': (('kidneyFill', 'fill'), ('kidneyStroke', 'stroke')),
        'svg': """<svg xmlns="http://www.w3.org/2000/svg" viewBox="5 6 54 52" role="img" aria-label="신장 심볼">
  <defs>
    <linearGradient id="kidneyFill" x1="10" y1="10" x2="54" y2="54" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#EAF1FD"/>
      <stop offset="0.55" stop-color="#BDD4FA"/>
      <stop offset="1" stop-color="#8EB4F4"/>
    </linearGradient>
    <linearGradient id="kidneyStroke" x1="10" y1="12" x2="54" y2="52" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#2B6BE6"/>
      <stop offset="1" stop-color="#1745A8"/>
    </linearGradient>
  </defs>
  <g fill="url(#kidneyFill)" stroke="url(#kidneyStroke)" stroke-width="2.6"
     stroke-linejoin="round" stroke-linecap="round">
    <path d="M24.2 11.2
             C 16.8 11.2, 11.4 17.4, 11.4 25.4
             C 11.4 32.8, 15.2 39.4, 20.0 43.0
             C 22.6 44.9, 25.6 44.2, 27.4 41.6
             C 28.9 39.4, 28.5 36.6, 27.0 34.2
             C 25.1 31.2, 25.1 27.6, 27.0 24.6
             C 28.6 22.0, 29.4 18.8, 27.8 15.7
             C 27.1 14.2, 25.8 11.2, 24.2 11.2 Z"/>
    <path d="M39.8 11.2
             C 47.2 11.2, 52.6 17.4, 52.6 25.4
             C 52.6 32.8, 48.8 39.4, 44.0 43.0
             C 41.4 44.9, 38.4 44.2, 36.6 41.6
             C 35.1 39.4, 35.5 36.6, 37.0 34.2
             C 38.9 31.2, 38.9 27.6, 37.0 24.6
             C 35.4 22.0, 34.6 18.8, 36.2 15.7
             C 36.9 14.2, 38.2 11.2, 39.8 11.2 Z"/>
  </g>
  <path d="M28.2 37.8 C 29.1 40.6, 28.8 43.4, 28.8 45.8 L 28.8 55.2"
        fill="none" stroke="#2B6BE6" stroke-width="2.3" stroke-linecap="round"/>
  <path d="M35.8 37.8 C 34.9 40.6, 35.2 43.4, 35.2 45.8 L 35.2 55.2"
        fill="none" stroke="#2B6BE6" stroke-width="2.3" stroke-linecap="round"/>
</svg>""",
    },
}


def build_symbol_badge(num: str, slot_key: str) -> str:
    """A안 코너 배지: 반려동물 영역 우측 상단 (Ø7.8mm, right 1.55mm, top 23.7mm)."""
    spec = ORGAN_SYMBOLS[num]
    svg = spec['svg']
    for old_id, kind in spec['ids']:
        new_id = f'grad-organ-{num}-{slot_key}-{kind}'
        assert f'id="{old_id}"' in svg and f'url(#{old_id})' in svg
        svg = svg.replace(f'id="{old_id}"', f'id="{new_id}"')
        svg = svg.replace(f'url(#{old_id})', f'url(#{new_id})')
    assert 'id="' in svg
    return f'<div class="sym-badge sym-pos-a" aria-hidden="true">{svg}</div>'



def load_logo_b64() -> str:
    with open(LOGO_PATH, 'rb') as f:
        return 'data:image/png;base64,' + base64.b64encode(f.read()).decode('ascii')


def load_pets_b64() -> str:
    with open(PETS_PATH, 'rb') as f:
        return 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode('ascii')


# 사양표 왼쪽 짙은 박스(.bk-k) 흰 글자 세로 중앙 미세 보정 (PDF 렌더 실측 기준, 제품별 행 순서: 종류·명칭 / 등록성분량 / 사용한 원료의 명칭 / 대상 / 효과 / 핵심 성분)
K_TEXT_NUDGE_MM = {
    '01': [-0.259, -0.126, 0.006, -0.259, -0.125, -0.127],
    '02': [-0.260, -0.127, 0.005, 0.006, -0.125, 0.136],
    '03': [-0.260, -0.127, 0.005, 0.006, -0.126, 0.136],
}

# 사양표 왼쪽 짙은 박스(.bk-k) 박스 자체의 행 구분선 사이 수직 중앙 미세 보정 (제품별 행 순서 동일, 2400dpi PDF 실측)
#  - 인쇄 렌더의 1px(0.265mm) 스냅 때문에 박스가 위·아래 구분선 중 한쪽에 붙는 행을 박스째로 반픽셀(0.133mm) 이동
#  - 1행은 아래 .bk-rows margin-top 으로 표 전체가 내려가 해결, 6행은 --r6-dy(0.22mm)로 기존 유지
#  - 흰 글자(.bk-k-t)는 박스 내부에 있으므로 박스와 함께 이동 (박스 내 정중앙 유지)
K_BOX_NUDGE_MM = {
    '01': [0, 0, 0, 0.133, 0, 0],
    '02': [0, 0, 0, -0.133, 0, 0],
    '03': [0, 0, 0, -0.133, 0, 0],
}

# 사양표 오른쪽 값(.bk-v) 행별 세로 미세 보정 (동일 행 순서, 2400dpi PDF 실측)
# 기준: 각 행의 '위 구분선 ↔ 첫 줄 윗선' 여백 ≈ '마지막 줄 아랫선 ↔ 아래 구분선' 여백
#   - 1행 위 경계 = 특허청 상표출원 아래 회색선(.bk-head border-bottom): .bk-rows margin-top 0.385mm(0.12 + 0.265, 1px)로 1행 박스 상단↔회색선 간격을 2·3·5행 박스↔구분선(0.265mm)과 동일하게 맞춤
#   - 3·4행: 쉼표 꼬리 때문에 글자 몸통이 위로 떠 보여 각 +0.09mm 하향(01 0.517/0.341·0.528/0.330, 02 0.517/0.332·0.528/0.330, 03 0.517/0.341·0.528/0.330mm)
#   - 사양표 글씨 크기 통일(2026-12-25): 02·03의 .bk-v도 01과 같은 4.08pt/1.22, .bk-k 4.05pt — 행 간격만 --bk-gap 0.25mm(01 0.22mm), 02 '사용한 원료의 명칭'은 bk-v-tight(−0.056em)로 3줄 유지
#   - 6행 아래 경계 = 용법 및 용량 박스(.bk-dose) 상단 테두리: 행 상단 여백 확보용 --r6-dy 0.22mm(아래 CSS) 적용 후 01 0.390/1.851, 02·03 0.316/1.776mm(02·03은 잉크 높이가 0.15mm 커서 같은 잉크 중심 01 −0.731 / 02·03 −0.730mm)
V_TEXT_NUDGE_MM = {
    '01': [0.054, 0.008, 0.140, 0.144, 0.059, -0.120],
    '02': [0.053, 0.011, 0.133, 0.149, 0.154, -0.202],
    '03': [0.053, 0.011, 0.138, 0.149, 0.194, -0.202],
}

# 용법 및 용량 박스(.bk-dose) 내부 텍스트 블록 수직 보정 (2400dpi PDF 실측: 테두리 안쪽↔제목 윗선 0.59mm, ↔마지막 줄 아랫선 0.70mm → 하단으로 0.054mm 이동해 양쪽 균등)
DOSE_TEXT_SHIFT_MM = 0.054

# 주의사항 박스(.bk-warn) 내부 텍스트 블록 수직 보정 (2400dpi PDF 실측: 테두리 안쪽↔제목 윗선 0.857mm, ↔마지막 줄 아랫선 0.670mm → 상단으로 0.094mm 이동해 양쪽 균등)
WARN_TEXT_SHIFT_MM = -0.094


def style_vars(tokens: dict) -> str:
    return (
        f"--c-band:{tokens['band']};"
        f"--c-tint:{tokens['tint']};"
        f"--c-pale:{tokens['pale']};"
        f"--c-border:{tokens['border']};"
        f"--c-primary:{tokens['primary']};"
        f"--c-deep:{tokens['deep']};"
    )


def build_front_html(prod: dict, pets_uri: str, badge_html: str = '') -> str:
    has_sub = bool(prod['ko_sub'])
    sub_cls = 'is-two-tier' if has_sub else 'is-single-tier'
    if has_sub:
        title_html = (
            f'<div class="a-main-title two-tier">{prod["ko_brand"]}<span class="tm-sup">™</span></div>'
            f'<div class="a-sub-title">{prod["ko_sub"]}</div>'
        )
    else:
        title_html = f'<div class="a-main-title">{prod["ko_brand"]}<span class="tm-sup">™</span></div>'

    en_len = len(prod['en_full'])
    en_cls = 'a-en-title'
    if en_len >= 20:
        en_cls += ' ultra-long'
    elif en_len >= 16:
        en_cls += ' long'

    eff_divs = '\n'.join(
        f'    <div><span class="a-dot">●</span><span>{eff}</span></div>'
        for eff in prod['front_effects']
    )

    badge_line = f'\n  {badge_html}' if badge_html else ''
    return f"""<section class="front front-a {sub_cls}" contenteditable="true">{badge_line}
  <div class="a-top-row">
    <span class="a-tag"><span class="a-tag-t">S&amp;J ADVANCED VET FORMULA</span></span>
  </div>
  <div class="a-hero">
    <div class="a-sub-desc">{prod['tagline']}</div>
    {title_html}
    <div class="a-en-wrap">
      <span class="a-en-line"></span>
      <span class="{en_cls}">{prod['en_full']}</span>
      <span class="a-en-line"></span>
    </div>
  </div>
  <div class="a-pets-wrap">
    <img class="a-pets" src="{pets_uri}" alt="반려견과 반려묘"/>
  </div>
  <div class="a-formula-pill {prod['pill_cls']}"><span style="transform:translateY({prod['pill_ty']});">{prod['formula_pill']}</span></div>
  <div class="a-benefits">
{eff_divs}
  </div>
  <div class="a-foot">
    <span class="a-volume"><span>100 mL</span> <small>· 반려견·반려묘</small></span>
  </div>
</section>"""


def build_back_html(prod: dict, logo_uri: str) -> str:
    k_ty = K_TEXT_NUDGE_MM[prod['num']]
    k_dy = K_BOX_NUDGE_MM[prod['num']]
    v_ty = V_TEXT_NUDGE_MM[prod['num']]
    eff_items = ''.join(
        f'<div class="bk-eff-item"><span class="bk-roman">{roman}</span><span>{txt}</span></div>'
        for roman, txt in prod['legal_effs']
    )
    eff_html = f'<div class="bk-eff-list">{eff_items}</div>'
    gap_style = f' style="--bk-gap:{prod["bk_gap"]}"' if prod.get('bk_gap') else ''
    raw_cls = 'bk-v bk-v-tight' if prod.get('raw_tight') else 'bk-v'

    return f"""<section class="back back-a"{gap_style} contenteditable="true">
  <div class="bk-head">
    <div class="bk-reg">
      <span class="bk-reg-lbl">사료의 성분등록번호 :</span>
      <span class="bk-reg-val">{prod['reg_number']}</span>
    </div>
    <div class="bk-tm">
      <span>🇰🇷 특허청 상표출원</span>
      <b>{prod['kr_tm']}</b>
    </div>
  </div>
  <div class="bk-rows">
    <div class="bk-r"><span class="bk-k" style="--k-dy:{k_dy[0]}mm"><span class="bk-k-t" style="--k-ty:{k_ty[0]}mm">종류·명칭<br/>형태·용도</span></span><span class="bk-v" style="--v-ty:{v_ty[0]}mm">{prod['feed_type']}</span></div>
    <div class="bk-r"><span class="bk-k" style="--k-dy:{k_dy[1]}mm"><span class="bk-k-t" style="--k-ty:{k_ty[1]}mm">등록성분량</span></span><span class="bk-v" style="--v-ty:{v_ty[1]}mm">{prod['feed_ing']}</span></div>
    <div class="bk-r"><span class="bk-k" style="--k-dy:{k_dy[2]}mm"><span class="bk-k-t" style="--k-ty:{k_ty[2]}mm">사용한<br/>원료의 명칭</span></span><span class="{raw_cls}" style="--v-ty:{v_ty[2]}mm">{prod['feed_raw']}</span></div>
    <div class="bk-r"><span class="bk-k" style="--k-dy:{k_dy[3]}mm"><span class="bk-k-t" style="--k-ty:{k_ty[3]}mm">대상</span></span><span class="bk-v" style="--v-ty:{v_ty[3]}mm">반려견, 반려묘</span></div>
    <div class="bk-r"><span class="bk-k" style="--k-dy:{k_dy[4]}mm"><span class="bk-k-t" style="--k-ty:{k_ty[4]}mm">효과</span></span><span class="bk-v" style="--v-ty:{v_ty[4]}mm">{eff_html}</span></div>
    <div class="bk-r"><span class="bk-k" style="--k-dy:{k_dy[5]}mm"><span class="bk-k-t" style="--k-ty:{k_ty[5]}mm">핵심 성분</span></span><span class="bk-v" style="--v-ty:{v_ty[5]}mm">{prod['back_core']}</span></div>
  </div>
  <div class="bk-dose" style="--dose-ty:{DOSE_TEXT_SHIFT_MM}mm">
    <div class="bk-dose-ttl">용법 및 용량</div>
    <div class="bk-dose-main">1일 2~3회 · 1회 2 mL (1 mL 펌프 2회 / 2 mL 펌프 1회)<br/>5 kg 기준 <span class="bk-dose-sub">· 증상에 따라 조절 가능</span></div>
  </div>
  <div class="bk-warn" style="--warn-ty:{WARN_TEXT_SHIFT_MM}mm">
    <div class="bk-warn-ttl">▲ 주의사항</div>
    <div class="bk-warn-txt">
      <div class="bk-warn-item"><span class="bk-warn-no">1)</span><span class="bk-warn-body">직사광선을 피하여 서늘한 곳에 보관하십시오.</span></div>
      <div class="bk-warn-item"><span class="bk-warn-no">2)</span><span class="bk-warn-body">제품특성상 가라앉는 성분들이 있어서 <b>흔들어서 사용</b> 하십시오.</span></div>
      <div class="bk-warn-item"><span class="bk-warn-no">3)</span><span class="bk-warn-body">제품에 대하여 문의하실 경우 제조원 또는 판매원으로 연락하여 주시기 바랍니다.</span></div>
    </div>
  </div>
  <div class="bk-meta-bar">
    <span><span class="bk-mlbl">포장단위:</span><b>100ml</b></span>
    <span><span class="bk-mlbl">제조일자:</span><b>2026.12.15</b></span>
    <span><span class="bk-mlbl">유통기한:</span><b>제조일로부터 18개월</b></span>
    <span class="bk-recycle">
      <svg width="2.6mm" height="2.4mm" viewBox="0 0 110 100" style="flex:none;"><path d="M55 6 L104 88 L6 88 Z" fill="none" stroke="currentColor" stroke-width="7.5" stroke-linejoin="round"/><text x="55" y="75" font-size="19" font-weight="900" text-anchor="middle" fill="currentColor" letter-spacing="-1">플라스틱</text></svg>
      <b>OTHER</b>
    </span>
  </div>
  <div class="bk-footer">
    <div class="bk-co-seller">
      <div class="bk-co-top"><span class="bk-badge-co"><span class="bk-badge-t">위탁제조판매원</span></span><img class="bk-logo" src="{logo_uri}" alt="S&amp;J"/><b>에스앤제이동물병원</b><span class="bk-tel">TEL 031-321-6562</span></div>
      <div class="bk-addr">경기도 용인시 포곡읍 선장1로 98-8</div>
    </div>
    <div class="bk-co-maker">
      <div class="bk-co-top"><span class="bk-badge-co maker"><span class="bk-badge-t">제조원</span></span> <b>엠오바이오</b> <span class="bk-tel">TEL 031-458-1240</span></div>
      <div class="bk-addr">경기도 화성시 팔탄면 석포로 74번길 10-25</div>
    </div>
  </div>
</section>"""


def build_sheet_slot(prod: dict, logo_uri: str, pets_uri: str, slot_key: str = 'a') -> str:
    css_vars = style_vars(prod['tokens'])
    badge_html = build_symbol_badge(prod['num'], slot_key)
    front_html = build_front_html(prod, pets_uri, badge_html)
    back_html = build_back_html(prod, logo_uri)
    return f"""<div class="sheet-wrap" style="{css_vars}">
  <div class="sheet-bleed"></div>
  <div class="crop-v tl"></div><div class="crop-h tl"></div>
  <div class="crop-v tr"></div><div class="crop-h tr"></div>
  <div class="crop-v bl"></div><div class="crop-h bl"></div>
  <div class="crop-v br"></div><div class="crop-h br"></div>
  <div class="overlap-guide-r" title="우 2mm 겹침선"></div>
  <main class="sheet">
    <div class="glue glue-l"></div>
    {front_html}
    <div class="glue glue-m"></div>
    {back_html}
    <div class="glue glue-r"></div>
  </main>
</div>"""


def build_a4_page_html(prod: dict, logo_uri: str, pets_uri: str, page_idx: int, total_pages: int) -> str:
    prod_label = f"{prod['num']} {prod['ko_brand']} {prod['ko_sub'] or '오리지널'} 100mL"
    page_tag = f" ({page_idx}/{total_pages}p)" if total_pages > 1 else ""
    slot_a = build_sheet_slot(prod, logo_uri, pets_uri, 'a')
    slot_b = build_sheet_slot(prod, logo_uri, pets_uri, 'b')

    return f"""<div class="a4-page zoom-lg" id="a4Page{page_idx}">
  <div class="a4-top-guide">
    <div>
      <div class="a4-guide-ttl">{prod_label} — 화이트형 안 2 (상·하 360° 샌드위치 · 인쇄 수정본) A4 2구{page_tag}</div>
      <div class="a4-guide-sub">A4 세로 · 배율 100%(실제 크기) · 여백 없음 · 배경 그래픽 켜기 | 재단 규격 117×78mm (상하 도련 각 2mm, 우겹침 여유 1.8mm 안쪽 들임)</div>
    </div>
    <div class="ruler-box">
      <span>실측 눈금자</span>
      <div class="ruler-bar">
        <i class="t0"></i><i class="t1"></i><i class="t2"></i><i class="t3"></i><i class="t4"></i><i class="t5"></i>
        <span class="l">0</span><span class="r">50mm</span>
      </div>
    </div>
  </div>

  <div class="a4-half">
    <div class="slot-label">▲ 상단 라벨 [{prod['num']}] — 안 2 · 상·하 360° {prod['color_name']} 샌드위치형 (117 × 78 mm · 도련 포함)</div>
    {slot_a}
  </div>

  <div class="mid-cut"></div>

  <div class="a4-half">
    <div class="slot-label">▼ 하단 라벨 [{prod['num']}] — 안 2 · 상·하 360° {prod['color_name']} 샌드위치형 (117 × 78 mm · 도련 포함)</div>
    {slot_b}
  </div>

  <div class="a4-bot-guide">
    ✂️ 외곽 재단선(117×78mm)을 따라 재단하세요 (상단 360° 띠 4.2mm + 도련 2mm = 6.2mm, 뒷면 표 우측 테두리 우2mm 겹침선 안쪽 1.8mm 들임) · 에스앤제이동물병원 (031-321-6562)
  </div>
</div>"""


CSS = """
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;800;900&family=Orbitron:wght@700;900&display=swap');

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
  word-break: keep-all;
}

body {
  margin: 0;
  background: #e2e8f0;
  font-family: var(--label-font, "Noto Sans KR", "Malgun Gothic", "맑은 고딕", sans-serif);
  color: #0f172a;
}

.tools {
  position: sticky;
  top: 0;
  z-index: 50;
  background: #ffffff;
  border-bottom: 1px solid #cbd5e1;
  padding: 10px 16px;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: center;
  gap: 10px;
  font-size: 13px;
  box-shadow: 0 2px 10px rgba(15, 23, 42, 0.08);
}
.tools .ttl-pill {
  background: #ecfdf5;
  color: #065f46;
  border: 1px solid #a7f3d0;
  border-radius: 999px;
  padding: 4px 12px;
  font-weight: 800;
  font-size: 12.5px;
}
.tools button.primary {
  background: #065f46;
  color: #ffffff;
  border: none;
  border-radius: 6px;
  padding: 7px 14px;
  font-size: 13px;
  font-weight: 800;
  cursor: pointer;
}
.tools button.primary:hover { filter: brightness(1.08); }
.tools label {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  font-weight: 600;
  color: #334155;
}
.tools select {
  font-size: 13px;
  padding: 4px 8px;
  border: 1px solid #94a3b8;
  border-radius: 4px;
}

.a4-page {
  width: 210mm;
  height: 297mm;
  background: #ffffff;
  margin: 18px auto;
  padding: 8mm 0 8mm 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: space-between;
  box-shadow: 0 12px 32px rgba(15, 23, 42, 0.16);
  position: relative;
}
@media screen {
  body { min-width: 880px; padding-bottom: 24px; }
  .a4-page.zoom-lg { zoom: 1.15; }
}

.a4-top-guide {
  width: 186mm;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 0.25mm solid #cbd5e1;
  padding-bottom: 2mm;
  margin-bottom: auto;
  min-height: 18.64mm;
  flex: none;
}
.a4-guide-ttl {
  font-size: 8.5pt;
  font-weight: 800;
  color: #0f172a;
}
.a4-guide-sub {
  font-size: 6.8pt;
  color: #475569;
  margin-top: 0.5mm;
}
.ruler-box {
  display: flex;
  align-items: center;
  gap: 2mm;
  font-size: 7pt;
  color: #334155;
  font-family: monospace;
}
.ruler-bar {
  width: 50mm;
  height: 4mm;
  border: 0.28mm solid #0f172a;
  border-top: none;
  position: relative;
}
.ruler-bar i {
  position: absolute;
  top: 0;
  width: 0.25mm;
  height: 2mm;
  background: #0f172a;
}
.ruler-bar i.t0 { left: 0; height: 3mm; }
.ruler-bar i.t1 { left: 10mm; }
.ruler-bar i.t2 { left: 20mm; }
.ruler-bar i.t3 { left: 30mm; }
.ruler-bar i.t4 { left: 40mm; }
.ruler-bar i.t5 { right: 0; height: 3mm; }
.ruler-bar span {
  position: absolute;
  bottom: 0.35mm;
  font-size: 5pt;
  font-weight: 700;
  line-height: 1;
}
.ruler-bar span.l { left: 0.8mm; }
.ruler-bar span.r { right: 0.8mm; }

.a4-half {
  width: 210mm;
  flex: none;
  height: 478px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  position: relative;
}
.slot-label {
  font-size: 7.1pt;
  font-weight: 800;
  color: #475569;
  margin-bottom: 7.4mm;
  letter-spacing: 0.015em;
}
.hide-guides .slot-label {
  visibility: hidden;
}

.sheet-wrap {
  position: relative;
  width: 117mm;
  height: 78mm;
  flex: none;
  overflow: visible;
}

/* 상하 각 2mm 도련(Bleed) + 재단 내부 상단 4.2mm 컬러 띠 (총 상단 6.2mm 솔리드 띠) */
.sheet-bleed {
  position: absolute;
  top: -2.0mm;
  bottom: -2.0mm;
  left: 0;
  right: 0;
  height: 82mm;
  z-index: 0;
  pointer-events: none;
  background: linear-gradient(
    180deg,
    var(--c-band) 0%,
    var(--c-band) 7.55%,
    var(--c-tint) 9.8%,
    #ffffff 12.4%,
    #ffffff 74.0%,
    var(--c-tint) 85.8%,
    var(--c-band) 97.4%,
    var(--c-band) 100%
  ) !important;
}

/* 도련(-2mm)을 침범하지 않고 정확한 117×78mm 재단 모서리를 가리키는 외곽 재단선 */
.crop-v {
  position: absolute;
  width: 0;
  height: 3.4mm;
  border-left: 0.24mm solid #475569;
  pointer-events: none;
  z-index: 4;
}
.crop-v.tl { top: -5.8mm; left: 0; }
.crop-v.tr { top: -5.8mm; right: 0; }
.crop-v.bl { bottom: -5.8mm; left: 0; }
.crop-v.br { bottom: -5.8mm; right: 0; }

.crop-h {
  position: absolute;
  height: 0;
  width: 3.8mm;
  border-top: 0.24mm solid #475569;
  pointer-events: none;
  z-index: 4;
}
.crop-h.tl { top: 0; left: -4.6mm; }
.crop-h.tr { top: 0; right: -4.6mm; }
.crop-h.bl { bottom: 0; left: -4.6mm; }
.crop-h.br { bottom: 0; right: -4.6mm; }

/* 우 2mm 겹침 기준선 (뒷면 표 우측 테두리는 이 선보다 1.8mm 안쪽) */
.overlap-guide-r {
  position: absolute;
  top: 0;
  bottom: 0;
  right: 2.0mm;
  width: 0;
  border-left: 0.16mm dashed rgba(100, 116, 139, 0.50);
  pointer-events: none;
  z-index: 3;
}

.mid-cut {
  width: 186mm;
  border-top: 1px dashed #94a3b8;
  flex: none;
}
.hide-guides .crop-v,
.hide-guides .crop-h,
.hide-guides .overlap-guide-r,
.hide-guides .mid-cut {
  display: none !important;
}
.hide-guides .sheet {
  outline: none !important;
}

.a4-bot-guide {
  width: 186mm;
  text-align: center;
  font-size: 6.7pt;
  color: #475569;
  border-top: 0.2mm solid #e2e8f0;
  padding-top: 2mm;
  margin-top: auto;
  flex: none;
}

/* ========================================================= */
/* === 라벨 시트: 117 × 78 mm (좌7 + 전50.5 + 중7 + 후48.7 + 우3.8) === */
/* ========================================================= */
.sheet {
  width: 117mm;
  height: 78mm;
  display: grid;
  grid-template-columns: 7mm 50.5mm 7mm 48.7mm 3.8mm;
  grid-template-rows: 78mm;
  outline: 0.18mm dashed rgba(100, 116, 139, 0.65);
  position: relative;
  z-index: 1;
  overflow: hidden;
  background: transparent;
}
.glue {
  background: transparent;
  height: 78mm;
}
.front {
  width: 50.5mm;
  height: 73.0mm;
  margin-top: 4.2mm;
  margin-bottom: 0.8mm;
  overflow: hidden;
  min-width: 0;
  min-height: 0;
  position: relative;
}
.back {
  width: 48.7mm;
  height: 73.0mm;
  margin-top: 4.2mm;
  margin-bottom: 0.8mm;
  overflow: hidden;
  min-width: 0;
  min-height: 0;
  position: relative;
}

/* ========================================================= */
/* === 전면 디자인 (.front-a): 로고 균형 축소 + 하단 여백 확보 === */
/* ========================================================= */
.front-a {
  position: relative;
  border: 0.28mm solid var(--c-deep);
  border-radius: 1.6mm;
  background: transparent;
  padding: 1.0mm 2.72mm 1.75mm 2.72mm;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: space-between;
  text-align: center;
}
.a-top-row {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.8mm;
}
.a-tag {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
  font-size: 4.45pt;
  font-weight: 800;
  color: var(--c-deep);
  background: #ffffff;
  border: 0.24mm solid var(--c-primary);
  border-radius: 1.05mm;
  padding: 0.42mm 1.15mm 0.48mm 1.15mm;
  letter-spacing: -0.015em;
  white-space: nowrap;
}
/* 헤더 알약 글씨 정중앙 정렬: 알약 테두리 안쪽 윗선↔대문자 윗선 == 대문자 아랫선↔테두리 안쪽 아랫선 (2400dpi 실측 ±0.015mm) */
.a-tag-t {
  display: block;
  transform: translateY(0.190mm);
}
.a-hero {
  width: 100%;
  height: 15.8mm;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 0.42mm;
}
.front-a.is-two-tier .a-hero {
  gap: 0.22mm;
}
.a-sub-desc {
  font-size: 5.15pt;
  font-weight: 800;
  color: var(--c-primary);
  letter-spacing: -0.025em;
  line-height: 1.15;
  white-space: nowrap;
  max-width: 100%;
}
.a-main-title {
  font-size: 20.5pt;
  font-weight: 900;
  color: var(--c-deep);
  letter-spacing: -0.045em;
  line-height: 1.02;
}
.a-main-title.two-tier {
  font-size: 13.6pt;
  color: #0f172a;
  letter-spacing: -0.04em;
  line-height: 1.0;
}
.a-sub-title {
  font-size: 16.2pt;
  font-weight: 900;
  color: var(--c-primary);
  letter-spacing: -0.048em;
  line-height: 1.0;
  white-space: nowrap;
}
.tm-sup {
  font-size: 0.48em;
  vertical-align: super;
  margin-left: 0.3mm;
  font-weight: 800;
}
.a-en-wrap {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 1.1mm;
}
.a-en-line {
  flex: 1;
  height: 0.30mm;
  background: linear-gradient(90deg, transparent, var(--c-band));
}
.a-en-line:last-child {
  background: linear-gradient(90deg, var(--c-band), transparent);
}
.a-en-title {
  font-family: 'Orbitron', sans-serif;
  font-size: 7.0pt;
  font-weight: 900;
  color: var(--c-primary);
  letter-spacing: 0.10em;
  white-space: nowrap;
}
.a-en-title.long {
  font-size: 5.15pt;
  letter-spacing: 0.04em;
}
.a-en-title.ultra-long {
  font-size: 4.70pt;
  letter-spacing: 0.025em;
}

/* 중앙 강아지·고양이 일러스트 (3종 동일 높이·여백 통일) */
.a-pets-wrap {
  width: 100%;
  height: 19.6mm;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto;
  flex: none;
}
.front-a.is-two-tier .a-pets-wrap {
  width: 100%;
  height: 19.6mm;
}
.a-pets {
  width: 100%;
  height: 100%;
  object-fit: contain;
  mix-blend-mode: multiply;
  display: block;
}

/* 핵심 성분 캡슐 + 3줄 효능 박스 세로 균등 배치 & 3종 100% 동일 규격 통일 */
.a-formula-pill {
  width: 97%;
  height: 4.2mm;
  display: flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
  background: var(--c-tint);
  color: var(--c-deep);
  border: 0.22mm solid var(--c-border);
  border-radius: 999px;
  font-size: 4.78pt;
  font-weight: 800;
  padding: 0 0.85mm;
  letter-spacing: -0.036em;
  white-space: nowrap;
  flex: none;
}
.a-formula-pill > span {
  display: inline-flex;
  align-items: center;
  line-height: 1;
}
.a-formula-pill.pill-dense {
  font-size: 4.44pt;
  letter-spacing: -0.040em;
}
.a-formula-pill.pill-ultra {
  font-size: 4.16pt;
  letter-spacing: -0.046em;
  padding: 0 0.65mm;
}
.a-benefits {
  width: 97%;
  height: 11.4mm;
  background: rgba(255, 255, 255, 0.96);
  border: 0.26mm solid var(--c-border);
  border-radius: 1.5mm;
  padding: 1.235mm 1.25mm 1.125mm 1.25mm;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 0.95mm;
  text-align: left;
  font-size: 4.76pt;
  font-weight: 800;
  color: var(--c-deep);
  letter-spacing: -0.036em;
  line-height: 1.25;
  flex: none;
}
.a-benefits > div {
  display: flex;
  align-items: center;
  gap: 0.62mm;
  white-space: nowrap;
  line-height: 1.20;
}
.a-dot {
  color: var(--c-primary);
  font-size: 3.8pt;
  line-height: 1;
  flex: none;
  transform: translateY(-0.08mm);
}
.a-foot {
  width: 100%;
  display: flex;
  justify-content: center;
  padding: 0;
}
.a-volume {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.85mm;
  height: 5.0mm;
  font-size: 9.2pt;
  font-weight: 900;
  color: #0f172a;
  background: #ffffff;
  border: 0.44mm solid var(--c-primary);
  border-radius: 999px;
  padding: 0 3.0mm;
  line-height: 1;
  box-shadow: 0 0.35mm 1.0mm rgba(15, 23, 42, 0.14);
  white-space: nowrap;
}
.a-volume > span {
  display: inline-flex;
  align-items: center;
  line-height: 1;
  transform: translateY(-0.133mm);
}
.a-volume small {
  display: inline-flex;
  align-items: center;
  line-height: 1;
  font-size: 4.9pt;
  font-weight: 800;
  color: var(--c-primary);
  transform: translateY(-0.15mm);
}

/* ========================================================= */
/* === 장기 심볼 코너 배지 (A안: 반려동물 영역 우측 상단) === */
/* ========================================================= */
.sym-badge {
  position: absolute;
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  background: radial-gradient(circle at 50% 42%, #ffffff 58%, var(--c-pale) 100%);
  border: 0.36mm solid var(--c-primary);
  box-shadow: 0 0.28mm 0.85mm rgba(15, 23, 42, 0.16);
  pointer-events: none;
  z-index: 6;
}
.sym-badge > svg { display: block; width: 100%; height: 100%; }
.sym-pos-a { width: 7.8mm; height: 7.8mm; right: 1.55mm; top: 23.7mm; padding: 1.05mm; }

/* ========================================================= */
/* === 후면 법정표시부 (.back-a: 48.7 × 73.0 mm · 상단 띠 하단 밀착) === */
/* ========================================================= */
.back {
  background: #ffffff !important;
  border: 0.28mm solid var(--c-deep);
  border-radius: 1.6mm;
  padding: 0.78mm 0.98mm 0.80mm 0.98mm;
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
  color: #0f172a;
}
.bk-head {
  border-bottom: 0.20mm solid #cbd5e1;
  padding-bottom: 0.34mm;
  display: flex;
  flex-direction: column;
  gap: 0.18mm;
}
.bk-reg {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
}
.bk-reg-lbl {
  font-size: 4.40pt;
  font-weight: 800;
  color: var(--c-deep);
}
.bk-reg-val {
  font-size: 4.85pt;
  font-weight: 900;
  color: #0f172a;
}
.bk-tm {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  font-size: 4.00pt;
  color: #334155;
}
.bk-tm b {
  color: var(--c-deep);
  font-weight: 800;
}

.bk-rows {
  display: flex;
  flex-direction: column;
  /* 02·03은 01과 같은 글씨 크기(4.08pt/1.22)로 1~6행을 채우느라 행 간격만 0.25mm로 미세 확대 */
  gap: var(--bk-gap, 0.22mm);
  /* 1행 짙은 박스 상단이 상단 회색선에 붙지 않도록 2·3·5행 박스↔구분선 간격(0.265mm, 1px)만큼 내림 */
  margin-top: 0.385mm;
}
.bk-r {
  display: grid;
  grid-template-columns: 11.4mm minmax(0, 1fr);
  gap: 0.55mm;
  align-items: stretch;
  border-bottom: 0.14mm solid #e2e8f0;
  padding-bottom: var(--bk-pad, 0.20mm);
}
.bk-r:last-child {
  border-bottom: none;
  padding-bottom: 0;
  /* 6행(핵심 성분) 첫 줄이 위 구분선에 붙지 않도록 오른쪽 값·짙은 박스만 함께 아래로 미세 이동 */
  --r6-dy: 0.22mm;
}
.bk-r:last-child .bk-k {
  transform: translateY(calc(var(--k-dy, 0mm) + var(--r6-dy, 0mm)));
}
.bk-k {
  transform: translateY(var(--k-dy, 0mm));
  background: var(--c-deep);
  color: #ffffff;
  border-radius: 0.60mm;
  font-size: 4.05pt;
  font-weight: 800;
  padding: 0.30mm 0.20mm 0.20mm 0.20mm;
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
  line-height: 1.12;
  letter-spacing: -0.025em;
}
.bk-k-t {
  display: block;
  transform: translateY(var(--k-ty, 0mm));
}
.bk-v {
  font-size: 4.08pt;
  font-weight: 600;
  color: #0f172a;
  line-height: 1.22;
  letter-spacing: -0.028em;
  display: block;
  align-self: center;
  overflow-wrap: break-word;
  word-break: keep-all;
  transform: translateY(calc(var(--v-ty, 0mm) + var(--r6-dy, 0mm)));
}
.bk-eff-list {
  display: flex;
  flex-direction: column;
  gap: 0.12mm;
  width: 100%;
}
.bk-eff-item {
  display: grid;
  grid-template-columns: 2.6mm minmax(0, 1fr);
  gap: 0.30mm;
  align-items: start;
}
.bk-roman {
  font-weight: 800;
  color: var(--c-deep);
  white-space: nowrap;
}
.nw {
  white-space: nowrap;
}
.bk-nowrap-tight {
  white-space: nowrap;
  letter-spacing: -0.055em;
}
/* 02 사용한 원료의 명칭 3줄 유지: 01과 같은 4.08pt에서 4줄로 늘어나면 6행↔용법 박스가 붙어버려
   글자 크기는 그대로 두고 자간만 -0.056em으로 좁혀 3줄로 맞춤 */
.bk-v-tight {
  letter-spacing: -0.056em;
}

.bk-dose {
  margin-top: auto;
  background: var(--c-pale);
  border: 0.20mm solid var(--c-border);
  border-radius: 0.9mm;
  padding: 0.56mm 0.65mm 0.56mm 0.65mm;
  flex: none;
}
.bk-dose-ttl {
  font-size: 4.25pt;
  font-weight: 900;
  color: var(--c-deep);
  line-height: 1.12;
  margin-bottom: 0.12mm;
  /* 2400dpi PDF 실측 기준: 테두리 안쪽↔제목 윗선 / 마지막 줄 아랫선 여백 균등 보정 */
  transform: translateY(var(--dose-ty, 0mm));
}
.bk-dose-main {
  font-size: 4.25pt;
  font-weight: 800;
  color: #0f172a;
  line-height: 1.18;
  transform: translateY(var(--dose-ty, 0mm));
}
.bk-dose-sub {
  font-size: 3.90pt;
  font-weight: 600;
  color: #475569;
}

.bk-warn {
  margin-top: 1.56mm;
  background: #fff1f2;
  border: 0.20mm solid #fecdd3;
  border-radius: 0.9mm;
  padding: 0.585mm 0.65mm 0.435mm 0.65mm;
  flex: none;
}
.bk-warn-ttl {
  font-size: 4.20pt;
  font-weight: 900;
  color: #be123c;
  line-height: 1.14;
  margin-bottom: 0.14mm;
  transform: translateY(var(--warn-ty, 0mm));
}
.bk-warn-txt {
  font-size: 3.85pt;
  font-weight: 600;
  color: #334155;
  line-height: 1.23;
  transform: translateY(var(--warn-ty, 0mm));
}
/* 1)·2)·3) 내어쓰기: 번호 칸 폭 고정(3) + 공백 = 6px = 1.5875mm) → 줄바꿈 줄은 ‘제’와 같은 세로선에 왼쪽 맞춤 */
.bk-warn-item {
  display: grid;
  grid-template-columns: 1.5875mm minmax(0, 1fr);
  align-items: start;
}
.bk-warn-no {
  display: block;
  white-space: nowrap;
}
.bk-warn-body {
  display: block;
  min-width: 0;
}
.bk-warn-txt b {
  color: #be123c;
  font-weight: 900;
}

.bk-meta-bar {
  margin-top: 1.64mm;
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: #f8fafc;
  border: 0.16mm solid #cbd5e1;
  border-radius: 0.65mm;
  padding: 0.30mm 0.40mm;
  font-size: 3.25pt;
  line-height: 1;
  letter-spacing: -0.03em;
  color: #1e293b;
  white-space: nowrap;
  gap: 0.18mm;
  overflow: hidden;
  flex: none;
}
.bk-meta-bar > span {
  display: inline-flex;
  align-items: center;
  line-height: 1;
}
.bk-mlbl { color: #64748b; font-weight: 700; margin-right: 0.12mm; }
.bk-meta-bar b { color: #0f172a; font-weight: 900; }
.bk-recycle {
  display: inline-flex;
  align-items: center;
  gap: 0.20mm;
  color: var(--c-deep);
  flex: none;
}
.bk-recycle b {
  font-size: 3.25pt;
  color: var(--c-deep);
}

.bk-footer {
  margin-top: 1.56mm;
  border: 0.20mm solid var(--c-deep);
  border-radius: 0.85mm;
  /* 2400dpi PDF 실측: 테두리 안쪽↔위탁제조판매원 배지 0.529mm · 위탁 주소↔구분선 0.413mm ·
     구분선↔제조원 배지 0.529mm · 화성시 주소↔테두리 안쪽 0.677mm
     (이전 gap 0.658mm는 구분선 아래만 0.794mm로 벌어져 제조원 블록 전체가 아래로 치우쳐 보였음.
      gap 0.658→0.529mm로 제조원 블록을 구분선 쪽으로 올리고, 줄어든 높이만큼 padding-bottom 0.525→0.654mm로 되돌려
      푸터 전체 높이(바깥 테두리 위치)는 그대로 유지) */
  padding: 0.515mm 0.58mm 0.654mm 0.58mm;
  display: flex;
  flex-direction: column;
  gap: 0.529mm;
  background: #ffffff;
  flex: none;
}
.bk-co-seller {
  display: flex;
  flex-direction: column;
  gap: 0.22mm;
  border-bottom: 0.14mm solid #e2e8f0;
  padding-bottom: 0.442mm;
}
.bk-logo {
  width: 2.50mm;
  height: 2.50mm;
  object-fit: contain;
  flex: none;
  display: block;
  transform: translateY(-0.097mm);
}
.bk-co-maker {
  display: flex;
  flex-direction: column;
  gap: 0.22mm;
  min-width: 0;
  flex: 1;
}
.bk-co-top {
  display: flex;
  align-items: center;
  gap: 0.45mm;
  font-size: 3.95pt;
  white-space: nowrap;
}
.bk-badge-co {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  height: 8px;
  line-height: 1;
  background: var(--c-deep);
  color: #ffffff;
  font-size: 3.55pt;
  font-weight: 800;
  padding: 0 0.48mm 0.12mm 0.48mm;
  border-radius: 0.42mm;
  flex: none;
  --bk-badge-ty: -0.061mm;
  /* 위탁제조판매원: 2400dpi 실측 좌 0.6350 / 우 0.4762mm (글자 잉크가 우측으로 0.0794mm 치우침)
     → translateX -0.0874mm로 잉크 중심을 박스 중앙에 맞춤 (실측 좌 0.5503 / 우 0.5609, 차이 -0.0106mm; 1px 스냅 범위) */
  --bk-badge-tx: -0.0874mm;
}
.bk-badge-co.maker {
  background: var(--c-deep);
  /* 제조원 블록이 구분선 쪽으로 1px(0.2646mm) 올라가며 배지 글자 스냅 위상이 위탁제조판매원과 같아짐 →
     2400dpi 실측 정중앙값도 위탁제조판매원과 동일한 -0.061mm (상 0.4657/하 0.4762mm, 중심 -0.0053mm).
     0.204mm로 두면 배지 박스는 1px 위로 그려지는데 글자는 그대로라 0.26mm 아래로 치우침. */
  --bk-badge-ty: -0.061mm;
  /* 제조원: 2400dpi 실측 좌 0.6033 / 우 0.4762mm (잉크가 우측으로 0.0635mm 치우침)
     → translateX -0.0660mm로 보정 (실측 좌 0.5397 / 우 0.5397~0.5292, 차이 0~+0.0106mm) */
  --bk-badge-tx: -0.0660mm;
}
.bk-badge-t {
  display: block;
  transform: translate(var(--bk-badge-tx, 0mm), var(--bk-badge-ty, 0mm));
}
.bk-co-top b {
  color: #0f172a;
  font-weight: 900;
  transform: translateY(-0.010mm);
}
.bk-tel {
  margin-left: auto;
  color: var(--c-primary);
  font-weight: 800;
  transform: translateY(-0.014mm);
}
.bk-addr {
  font-size: 3.70pt;
  color: #475569;
  font-weight: 600;
  line-height: 1.12;
}

@page {
  size: A4 portrait;
  margin: 0;
}
@media print {
  html, body {
    width: 210mm !important;
    height: auto !important;
    margin: 0 !important;
    padding: 0 !important;
    background: #ffffff !important;
    overflow: visible !important;
  }
  .tools { display: none !important; }
  .a4-page, .a4-page.zoom-lg {
    zoom: 1 !important;
    width: 210mm !important;
    height: 296.5mm !important;
    margin: 0 !important;
    box-shadow: none !important;
    overflow: hidden !important;
    page-break-after: always;
    break-after: page;
    break-inside: avoid;
  }
  .a4-page:last-of-type {
    page-break-after: avoid;
    break-after: avoid;
  }
  .sheet-wrap, .sheet {
    break-inside: avoid;
  }
}
"""

JS = """
function applyFont(n) {
  if (!n || !n.trim()) return;
  document.documentElement.style.setProperty(
    '--label-font',
    JSON.stringify(n.trim()) + ', "Noto Sans KR", "Malgun Gothic", sans-serif'
  );
}
function toggleGuides(show) {
  document.querySelectorAll('.a4-page').forEach(p => p.classList.toggle('hide-guides', !show));
}
function toggleZoom(lg) {
  document.querySelectorAll('.a4-page').forEach(p => p.classList.toggle('zoom-lg', lg));
}
window.addEventListener('load', () => {
  let issues = [];
  for (const p of document.querySelectorAll('.front, .back')) {
    const b = p.getBoundingClientRect();
    for (const e of p.querySelectorAll('*')) {
      const r = e.getBoundingClientRect();
      if (r.width === 0 || r.height === 0) continue;
      if (
        r.bottom > b.bottom + 0.6 ||
        r.right > b.right + 0.6 ||
        r.left < b.left - 0.6 ||
        r.top < b.top - 0.6 ||
        (e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).display !== 'inline')
      ) {
        issues.push((e.className || e.tagName) + ':' + (e.textContent || '').trim().slice(0, 24));
      }
    }
  }
  document.documentElement.dataset.overflow = issues.length ? issues.join(' | ') : 'none';
});
"""


def build_document(title: str, prods: list, logo_uri: str, pets_uri: str) -> str:
    total = len(prods)
    pages_html = '\n'.join(
        build_a4_page_html(p, logo_uri, pets_uri, i + 1, total)
        for i, p in enumerate(prods)
    )
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8"/>
<title>{title}</title>
<style>
{CSS}
</style>
</head>
<body>
<div class="tools">
  <span class="ttl-pill">{title}</span>
  <button class="primary" onclick="window.print()">🖨️ A4 세로 {total}페이지 실제 크기 인쇄 / PDF 저장</button>
  <label>글꼴
    <select onchange="applyFont(this.value)">
      <option value="Noto Sans KR">Noto Sans KR (기본)</option>
      <option value="Malgun Gothic">맑은 고딕</option>
      <option value="NanumGothic">나눔고딕</option>
    </select>
  </label>
  <label><input type="checkbox" checked onchange="toggleGuides(this.checked)"/> 재단선 표시</label>
  <label><input type="checkbox" checked onchange="toggleZoom(this.checked)"/> 화면 확대(115%)</label>
</div>

{pages_html}

<script>
{JS}
</script>
</body>
</html>
"""


def inspect_pdf(pdf_path: str) -> dict:
    with open(pdf_path, 'rb') as f:
        raw = f.read()
    leaf_pages = len(re.findall(rb'/Type\s*/Page(?![sA-Za-z])', raw))
    mboxes = re.findall(rb'/MediaBox\s*\[\s*([0-9.\s]+)\]', raw)
    boxes_mm = []
    for mb in mboxes[:5]:
        nums = [float(x) for x in mb.split()]
        if len(nums) == 4:
            boxes_mm.append((round((nums[2] - nums[0]) * 25.4 / 72.0, 1), round((nums[3] - nums[1]) * 25.4 / 72.0, 1)))
    return {'size_kb': round(len(raw) / 1024, 1), 'pages': leaf_pages, 'mediabox_mm': boxes_mm}


def main():
    logo_uri = load_logo_b64()
    pets_uri = load_pets_b64()
    os.makedirs(ART_DIR, exist_ok=True)
    copy_targets = []
    if DESKTOP_PRINT_DIR:
        os.makedirs(DESKTOP_PRINT_DIR, exist_ok=True)
        copy_targets.append(DESKTOP_PRINT_DIR)
    if os.path.isdir(DIST_DIR):
        copy_targets.append(DIST_DIR)

    jobs = [
        (
            '몬스멕타_3종(오리지널_헤파맥스_레날)_화이트형_안2_수정본_통합본_A4_3p(117x78mm)',
            '몬스멕타 100mL 3종(오리지널·헤파맥스·레날) 화이트형 안 2 수정본 통합본 (A4 3페이지)',
            PRODUCTS,
            3,
        ),
        (
            '01_몬스멕타_오리지널_100ml_화이트형_안2_수정본_A4_2구(117x78mm)',
            '01 몬스멕타 오리지널 100mL — 화이트형 안 2 수정본 A4 2구',
            [PRODUCTS[0]],
            1,
        ),
        (
            '02_몬스멕타_헤파맥스_100ml_화이트형_안2_수정본_A4_2구(117x78mm)',
            '02 몬스멕타 헤파맥스 100mL — 화이트형 안 2 수정본 A4 2구',
            [PRODUCTS[1]],
            1,
        ),
        (
            '03_몬스멕타_레날디톡스_100ml_화이트형_안2_수정본_A4_2구(117x78mm)',
            '03 몬스멕타 레날 디톡스 100mL — 화이트형 안 2 수정본 A4 2구',
            [PRODUCTS[2]],
            1,
        ),
    ]

    generated_files = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for stem, title, prods, expected_pages in jobs:
            html_path = os.path.join(OUT_DIR, stem + '.html')
            pdf_path = os.path.join(OUT_DIR, stem + '.pdf')
            html = build_document(title, prods, logo_uri, pets_uri)
            with open(html_path, 'w', encoding='utf-8') as f:
                f.write(html)

            page = browser.new_page(viewport={'width': 900, 'height': 1280}, device_scale_factor=2)
            page.goto(pathlib.Path(html_path).as_uri(), wait_until='networkidle')
            page.evaluate('document.fonts.ready')
            page.emulate_media(media='print')
            page.wait_for_timeout(350)

            checks = page.evaluate("""() => {
                const rawText = document.body.textContent || '';
                const forbidden = ['치킨향', '파보겔', '에스앤제이바이오', '(주)한국아그로', '02-XXX-XXXX', '.com', '비타민B1,', '1 펌프 = 약', '1펌프 = 약'];
                const foundForbidden = forbidden.filter(w => rawText.includes(w));
                const badVitB1 = /Vit\\s*B1(?![0-9])/.test(rawText);
                const overflowData = document.documentElement.dataset.overflow;
                const warnBoldNoUnderline = Array.from(document.querySelectorAll('.bk-warn-txt b')).every(el => getComputedStyle(el).textDecorationLine === 'none');
                const badgeInlineFlex = Array.from(document.querySelectorAll('.bk-badge-co')).every(el => ['inline-flex', 'flex'].includes(getComputedStyle(el).display));
                const petsImgs = Array.from(document.querySelectorAll('.a-pets'));
                const petsLoaded = petsImgs.length > 0 && petsImgs.every(img => img.complete && img.naturalWidth > 0);

                const gapBalance = [];
                document.querySelectorAll('.front-a').forEach((fa, idx) => {
                    const emb = fa.querySelector('.a-pets-wrap');
                    const pill = fa.querySelector('.a-formula-pill');
                    const ben = fa.querySelector('.a-benefits');
                    if (!emb || !pill || !ben) return;
                    const eR = emb.getBoundingClientRect();
                    const pR = pill.getBoundingClientRect();
                    const bR = ben.getBoundingClientRect();
                    const gapTop = Math.round((pR.top - eR.bottom) * 100) / 100;
                    const gapBot = Math.round((bR.top - pR.bottom) * 100) / 100;
                    const diff = Math.round(Math.abs(gapTop - gapBot) * 100) / 100;
                    gapBalance.push({idx, gapTop, gapBot, diff, balanced: diff <= 2.5});
                });

                const borderParity = [];
                document.querySelectorAll('.sheet').forEach((sh, idx) => {
                    const fr = sh.querySelector('.front-a');
                    const bk = sh.querySelector('.back');
                    const fS = getComputedStyle(fr);
                    const bS = getComputedStyle(bk);
                    const fR = fr.getBoundingClientRect();
                    const bR = bk.getBoundingClientRect();
                    const corners = [
                        fS.borderTopLeftRadius, fS.borderTopRightRadius, fS.borderBottomLeftRadius, fS.borderBottomRightRadius,
                        bS.borderTopLeftRadius, bS.borderTopRightRadius, bS.borderBottomLeftRadius, bS.borderBottomRightRadius,
                    ];
                    const allSame = corners.every(c => c === corners[0] && parseFloat(c) > 0);
                    const topDiff = Math.round(Math.abs(fR.top - bR.top) * 100) / 100;
                    const botDiff = Math.round(Math.abs(fR.bottom - bR.bottom) * 100) / 100;
                    borderParity.push({idx, radius: corners[0], allSame, topDiff, botDiff, ok: allSame && topDiff <= 1.0 && botDiff <= 1.0});
                });

                const makerSync = [];
                document.querySelectorAll('.bk-footer').forEach((ft, idx) => {
                    const s = ft.querySelector('.bk-badge-co:not(.maker)');
                    const m = ft.querySelector('.bk-badge-co.maker');
                    const sBg = s ? getComputedStyle(s).backgroundColor : null;
                    const mBg = m ? getComputedStyle(m).backgroundColor : null;
                    makerSync.push({idx, sBg, mBg, synced: sBg === mBg && !!sBg});
                });

                const sellerOrder = [];
                document.querySelectorAll('.bk-co-seller .bk-co-top').forEach((el, idx) => {
                    sellerOrder.push(Array.from(el.children).map(c => c.tagName + ':' + (c.innerText || c.alt || '')));
                });

                const geom = [];
                document.querySelectorAll('.sheet-wrap').forEach((w, idx) => {
                    const sheet = w.querySelector('.sheet');
                    const bleed = w.querySelector('.sheet-bleed');
                    const back = w.querySelector('.back');
                    const sR = sheet.getBoundingClientRect();
                    const bR = bleed.getBoundingClientRect();
                    const bkR = back.getBoundingClientRect();
                    const pxPerMm = sR.width / 117.0;
                    geom.push({
                        idx,
                        bleedTopMm: Math.round((sR.top - bR.top) / pxPerMm * 100) / 100,
                        bleedBotMm: Math.round((bR.bottom - sR.bottom) / pxPerMm * 100) / 100,
                        backRightInsetFromSheetMm: Math.round((sR.right - bkR.right) / pxPerMm * 100) / 100,
                        backWidthMm: Math.round(bkR.width / pxPerMm * 100) / 100,
                        backHeightMm: Math.round(bkR.height / pxPerMm * 100) / 100,
                    });
                });

                const pageChecks = Array.from(document.querySelectorAll('.a4-page')).map((pg, idx) => {
                    const t = pg.textContent || '';
                    const vols = Array.from(pg.querySelectorAll('.a-volume')).map(v => v.getBoundingClientRect().top);
                    const stride = vols.length === 2 ? Math.round((vols[1] - vols[0]) * 1000) / 1000 : null;
                    const strideFracErr = stride === null ? 0 : Math.round(Math.abs(stride - Math.round(stride)) * 1000) / 1000;
                    return {
                        page: idx + 1,
                        stride,
                        strideFracErr,
                        hasReg: t.includes('제 XX9UY0145호'),
                        hasTm: t.includes('제40-2026-0140274호'),
                        hasDose: t.includes('1회 2 mL (1 mL 펌프 2회 / 2 mL 펌프 1회)'),
                        has20261215: t.includes('2026.12.15'),
                        hasParvo: t.includes('파보'),
                        hasLiverEff: t.includes('간 기능 보호 및 지방간 개선에 도움'),
                        hasRenalEff: t.includes('인독실설페이트 흡착 제거 · 신장 안정화에 도움'),
                        has1L: t.includes('1L 기준'),
                        hasVitB12: t.includes('Vit B12') && t.includes('비타민B12'),
                        hasBifidoL: t.includes('1.0×10¹¹ cfu/L'),
                    };
                });

                const symBadges = Array.from(document.querySelectorAll('.front-a > .sym-badge'));
                const frontCount = document.querySelectorAll('.front-a').length;
                const symBadgeOk = symBadges.length === frontCount && frontCount > 0 && symBadges.every(b => {
                    const s = b.querySelector('svg');
                    if (!s) return false;
                    const r = b.getBoundingClientRect();
                    const fr = b.closest('.front-a').getBoundingClientRect();
                    const mm = fr.width / 50.5;
                    const size = r.width / mm;
                    const rightGap = (fr.right - r.right) / mm;
                    const topGap = (r.top - fr.top) / mm;
                    return Math.abs(size - 7.8) < 0.15 && Math.abs(rightGap - 1.83) < 0.25 && Math.abs(topGap - 23.98) < 0.3 && !!s.querySelector('linearGradient');
                });
                const frontPosRel = frontCount > 0 && Array.from(document.querySelectorAll('.front-a')).every(el => getComputedStyle(el).position === 'relative');
                const allDomIds = Array.from(document.querySelectorAll('[id]')).map(el => el.id);
                const dupIds = Array.from(new Set(allDomIds.filter((id, i) => allDomIds.indexOf(id) !== i)));

                const symClear = [];
                document.querySelectorAll('.front-a').forEach((fa, idx) => {
                    const badge = fa.querySelector('.sym-badge');
                    if (!badge) { symClear.push({idx, ok:false, reason:'no-badge'}); return; }
                    const fr = fa.getBoundingClientRect();
                    const mmx = v => +(v / fr.width * 50.5).toFixed(2);
                    const mmy = v => +(v / fr.height * 73.0).toFixed(2);
                    const bR = badge.getBoundingClientRect();
                    const bb = {l: mmx(bR.left-fr.left), t: mmy(bR.top-fr.top), r: mmx(bR.right-fr.left), b: mmy(bR.bottom-fr.top)};
                    const inter = (a,b) => !(a.r <= b.l || b.r <= a.l || a.b <= b.t || b.b <= a.t);
                    const img = fa.querySelector('.a-pets');
                    const ir = img.getBoundingClientRect();
                    const cv = document.createElement('canvas'); cv.width = img.naturalWidth; cv.height = img.naturalHeight;
                    const ctx = cv.getContext('2d'); ctx.drawImage(img, 0, 0);
                    const d = ctx.getImageData(0, 0, cv.width, cv.height).data;
                    let x0=cv.width, y0=cv.height, x1=-1, y1=-1;
                    for (let y=0;y<cv.height;y+=2) for (let x=0;x<cv.width;x+=2) {
                        const o=(y*cv.width+x)*4; if (Math.min(d[o],d[o+1],d[o+2]) < 190) { if(x<x0)x0=x; if(x>x1)x1=x; if(y<y0)y0=y; if(y>y1)y1=y; }
                    }
                    const sc = Math.min(ir.width / cv.width, ir.height / cv.height);
                    const dw = cv.width * sc, dh = cv.height * sc;
                    const ox = ir.left + (ir.width - dw) / 2, oy = ir.top + (ir.height - dh) / 2;
                    const ink = {l: mmx(ox + x0*sc - fr.left), t: mmy(oy + y0*sc - fr.top), r: mmx(ox + x1*sc - fr.left), b: mmy(oy + y1*sc - fr.top)};
                    const inkOverlap = inter(bb, ink);
                    const textOverlaps = [];
                    for (const sel of ['.a-top-row','.a-tag','.a-sub-desc','.a-main-title','.a-sub-title','.a-en-wrap','.a-formula-pill','.a-benefits','.a-foot']) {
                        const el = fa.querySelector(sel); if (!el) continue;
                        const r = el.getBoundingClientRect();
                        const t = {l:mmx(r.left-fr.left), t:mmy(r.top-fr.top), r:mmx(r.right-fr.left), b:mmy(r.bottom-fr.top)};
                        if (inter(bb, t)) textOverlaps.push(sel);
                    }
                    symClear.push({idx, ok: !inkOverlap && textOverlaps.length === 0, inkOverlap, textOverlaps, ink, badge: bb});
                });
                const symAllClear = symClear.length > 0 && symClear.every(x => x.ok);

                const organByPage = Array.from(document.querySelectorAll('.a4-page')).map(pg => {
                    const nums = new Set();
                    pg.querySelectorAll('.front-a > .sym-badge svg [id]').forEach(el => {
                        const m = /^grad-organ-(\\d\\d)-[ab]-/.exec(el.id);
                        if (m) nums.add(m[1]);
                    });
                    return Array.from(nums).sort();
                });

                return {
                    overflowData,
                    foundForbidden,
                    badVitB1,
                    gapBalance,
                    gapAllBalanced: gapBalance.length > 0 && gapBalance.every(x => x.balanced),
                    petsLoaded,
                    warnBoldNoUnderline,
                    badgeInlineFlex,
                    borderParity,
                    borderParityOk: borderParity.length > 0 && borderParity.every(x => x.ok),
                    makerSyncAllTrue: makerSync.every(x => x.synced),
                    sellerOrderFirst: sellerOrder[0],
                    geomFirst: geom[0],
                    pageChecks,
                    symBadgeOk,
                    frontPosRel,
                    dupIds,
                    symAllClear,
                    symClear,
                    organByPage,
                };
            }""")

            render_pdf_path = pdf_path
            locked_warning = False
            try:
                page.pdf(
                    path=pdf_path,
                    format='A4',
                    print_background=True,
                    margin={'top': '0', 'right': '0', 'bottom': '0', 'left': '0'},
                    prefer_css_page_size=True,
                    scale=1.0,
                )
            except PermissionError:
                locked_warning = True
                tmp_dir = os.path.join(ART_DIR, 'scratch')
                os.makedirs(tmp_dir, exist_ok=True)
                render_pdf_path = os.path.join(tmp_dir, os.path.basename(pdf_path))
                page.pdf(
                    path=render_pdf_path,
                    format='A4',
                    print_background=True,
                    margin={'top': '0', 'right': '0', 'bottom': '0', 'left': '0'},
                    prefer_css_page_size=True,
                    scale=1.0,
                )
                print(f'  WARNING: {pdf_path} is open/locked; rendered latest PDF to {render_pdf_path} and will copy to Desktop/dist.')

            pdf_meta = inspect_pdf(render_pdf_path)
            print(f'[{stem}] PDF={pdf_meta}')
            print('  DOM:', checks)

            assert checks['overflowData'] == 'none', f'Overflow in {stem}: {checks["overflowData"]}'
            assert not checks['foundForbidden'], f'Forbidden in {stem}: {checks["foundForbidden"]}'
            assert not checks['badVitB1'], f'Uncorrected Vit B1 found in {stem}'
            assert checks['gapAllBalanced'], f'Pill vertical gap unbalanced in {stem}: {checks["gapBalance"]}'
            assert checks['petsLoaded'], f'Front pets image failed to load in {stem}'
            assert checks['warnBoldNoUnderline'], f'Underline still present on caution bold text in {stem}'
            assert checks['badgeInlineFlex'], f'Footer badge is not inline-flex in {stem}'
            assert checks['borderParityOk'], f'Front/back rounded border mismatch in {stem}: {checks["borderParity"]}'
            assert checks['makerSyncAllTrue'], f'Maker badge color not synced in {stem}'
            assert all(pc['strideFracErr'] < 0.05 for pc in checks['pageChecks']), f'Non-integer top/bottom pill stride in {stem}: {checks["pageChecks"]}'
            assert checks['geomFirst']['bleedTopMm'] >= 1.9, f'Top bleed too small: {checks["geomFirst"]}'
            assert checks['geomFirst']['backRightInsetFromSheetMm'] >= 3.6, f'Back inset < 3.6mm: {checks["geomFirst"]}'
            assert checks['frontPosRel'], f'.front-a is not position:relative in {stem}'
            assert checks['symBadgeOk'], f'Organ symbol badge missing/off-spec in {stem}'
            assert not checks['dupIds'], f'Duplicate DOM ids in {stem}: {checks["dupIds"]}'
            assert checks['symAllClear'], f'Organ symbol badge overlaps pets ink/title in {stem}: {checks["symClear"]}'
            assert checks['organByPage'] == [[p['num']] for p in prods], f'Organ symbol mismatch in {stem}: {checks["organByPage"]} vs {[[p['num']] for p in prods]}'
            assert pdf_meta['pages'] == expected_pages, f'Expected {expected_pages} pages, got {pdf_meta["pages"]}'

            if expected_pages == 3:
                p1, p2, p3 = checks['pageChecks']
                assert p1['hasParvo'] and not p2['hasParvo'] and not p3['hasParvo'], 'Parvo leak in 02/03!'
                assert p2['hasLiverEff'] and p2['has1L'] and p2['hasVitB12']
                assert p3['hasRenalEff'] and p3['has1L'] and p3['hasBifidoL']
                for pc in checks['pageChecks']:
                    assert pc['hasReg'] and pc['hasTm'] and pc['hasDose'] and pc['has20261215']

                page.emulate_media(media='print')
                page.wait_for_timeout(200)
                page.locator('#a4Page1').screenshot(path=os.path.join(ART_DIR, 'verify_ms_final_p1_01.png'))
                page.locator('#a4Page2').screenshot(path=os.path.join(ART_DIR, 'verify_ms_final_p2_02.png'))
                page.locator('#a4Page3').screenshot(path=os.path.join(ART_DIR, 'verify_ms_final_p3_03.png'))
                page.locator('#a4Page1 .a-foot').nth(0).screenshot(path=os.path.join(ART_DIR, 'verify_ms_pill_top.png'))
                page.locator('#a4Page1 .a-foot').nth(1).screenshot(path=os.path.join(ART_DIR, 'verify_ms_pill_bot.png'))

            page.close()
            generated_files.extend([html_path, render_pdf_path])

        browser.close()

    if not copy_targets:
        print('No external copy target (DESKTOP_PRINT_DIR/DIST_DIR not found); outputs kept in', OUT_DIR)
    for target_dir in copy_targets:
        for src in generated_files:
            shutil.copy2(src, os.path.join(target_dir, os.path.basename(src)))
        print('Copied all 8 files to:', target_dir)


if __name__ == '__main__':
    main()
