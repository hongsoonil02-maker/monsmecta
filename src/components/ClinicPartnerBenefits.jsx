import { useTranslation } from 'react-i18next';

const BENEFIT_ICONS = {
  board: (
    <svg viewBox="0 0 48 48" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true" className="w-7 h-7">
      <rect x="9" y="6" width="30" height="36" rx="3" />
      <path d="M16 14h16M16 20h16M16 26h10" />
      <path d="M16 34h16" />
      <circle cx="17" cy="10.5" r="0.6" fill="currentColor" />
    </svg>
  ),
  wood: (
    <svg viewBox="0 0 48 48" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true" className="w-7 h-7">
      <rect x="7" y="9" width="34" height="23" rx="3" />
      <path d="M13 15c4 2 8-2 12 0s8 2 10 0M13 21c4 2 8-2 12 0s8 2 10 0M13 27c4 2 8-2 12 0s8 2 10 0" />
      <path d="M16 39h16M21 32v7M27 32v7" />
    </svg>
  ),
  oem: (
    <svg viewBox="0 0 48 48" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true" className="w-7 h-7">
      <rect x="14" y="5" width="20" height="38" rx="5" />
      <rect x="18" y="18" width="12" height="15" rx="2" />
      <path d="M20 23h8M20 27h8M21 31h5M19 11h10" />
    </svg>
  ),
};

