// MONSMECTA B2B 수의학 학술 스펙 & 임상 데이터 (Gut-Liver-Kidney Axis 3대 처방 라인업)
export const MONSMECTA_LINEUP = [
  {
    id: 'ORIGINAL',
    name: 'MONSMECTA 오리지널',
    tag: '급성 장염·위산 완충',
    subtitle: '초미세 나노 몬모릴로나이트 × DNG1000 (1-DNJ) × 유기산 완충계',
    metrics: [
      '입도 D90 <= 3μm / 비표면적 > 800 m²/g / CEC >= 130 mmol/100g',
      'MIC 0.05% (0.5g/L) 정전기 포획 — 유익균(Lactobacillus) 사멸률 0%',
      '투약 20분 내 Salmonella 99.998% · E. coli 99.4% 흡착 제거',
      '위산 완충 pH 4.5~5.5 유지 · 체내 흡수 0% (간/신장 대사 부담 0%)',
      '1-DNJ (α-Glucosidase I, II 억제) 기반 PEDV IC50 = 57.76 μM 증식 차단',
    ],
    indications: '급성 파보(CPV)/코로나(CCoV) 장염, 급성 구토·혈변 설사, 전해질 산증 교정',
  },
  {
    id: 'HEPAMAX',
    name: 'MONSMECTA HEPAMAX',
    tag: '간문맥 독소 차단·면역',
    subtitle: '몬스멕타 포뮬러 + 실리마린(Silymarin) + L-메치오닌',
    metrics: [
      '곰팡이독소(AFB1) 및 장내 내독소 간문맥 유입 선제 흡착 차단',
      '글루타치온(GSH) 합성 촉진 및 간세포 막 안정화',
      '생독백신 항체 형성률 33% → 90% 유의적 상승 데이터 확보',
    ],
    indications: '간 수치 상승 환축, 곰팡이독소 중독, 백신 역가 저하 예방, 약물 대사 부담 보조',
  },
  {
    id: 'RENAL_DETOX',
    name: 'MONSMECTA RENAL DETOX',
    tag: '신부전·요독 흡착',
    subtitle: '몬스멕타 + 아세트산/프로피온산 완충계 + 비타민 B12',
    metrics: [
      '장내 요독 전구체(Indoxyl Sulfate 등) 정전기적 선택 흡착 배출',
      '조절 T세포(Treg) 확대로 염증 지표 CRP 48.3% 유의적 감소',
      '간외 조직 ACS 대사로 중탄산염(HCO3-) 즉각 생성, 대사성 산증 교정',
    ],
    indications: '만성 신장병(CKD), 말기 신부전(ESRD), 요독증 구토·식욕부진 보조 관리',
  },
]

export const CLINICAL_HIGHLIGHT = {
  title: '55일령 토이푸들(0.6kg) 급성 파보 허탈·신경 발작 단독 경구 투여 완치 증례',
  summary:
    '수액(IV) 0mL 전면 배제 조건에서 고순도 초미세 몬모릴로나이트 복합 포뮬러 단독 경구 급여 진행. 투약 48시간 내 신경 경련 완전 진정 및 자발적 연하 복원, 7일 만에 완전 회복(DHPPL 백신 접종 가능 상태).',
}

export const SPECIALTY_OPTIONS = [
  { id: 'small_animal', label: '소동물 종합' },
  { id: 'canine_feline', label: '반려견·묘 전문' },
  { id: 'emergency_24h', label: '24시 응급·중환자' },
  { id: 'internal_med', label: '내과·신장/간 특화' },
  { id: 'mixed', label: '혼합 진료' },
]

export const LEAD_STATUS_OPTIONS = [
  { id: 'new', label: '신규 상담' },
  { id: 'contacted', label: '팔로업 진행' },
  { id: 'sample_sent', label: '샘플 발송' },
  { id: 'adopted', label: '도입 확정' },
  { id: 'hold', label: '보류/장기관리' },
]
