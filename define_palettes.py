import json

product_palettes = {
    '01_original': {
        'name': '몬스멕타 오리지널 (장/연변)',
        'deep': '#06402f',      # 딥 에메랄드
        'deep_2': '#0b5a42',
        'deep_3': '#04291f',
        'emerald': '#0e9f6e',
        'mint': '#bff0d6',
        'lime': '#d8f46a',
        'ink': '#0b2a20',
        'dose_bg': '#ddf6ea',
        'theme_tag': 'DEEP EMERALD'
    },
    '02_hepamax': {
        'name': '몬스멕타 헤파맥스 (간 건강/해독)',
        'deep': '#381e05',      # 딥 골드 앰버
        'deep_2': '#542d07',
        'deep_3': '#241202',
        'emerald': '#d97706',
        'mint': '#fed7aa',
        'lime': '#fbbf24',      # 황금 골드
        'ink': '#2e1502',
        'dose_bg': '#fef3c7',
        'theme_tag': 'AMBER GOLD'
    },
    '03_renal': {
        'name': '몬스멕타 레날디톡스 (신장/요독)',
        'deep': '#1e1645',      # 딥 인디고 바이올렛
        'deep_2': '#2d2266',
        'deep_3': '#120d2e',
        'emerald': '#6366f1',
        'mint': '#c7d2fe',
        'lime': '#a5b4fc',      # 네온 인디고
        'ink': '#150e36',
        'dose_bg': '#ede9fe',
        'theme_tag': 'INDIGO VIOLET'
    },
    '04_cancercare': {
        'name': '몬스멕타 캔서케어 (면역/항암)',
        'deep': '#2e0a3b',      # 딥 로열 퍼플
        'deep_2': '#451057',
        'deep_3': '#1c0524',
        'emerald': '#a855f7',
        'mint': '#e9d5ff',
        'lime': '#c084fc',      # 마젠타 퍼플
        'ink': '#24062e',
        'dose_bg': '#f3e8ff',
        'theme_tag': 'ROYAL PURPLE'
    },
    '05_coldzero': {
        'name': '몬스멕타 콜드제로 (호흡기/감기)',
        'deep': '#042e3b',      # 딥 오션 틸
        'deep_2': '#074254',
        'deep_3': '#021c24',
        'emerald': '#06b6d4',
        'mint': '#a5f3fc',
        'lime': '#22d3ee',      # 시안 아쿠아
        'ink': '#03212b',
        'dose_bg': '#cffafe',
        'theme_tag': 'CYAN AQUA'
    },
    '06_skincare': {
        'name': '몬스멕타 스킨케어 (피부/피모/아토피)',
        'deep': '#3d0d26',      # 딥 로즈 핑크
        'deep_2': '#591338',
        'deep_3': '#260617',
        'emerald': '#db2777',
        'mint': '#fbcfe8',
        'lime': '#f472b6',      # 로즈 핑크
        'ink': '#2b071a',
        'dose_bg': '#fce7f3',
        'theme_tag': 'ROSE PINK'
    },
    '07_heartcare': {
        'name': '몬스멕타 하트케어 (심장/순환기)',
        'deep': '#3d090d',      # 딥 크림슨 레드
        'deep_2': '#590e13',
        'deep_3': '#260407',
        'emerald': '#dc2626',
        'mint': '#fecaca',
        'lime': '#f87171',      # 크림슨 루비
        'ink': '#2b0407',
        'dose_bg': '#fee2e2',
        'theme_tag': 'CRIMSON RED'
    },
    '08_jointcare': {
        'name': '몬스멕타 조인트케어 (관절/연골)',
        'deep': '#243306',      # 딥 올리브
        'deep_2': '#364d08',
        'deep_3': '#161f03',
        'emerald': '#65a30d',
        'mint': '#d9f99d',
        'lime': '#a3e635',      # 올리브 라임
        'ink': '#192404',
        'dose_bg': '#ecfccb',
        'theme_tag': 'OLIVE LIME'
    },
    '09_powerase': {
        'name': '몬스멕타 파워에이스 (소화/활력)',
        'deep': '#3d1c05',      # 딥 탠저린 오렌지
        'deep_2': '#572707',
        'deep_3': '#261002',
        'emerald': '#ea580c',
        'mint': '#fed7aa',
        'lime': '#fb923c',      # 탠저린 오렌지
        'ink': '#2b1202',
        'dose_bg': '#ffedd5',
        'theme_tag': 'VIVID ORANGE'
    },
    '10_probiotics': {
        'name': '몬스멕타 프로바이오틱스 (18종 유산균)',
        'deep': '#063319',      # 딥 바이탈 그린
        'deep_2': '#0b4d26',
        'deep_3': '#032110',
        'emerald': '#16a34a',
        'mint': '#bbf7d0',
        'lime': '#4ade80',      # 바이탈 네온 그린
        'ink': '#042411',
        'dose_bg': '#dcfce7',
        'theme_tag': 'VITAL GREEN'
    },
    '11_vitaplus': {
        'name': '몬스멕타 비타플러스 (종합비타민)',
        'deep': '#382b04',      # 딥 골든 레몬
        'deep_2': '#523f06',
        'deep_3': '#241b02',
        'emerald': '#ca8a04',
        'mint': '#fef08a',
        'lime': '#facc15',      # 골든 레몬 옐로우
        'ink': '#291f02',
        'dose_bg': '#fef9c3',
        'theme_tag': 'GOLDEN YELLOW'
    }
}

with open(r'C:\Users\master\monsmecta_landing\product_color_palettes.json', 'w', encoding='utf-8') as f:
    json.dump(product_palettes, f, ensure_ascii=False, indent=2)

print('Saved product_color_palettes.json successfully!')
for k, v in product_palettes.items():
    print(f"[{k}] {v['name']}: {v['theme_tag']} (deep: {v['deep']}, lime: {v['lime']})")

