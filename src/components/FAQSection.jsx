import { useTranslation } from 'react-i18next';
import { FAQS } from '../data/faqs';

/**
 * 홈 화면 FAQ 섹션.
 *
 * 배경: 기존 사이트에는 화면 FAQ가 없는데도 index.html의 geo-weekly 스키마 안에
 * FAQPage가 중첩되어 있었습니다(화면에 없는 내용 → 리치결과 대상 아님).
 * 이제 화면에 실제로 노출되는 FAQ를 만들고, 같은 데이터(src/data/faqs.js)로
 * FAQPage 구조화데이터를 빌드 시 생성합니다(scripts/prerender_home.js).
 */
export default function FAQSection() {
  const { t } = useTranslation();

  return (
    <section id="faq" className="py-14 sm:py-20 bg-white" aria-labelledby="faq-title">
      <div className="max-w-4xl mx-auto px-4 sm:px-6">
        <div className="text-center mb-10">
          <span className="inline-block px-3 py-1 rounded-full bg-emerald-50 text-emerald-800 text-xs font-bold tracking-wide mb-3">
            FAQ
          </span>
          <h2 id="faq-title" className="text-2xl sm:text-3xl font-black text-slate-900">
            {t('faqSection.title', '자주 묻는 질문')}
          </h2>
          <p className="mt-3 text-sm sm:text-base text-slate-600">
            {t('faqSection.subtitle', '원장님들이 가장 많이 문의하시는 제품·급여·공급 관련 내용을 정리했습니다.')}
          </p>
        </div>

        <div className="divide-y divide-slate-200 border-y border-slate-200">
          {FAQS.map((item) => (
            <details key={item.id} className="group py-4">
              <summary className="flex items-start justify-between gap-4 cursor-pointer list-none">
                <h3 className="text-base sm:text-lg font-bold text-slate-900 leading-relaxed">
                  <span className="text-emerald-700 mr-2" aria-hidden="true">Q.</span>
                  {item.q}
                </h3>
                <span
                  aria-hidden="true"
                  className="mt-1 shrink-0 text-emerald-700 font-black transition-transform group-open:rotate-45"
                >
                  +
                </span>
              </summary>
              <p className="mt-3 text-sm sm:text-base leading-7 text-slate-700 whitespace-pre-line">
                {item.a}
              </p>
            </details>
          ))}
        </div>

        <p className="mt-8 text-center text-sm text-slate-500">
          {t('faqSection.footnote', '더 자세한 상담은 대표전화 031-321-6562 또는 ‘병원 입점 문의’를 이용해 주세요.')}
        </p>
      </div>
    </section>
  );
}
