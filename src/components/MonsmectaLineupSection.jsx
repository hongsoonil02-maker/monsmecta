
import { useTranslation } from 'react-i18next';
import { PRODUCTS } from '../data/products';

export default function MonsmectaLineupSection() {
  const { t } = useTranslation();

  const lineups = [
    {
      id: 'original',
      productKey: 'monsmecta',
      badge: 'B2B STANDARD',
      badgeColor: 'bg-emerald-800 text-emerald-200 border-emerald-600/50',
      title: t('lineup3.original.title', 'MONSMECTA (오리지널)'),
      subTitle: t('lineup3.original.subTitle', '초미세 나노 점막보호 & 전해질 평형 포뮬러'),
      description: t('lineup3.original.desc', '급성 바이러스성 장염(CPV/CCoV) 및 유해균 독소로 인한 급성 수양성 설사·구토 응급 제재'),
      coreIngredients: [
        { label: t('lineup3.original.ing1Label', '고순도 나노 몬모릴로나이트'), val: t('lineup3.original.ing1Val', 'D90 ≤ 3μm, 비표면적 > 800m²/g, 양이온교환능(CEC) ≥ 130 mmol/100g') },
        { label: t('lineup3.original.ing2Label', 'DNG1000'), val: t('lineup3.original.ing2Val', '1-DNJ ≥ 1,000 mg/kg 고순도 복합') },
        { label: t('lineup3.original.ing3Label', '유기산 완충계'), val: t('lineup3.original.ing3Val', '위산 완충 pH 4.5~5.5 안정화 설계') }
      ],
      clinicalData: [
        t('lineup3.original.clin1', '급성 파보(CPV) 및 코로나(CCoV) 장염 환축 장 점막 즉각 피복'),
        t('lineup3.original.clin2', '투약 20분 내 살모넬라 99.998%, 대장균 99.4% 사멸/흡착 배출'),
        t('lineup3.original.clin3', 'PEDV 바이러스 증식 억제 농도 IC50 = 57.76 μM 증식 차단')
      ],
      icon: '🛡️',
      borderColor: 'border-emerald-600/60',
      accentGradient: 'from-emerald-900/40 to-[#00281d]'
    },
    {
      id: 'hepamax',
      productKey: 'hepamax',
      badge: 'GUT-LIVER AXIS',
      badgeColor: 'bg-amber-900/60 text-amber-200 border-amber-600/50',
      title: t('lineup3.hepamax.title', 'MONSMECTA HEPAMAX'),
      subTitle: t('lineup3.hepamax.subTitle', '간문맥 독소 유입 차단 & 간세포 항산화 방어'),
      description: t('lineup3.hepamax.desc', '장-간 순환계 독소 흡착과 간세포 글루타치온(GSH) 합성을 동시 촉진하는 간 기능 특화 처방'),
      coreIngredients: [
        { label: t('lineup3.hepamax.ing1Label', '오리지널 나노 포뮬러'), val: t('lineup3.hepamax.ing1Val', '나노 몬모릴로나이트 + 1-DNJ 복합 베이스') },
        { label: t('lineup3.hepamax.ing2Label', '실리마린 (Silymarin)'), val: t('lineup3.hepamax.ing2Val', '밀크씨슬 고농축 유효 추출물') },
        { label: t('lineup3.hepamax.ing3Label', 'L-메치오닌 (L-Methionine)'), val: t('lineup3.hepamax.ing3Val', '간세포 해독 효소 및 항산화 전구체') }
      ],
      clinicalData: [
        t('lineup3.hepamax.clin1', '곰팡이독소(아플라톡신 B1) 중독 및 약물성 간 손상 방어'),
        t('lineup3.hepamax.clin2', '장-간문맥 내피 독소 차단 및 간세포 글루타치온(GSH) 활성화'),
        t('lineup3.hepamax.clin3', '면역 저하 자견 생독백신 항체 형성률 33% → 90% 수직 상승')
      ],
      icon: '🧪',
      borderColor: 'border-amber-600/60',
      accentGradient: 'from-amber-950/40 to-[#00281d]'
    },
    {
      id: 'renal',
      productKey: 'urinary',
      badge: 'GUT-KIDNEY AXIS',
      badgeColor: 'bg-teal-900/60 text-teal-200 border-teal-600/50',
      title: t('lineup3.renal.title', 'MONSMECTA RENAL DETOX'),
      subTitle: t('lineup3.renal.subTitle', '요독증 흡착 배출 & 대사성 산증 완충 교정'),
      description: t('lineup3.renal.desc', '만성 신부전(CKD) 및 요독 수치 상승 시 장내 요독 전구체를 흡착하여 신장 여과 부담 0% 달성'),
      coreIngredients: [
        { label: t('lineup3.renal.ing1Label', '오리지널 나노 포뮬러'), val: t('lineup3.renal.ing1Val', '나노 몬모릴로나이트 정전기 흡착 베이스') },
        { label: t('lineup3.renal.ing2Label', '아세트산 / 프로피온산'), val: t('lineup3.renal.ing2Val', '간외 조직 ACS 대사 즉각 HCO3- 생성계') },
        { label: t('lineup3.renal.ing3Label', '비타민 B12 (시아노코발라민)'), val: t('lineup3.renal.ing3Val', '적혈구 조혈 작용 및 신경계 기력 회복') }
      ],
      clinicalData: [
        t('lineup3.renal.clin1', '말기 신부전(ESRD), 만성 신장병(CKD) 요독증 환축 전용'),
        t('lineup3.renal.clin2', '장내 요독 전구체(Indoxyl Sulfate) 정전기적 고착 후 대변 배출'),
        t('lineup3.renal.clin3', '조절 T세포(Treg) 확대로 염증 지표 CRP 48.3% 유의적 감소')
      ],
      icon: '🌿',
      borderColor: 'border-teal-600/60',
      accentGradient: 'from-teal-950/40 to-[#00281d]'
    }
  ];

  return (
    <section className="py-8 sm:py-12 bg-slate-50 border-t border-slate-200/80">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="bg-gradient-to-br from-[#003828] via-[#002d20] to-[#001f16] border border-emerald-700/60 rounded-3xl p-6 sm:p-10 space-y-8 shadow-2xl relative overflow-hidden text-slate-100">
      <div className="absolute top-0 right-0 w-96 h-96 bg-emerald-500/10 rounded-full blur-3xl pointer-events-none"></div>

      <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-4 border-b border-emerald-800/80 pb-6 relative">
        <div>
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/20 border border-emerald-400/40 text-emerald-300 text-xs font-bold mb-2">
            <span>Gut-Liver-Kidney Axis</span>
            <span>·</span>
            <span>{t('lineup3.eyebrow', '특허 명세서 3대 전문 처방')}</span>
          </div>
          <h2 className="text-2xl sm:text-3xl font-black text-white tracking-tight break-keep">
            {t('lineup3.title', '수의사 전용 3대 처방 라인업 (장-간-신장 축)')}
          </h2>
          <p className="text-emerald-100/70 text-xs sm:text-sm mt-1 break-keep">
            {t('lineup3.subtitle', '단순 장 증상 완화를 넘어, 장 점막 코팅부터 간문맥 독소 차단 및 신장 요독 배출까지 수의약리학적으로 설계되었습니다.')}
          </p>
        </div>
        <div className="flex items-center gap-2 text-xs text-emerald-300 shrink-0">
          <span className="w-2.5 h-2.5 rounded-full bg-emerald-400 animate-ping" aria-hidden="true"></span>
          <span>{t('lineup3.versionBadge', '동물병원 처방용 v3.0')}</span>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 relative">
        {lineups.map((item) => (
          <div
            key={item.id}
            className={`min-w-0 rounded-2xl border ${item.borderColor} bg-gradient-to-b ${item.accentGradient} p-6 flex flex-col justify-between hover:scale-[1.01] transition-transform duration-300 shadow-xl backdrop-blur-sm`}
          >
            <div className="space-y-4">
              <div className="flex items-center justify-between">
                <span className={`px-2.5 py-0.5 rounded-full text-[10px] font-black border ${item.badgeColor}`}>
                  {item.badge}
                </span>
                <span className="text-2xl" aria-hidden="true">{item.icon}</span>
              </div>

              <div>
                <h3 className="text-lg font-black text-white tracking-tight">{item.title}</h3>
                <p className="text-xs text-emerald-300 font-medium mt-0.5">{item.subTitle}</p>
                <p className="text-xs text-slate-200 mt-2 leading-relaxed break-keep">{item.description}</p>
              </div>

              {/* 핵심 성분 테이블 */}
              <div className="bg-[#002217]/90 rounded-xl p-3.5 border border-emerald-900/80 space-y-2 text-xs">
                <p className="text-[11px] font-bold text-emerald-400 uppercase tracking-wider">{t('lineup3.ingredientsHeading', '핵심 성분 & 약리 규격')}</p>
                {item.coreIngredients.map((ing, idx) => (
                  <div key={idx} className="border-b border-emerald-950 last:border-0 pb-1.5 last:pb-0">
                    <span className="text-white font-semibold">{ing.label}</span>
                    <p className="text-[11px] text-emerald-100/70 leading-normal">{ing.val}</p>
                  </div>
                ))}
              </div>

              {/* 임상 데이터 및 검증 지표 */}
              <div className="space-y-1.5 pt-1">
                <p className="text-[11px] font-bold text-amber-300 flex items-center gap-1">
                  <span aria-hidden="true">📊</span> <span>{t('lineup3.clinicalHeading', '주요 적응증 & 검증 데이터')}</span>
                </p>
                <ul className="space-y-1 text-xs text-slate-200 leading-relaxed">
                  {item.clinicalData.map((data, idx) => (
                    <li key={idx} className="flex items-start gap-1.5">
                      <span className="text-emerald-400 mt-0.5 font-bold" aria-hidden="true">•</span>
                      <span className="break-keep">{data}</span>
                    </li>
                  ))}
                </ul>
              </div>
            </div>

            <div className="pt-5 border-t border-emerald-800/60 mt-6 space-y-2">
              {PRODUCTS[item.productKey]?.retail_price && (
                <div className="text-[11px] text-emerald-200/90 flex items-center justify-between">
                  <span>{t('lineup.retailPriceLabel', '권장소비자가')}</span>
                  <strong className="text-amber-300 font-black text-sm">
                    {PRODUCTS[item.productKey].retail_price.toLocaleString()}{t('lineup.currencyUnit', '원')}
                  </strong>
                </div>
              )}
              <div className="text-[11px] text-emerald-200/80 flex items-center justify-between">
                <span>{t('lineup3.burdenLabel', '간·신장 대사 부담')}</span>
                <strong className="text-emerald-300 font-black text-xs">{t('lineup3.burdenValue', '0% (체외 배출)')}</strong>
              </div>
            </div>
          </div>
        ))}
      </div>
          </div>
      </div>
    </section>
  );
}