export default function ClinicPartnerBenefits({ onOpenNoticeModal, onOpenVetInquiryModal }) {
  const { t } = useTranslation();

  const openInquiry = (memo) => {
    if (onOpenVetInquiryModal) onOpenVetInquiryModal(memo);
  };

  const benefits = [
    {
      id: 'board',
      step: 'BENEFIT 01',
      badge: t('benefits.board.badge', '무상 제공'),
      badgeClass: 'bg-emerald-100 text-emerald-800 border-emerald-200',
      iconClass: 'bg-emerald-700 text-white',
      title: t('benefits.board.title', '원내 알림판 제공'),
      desc: t('benefits.board.desc', '대기실·진료실에 비치할 A4 아크릴 스탠드 안내 알림판을 무상으로 드립니다. 병원명·주소·연락처를 넣어 원내에 바로 세워 둘 수 있습니다.'),
      image: {
        src: `${import.meta.env.BASE_URL}assets/benefit_a4_notice_board.jpg`,
        alt: t('benefits.board.imageAlt', '몬스멕타 A4 아크릴 스탠드 원내 알림판 실물 사진'),
        caption: t('benefits.board.imageCaption', '실제 납품 예시 · A4 아크릴 스탠드 알림판 (병원명·주소·연락처 맞춤 인쇄)'),
        frameClass: 'aspect-[3/4] w-full max-w-[280px] mx-auto',
      },
      points: [
        t('benefits.board.point1', 'A4 아크릴 스탠드 원내 알림판 (대기실·진료실 비치용)'),
        t('benefits.board.point2', '병원명·주소·연락처 맞춤 인쇄'),
        t('benefits.board.point3', "'반려동물 가정 상비겔 · 활기명수' 처방·안내 문구"),
      ],
      actionLabel: t('benefits.board.action', '알림판 미리보기·출력'),
      onAction: () => { if (onOpenNoticeModal) onOpenNoticeModal(); },
      note: t('benefits.board.note', '지금 병원 정보를 입력해 미리보기·출력해 볼 수 있습니다.'),
    },
    {
      id: 'wood',
      step: 'BENEFIT 02',
      badge: t('benefits.wood.badge', '420×600×5'),
      badgeClass: 'bg-amber-100 text-amber-900 border-amber-200',
      iconClass: 'bg-amber-600 text-white',
      title: t('benefits.wood.title', '우드륨보드 제공 (420×600×5)'),
      desc: t('benefits.wood.desc', '원내 대기실·카운터에 세워 두는 대형 우드륨보드(420×600×5)를 제공합니다. 병원명·주소·연락처를 넣어 제작하며, 원내 진열과 보호자 시인성을 높입니다.'),
      image: {
        src: `${import.meta.env.BASE_URL}assets/benefit_wood_board.jpg`,
        alt: t('benefits.wood.imageAlt', '몬스멕타 우드륨보드(420×600×5) 원내 비치 실물 사진'),
        caption: t('benefits.wood.imageCaption', '실제 제작 예시 · 우드륨보드 420×600×5'),
        frameClass: 'aspect-[16/9] w-full',
      },
      points: [
        t('benefits.wood.point1', '우드륨보드 규격 420×600×5 (mm)'),
        t('benefits.wood.point2', '병원명·주소·연락처 맞춤 제작'),
        t('benefits.wood.point3', "'가정 상비겔 · 활기명수' 처방 안내 노출"),
      ],
      actionLabel: t('benefits.wood.action', '우드륨보드 신청 문의'),
      onAction: () => openInquiry(t('benefits.wood.memo', '우드륨보드(420×600×5) 제공 신청 문의드립니다.')),
      note: t('benefits.wood.note', '제공 방식·수령 일정은 1:1 상담으로 안내합니다.'),
    },
    {
      id: 'oem',
      step: 'BENEFIT 03',
      badge: t('benefits.oem.badge', 'MOQ 500병'),
      badgeClass: 'bg-[#00513b] text-white border-[#00513b]',
      iconClass: 'bg-[#00513b] text-white',
      title: t('benefits.oem.title', '병원 전용 OEM / PB 제조'),
      desc: t('benefits.oem.desc', '병원 로고·병원명·주소·연락처를 라벨에 담아 MOQ 500병 단위로 주문자 상표 부착 생산(OEM)·병원 전용 브랜드(PB) 제품을 만들어 드립니다. 디자인·동판·제조비·물류비 등 별도 추가 비용 없이, 현행 공급가 그대로 MOQ 500병만으로 맞춤 제작합니다.'),
      highlight: t('benefits.oem.highlight', '디자인·동판·제조비·물류비 0원 — 현행 공급가 그대로'),
      points: [
        t('benefits.oem.point1', '디자인·동판·제조비·물류비 등 별도 추가 비용 없이 현행 공급가 그대로 공급'),
        t('benefits.oem.point2', 'MOQ 500병이 유일한 조건 — 주문자 상표 부착 생산(OEM) / 병원 전용 브랜드(PB)'),
        t('benefits.oem.point3', '병원 로고·병원명·주소·연락처 맞춤 인쇄'),
        t('benefits.oem.point4', '유통기한 18개월 — 월 42병 수준 소진 시 1년 내 여유 있게 판매'),
        t('benefits.oem.point5', '원내 단독 유통으로 타 병원·온라인 가격 비교 차단'),
      ],
      actionLabel: t('benefits.oem.action', 'OEM·PB 1:1 문의'),
      onAction: () => openInquiry(t('benefits.oem.memo', '병원 전용 OEM/PB 제조 상담 문의드립니다. (MOQ 500병 · 디자인·동판·제조비·물류비 등 추가 비용 없이 현행 공급가 그대로)')),
      note: t('benefits.oem.note', '라벨 시안·제작 일정·납품 절차는 1:1 상담으로 안내합니다.'),
      preview: {
        logo: t('benefits.oem.previewLogo', 'LOGO'),
        title: t('benefits.oem.previewTitle', '○○동물병원 전용 라벨'),
        sub: t('benefits.oem.previewSub', '병원 로고 · 병원명 · 주소 · 연락처'),
      },
    },
  ];

  return (
    <section id="benefits" aria-labelledby="benefits-title" className="py-10 sm:py-14 md:py-[68px] bg-white border-t border-slate-200/80">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="relative overflow-hidden rounded-3xl border border-emerald-200/90 bg-gradient-to-br from-emerald-50 via-white to-teal-50 p-5 sm:p-8 md:p-10 shadow-xl">
          <div className="absolute -top-24 -right-20 w-72 h-72 bg-emerald-200/30 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>

          <div className="relative text-center mb-8 sm:mb-10">
            <span className="inline-flex flex-wrap items-center justify-center gap-x-2 gap-y-0.5 px-4 py-1.5 rounded-2xl bg-[#00513b] text-emerald-100 text-xs font-black tracking-wide text-center">
              <span>{t('benefits.eyebrow', 'CLINIC PARTNER BENEFITS')}</span>
              <span aria-hidden="true">·</span>
              <span>{t('benefits.eyebrowSub', '동물병원 입점 지원 혜택 3종')}</span>
            </span>
            <h2 id="benefits-title" className="mt-4 text-2xl sm:text-3xl md:text-4xl font-black text-[#00513b] tracking-tight break-keep">
              {t('benefits.title', '입점 동물병원 원장님께 드리는 3가지 혜택')}
            </h2>
            <div className="w-20 h-1.5 bg-yellow-400 mx-auto mt-4 rounded-full" aria-hidden="true"></div>
            <p className="mt-4 text-slate-600 text-sm sm:text-base font-medium max-w-3xl mx-auto leading-relaxed break-keep">
              {t('benefits.subtitle', '알림판·우드륨보드로 원내 처방 환경을 돕고, 원하시는 병원은 병원 전용 OEM/PB로 원내 독점 브랜드를 만들 수 있습니다. OEM/PB는 디자인·동판·제조비·물류비 등 별도 추가 비용 없이 현행 공급가 그대로, MOQ 500병만으로 진행합니다. 라벨 시안·제작 일정은 1:1 상담으로 안내합니다.')}
            </p>
          </div>

          <div className="relative grid grid-cols-1 lg:grid-cols-3 gap-5 sm:gap-6">
            {benefits.map((item) => (
              <article key={item.id} className="min-w-0 flex flex-col bg-white rounded-2xl border border-emerald-100 shadow-lg hover:shadow-xl hover:-translate-y-0.5 transition-all duration-300 p-5 sm:p-6">
                <div className="flex items-start justify-between gap-3">
                  <div className="flex items-center gap-3 min-w-0">
                    <div className={`w-12 h-12 shrink-0 rounded-2xl flex items-center justify-center shadow-sm ${item.iconClass}`}>
                      {BENEFIT_ICONS[item.id]}
                    </div>
                    <span className="text-[10px] sm:text-[11px] font-black tracking-widest text-emerald-700 uppercase">
                      {item.step}
                    </span>
                  </div>
                  <span className={`shrink-0 px-2.5 py-1 rounded-full text-[11px] font-black border ${item.badgeClass}`}>
                    {item.badge}
                  </span>
                </div>

                <h3 className="mt-4 text-lg sm:text-xl font-black text-slate-900 tracking-tight break-keep">
                  {item.title}
                </h3>
                <p className="mt-2 text-sm text-slate-600 leading-relaxed break-keep">
                  {item.desc}
                </p>

                {item.highlight && (
                  <p className="mt-3 rounded-xl bg-gradient-to-r from-emerald-600 to-teal-600 px-3 py-2 text-center text-xs sm:text-[13px] font-black text-white leading-snug break-keep shadow-sm">
                    {item.highlight}
                  </p>
                )}

                {item.image && (
                  <figure className="mt-4">
                    <div className={`${item.image.frameClass} overflow-hidden rounded-xl border border-emerald-100 bg-slate-50 shadow-sm`}>
                      <img
                        src={item.image.src}
                        alt={item.image.alt}
                        loading="lazy"
                        decoding="async"
                        className="w-full h-full object-cover"
                      />
                    </div>
                    <figcaption className="mt-2 text-[11px] text-slate-500 text-center leading-relaxed break-keep">
                      {item.image.caption}
                    </figcaption>
                  </figure>
                )}

                {item.preview && (
                  <div className="mt-4 rounded-xl border border-dashed border-emerald-300 bg-emerald-50/70 p-3 flex items-center gap-3">
                    <div className="w-11 h-11 shrink-0 rounded-lg bg-white border border-emerald-200 flex items-center justify-center text-[9px] font-black text-emerald-700 tracking-wider">
                      {item.preview.logo}
                    </div>
                    <div className="min-w-0">
                      <p className="text-xs font-black text-slate-800 truncate">{item.preview.title}</p>
                      <p className="text-[11px] text-slate-500 truncate">{item.preview.sub}</p>
                    </div>
                  </div>
                )}

                <ul className="mt-4 space-y-2 text-xs sm:text-sm text-slate-700 leading-relaxed">
                  {item.points.map((point) => (
                    <li key={point} className="flex items-start gap-2">
                      <span className="mt-0.5 shrink-0 text-emerald-600 font-black" aria-hidden="true">✓</span>
                      <span className="break-keep">{point}</span>
                    </li>
                  ))}
                </ul>

                <div className="mt-auto pt-5">
                  <button
                    type="button"
                    onClick={item.onAction}
                    className="w-full min-h-[44px] px-4 py-2.5 rounded-xl bg-[#00513b] hover:bg-[#003d2b] text-white text-sm font-extrabold shadow-md transition-all cursor-pointer focus:outline-none focus-visible:ring-2 focus-visible:ring-emerald-500 focus-visible:ring-offset-2"
                  >
                    {item.actionLabel}
                  </button>
                  <p className="mt-2 text-[11px] text-slate-500 text-center leading-relaxed break-keep">
                    {item.note}
                  </p>
                </div>
              </article>
            ))}
          </div>

          <div className="relative mt-6 sm:mt-8 rounded-2xl bg-gradient-to-r from-[#004432] via-[#00513b] to-[#006247] text-white p-5 sm:p-7 flex flex-col lg:flex-row lg:items-center lg:justify-between gap-4 shadow-lg">
            <div className="min-w-0">
              <p className="text-base sm:text-xl font-black break-keep">
                {t('benefits.cta.title', '알림판·우드륨보드·OEM/PB 모두 1:1 상담으로 안내드립니다')}
              </p>
              <p className="mt-1.5 text-xs sm:text-sm text-emerald-100/90 leading-relaxed break-keep">
                {t('benefits.cta.desc', 'OEM/PB는 디자인·동판·제조비·물류비 등 별도 추가 비용 없이 현행 공급가 그대로, MOQ 500병만으로 진행합니다. 입점·공급 단가는 1:1 상담(031-321-6562)으로 안내합니다.')}
              </p>
            </div>
            <div className="flex flex-col sm:flex-row gap-2.5 shrink-0">
              <button
                type="button"
                onClick={() => openInquiry(t('benefits.cta.memo', '입점 및 공급가 1:1 상담 문의드립니다.'))}
                className="min-h-[44px] px-5 py-2.5 rounded-xl bg-gradient-to-r from-yellow-400 to-yellow-500 hover:from-yellow-300 hover:to-yellow-400 text-[#00513b] text-sm font-black shadow-md transition-all cursor-pointer focus:outline-none focus-visible:ring-2 focus-visible:ring-yellow-200"
              >
                {t('benefits.cta.inquiryBtn', '입점·공급가 1:1 문의')}
              </button>
              <a
                href="#order"
                className="min-h-[44px] px-5 py-2.5 rounded-xl bg-white/10 hover:bg-white/20 border border-white/40 text-white text-sm font-bold flex items-center justify-center transition-colors"
              >
                {t('benefits.cta.orderBtn', '발주서 작성하기')}
              </a>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
