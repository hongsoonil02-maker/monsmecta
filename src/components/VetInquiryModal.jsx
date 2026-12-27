import { useState } from 'react';
import { useTranslation } from 'react-i18next';
import { useModalBehavior, handleBackdropClick } from '../hooks/useModalBehavior';

const VetInquiryModal = ({ isOpen, onClose, initialMemo = '' }) => {
  const { t } = useTranslation();
  const [hospitalName, setHospitalName] = useState('');
  const [vetName, setVetName] = useState('');
  const [phone, setPhone] = useState('');
  const [memo, setMemo] = useState(initialMemo);
  const [formError, setFormError] = useState('');
  const [isSubmitted, setIsSubmitted] = useState(false);

  const panelRef = useModalBehavior(isOpen, onClose);

  if (!isOpen) return null;

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!hospitalName.trim() || !phone.trim()) {
      setFormError(t('vetInquiry.validationError', '병원명과 연락처를 입력해 주세요.'));
      return;
    }
    setFormError('');
    setIsSubmitted(true);
  };

  return (
    <div
      className="fixed inset-0 z-[100] flex items-center justify-center bg-black/60 backdrop-blur-sm p-3 sm:p-4 animate-in fade-in"
      role="dialog"
      aria-modal="true"
      aria-labelledby="vet-inquiry-modal-title"
      onClick={(e) => handleBackdropClick(e, onClose)}
    >
      <div
        ref={panelRef}
        tabIndex={-1}
        className="bg-white rounded-2xl shadow-2xl max-w-lg w-full max-h-[92dvh] overflow-hidden border border-emerald-100 flex flex-col focus:outline-none"
      >
        {/* Header */}
        <div className="bg-gradient-to-r from-emerald-800 to-teal-900 px-5 sm:px-6 py-4 sm:py-5 text-white flex items-center justify-between gap-2 shrink-0">
          <div className="flex items-center gap-2.5 min-w-0">
            <span className="text-2xl shrink-0" aria-hidden="true">🏥</span>
            <div className="min-w-0">
              <h3 id="vet-inquiry-modal-title" className="font-extrabold text-base sm:text-xl tracking-tight">{t('vetInquiry.title', '동물병원 입점 및 납품 직통 상담')}</h3>
              <p className="text-xs text-emerald-200 mt-0.5">{t('vetInquiry.subtitle', '전국 동물병원 원장님을 위한 1:1 VIP 전담 상담 창구')}</p>
            </div>
          </div>
          <button
            onClick={onClose}
            className="text-white/80 hover:text-white bg-white/10 hover:bg-white/20 min-w-[44px] min-h-[44px] flex items-center justify-center rounded-full transition-colors cursor-pointer shrink-0"
            aria-label={t('common.close', '닫기')}
          >
            <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>

        {/* Content */}
        <div className="p-5 sm:p-6 overflow-y-auto flex-1 space-y-5">
          {/* VIP Notice Banner */}
          <div className="bg-amber-50 border border-amber-200/90 rounded-xl p-4 text-xs text-amber-900 leading-relaxed">
            <div className="font-extrabold flex items-center gap-1.5 text-amber-950 mb-1 text-sm">
              <span aria-hidden="true">📞</span>
              <span>{t('vetInquiry.bannerTitle', '동물병원 상담 및 계산서 발행 안내')}</span>
            </div>
            {t('vetInquiry.bannerDesc', '동물병원 맞춤 단가 및 계산서 관련은 에스앤제이 동물병원 원장과 직접 상의하시기 바랍니다.')}
          </div>

          {isSubmitted ? (
            <div className="text-center py-8 space-y-4">
              <div className="w-16 h-16 bg-emerald-100 text-emerald-700 rounded-full flex items-center justify-center mx-auto text-3xl">
                ✓
              </div>
              <h4 className="text-xl font-bold text-slate-900">{t('vetInquiry.successTitle', '상담 신청이 정상 접수되었습니다!')}</h4>
              <p className="text-sm text-slate-600 leading-relaxed max-w-sm mx-auto">
                {t('vetInquiry.successDesc', {
                  hospitalName,
                  defaultValue: `남겨주신 ${hospitalName} 담당자님께 대표 직통으로 신속히 연락드려 상세 공급가 및 초도 샘플 발송을 안내해 드리겠습니다.`
                })}
              </p>
              <button
                onClick={() => { setIsSubmitted(false); onClose(); }}
                className="mt-4 min-h-[44px] px-6 py-2.5 bg-emerald-700 hover:bg-emerald-800 text-white rounded-xl font-bold text-sm transition-all cursor-pointer"
              >
                {t('sampleModal.confirmBtn', '확인')}
              </button>
            </div>
          ) : (
            <>
              {/* Direct Phone / Call Buttons */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                <a
                  href="tel:031-321-6562"
                  className="flex items-center justify-center gap-2 min-h-[44px] py-3.5 px-4 bg-emerald-700 hover:bg-emerald-800 text-white font-extrabold rounded-xl shadow-md text-sm transition-all group"
                >
                  <svg className="w-4 h-4 group-hover:scale-110 transition-transform" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z" />
                  </svg>
                  <span>{t('vetInquiry.callBtn', '유선 직통 전화걸기')}</span>
                </a>
                <div className="flex items-center justify-center gap-2 py-3.5 px-4 bg-slate-100 border border-slate-200 text-slate-800 font-bold rounded-xl text-xs">
                  <span>📞 031-321-6562</span>
                  <span className="text-[10px] text-slate-500">({t('vetInquiry.clinicShort', '에스앤제이')})</span>
                </div>
              </div>

              <div className="relative flex py-2 items-center">
                <div className="flex-grow border-t border-slate-200"></div>
                <span className="flex-shrink mx-4 text-xs font-semibold text-slate-400">{t('vetInquiry.orDivider', '또는 간편 상담 요청 남기기')}</span>
                <div className="flex-grow border-t border-slate-200"></div>
              </div>

              {/* Inquiry Form */}
              <form onSubmit={handleSubmit} className="space-y-3" noValidate>
                {formError && (
                  <p role="alert" className="text-xs font-bold text-rose-700 bg-rose-50 border border-rose-200 rounded-xl px-3.5 py-2.5">
                    {formError}
                  </p>
                )}
                <div>
                  <label htmlFor="vet-inquiry-hospital" className="block text-xs font-bold text-slate-700 mb-1">{t('vetInquiry.hospitalLabel', '동물병원 상호명 *')}</label>
                  <input
                    id="vet-inquiry-hospital"
                    type="text"
                    required
                    value={hospitalName}
                    onChange={(e) => setHospitalName(e.target.value)}
                    placeholder={t('vetInquiry.hospitalPlaceholder', '예) 에스앤제이 동물병원')}
                    className="w-full px-3.5 py-2.5 bg-slate-50 border border-slate-300 rounded-xl text-base sm:text-sm focus:ring-2 focus:ring-emerald-600 focus:bg-white outline-none"
                  />
                </div>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                  <div>
                    <label htmlFor="vet-inquiry-vet" className="block text-xs font-bold text-slate-700 mb-1">{t('vetInquiry.vetLabel', '원장님 성함')}</label>
                    <input
                      id="vet-inquiry-vet"
                      type="text"
                      value={vetName}
                      onChange={(e) => setVetName(e.target.value)}
                      placeholder={t('vetInquiry.vetPlaceholder', '예) 홍순일 원장')}
                      className="w-full px-3.5 py-2.5 bg-slate-50 border border-slate-300 rounded-xl text-base sm:text-sm focus:ring-2 focus:ring-emerald-600 focus:bg-white outline-none"
                    />
                  </div>
                  <div>
                    <label htmlFor="vet-inquiry-phone" className="block text-xs font-bold text-slate-700 mb-1">{t('vetInquiry.phoneLabel', '연락처 *')}</label>
                    <input
                      id="vet-inquiry-phone"
                      type="tel"
                      inputMode="tel"
                      autoComplete="tel"
                      required
                      value={phone}
                      onChange={(e) => setPhone(e.target.value)}
                      placeholder="010-0000-0000"
                      className="w-full px-3.5 py-2.5 bg-slate-50 border border-slate-300 rounded-xl text-base sm:text-sm focus:ring-2 focus:ring-emerald-600 focus:bg-white outline-none"
                    />
                  </div>
                </div>
                <div>
                  <label htmlFor="vet-inquiry-memo" className="block text-xs font-bold text-slate-700 mb-1">{t('vetInquiry.memoLabel', '문의 사항 / 필요 라인업')}</label>
                  <textarea
                    id="vet-inquiry-memo"
                    rows={2}
                    value={memo}
                    onChange={(e) => setMemo(e.target.value)}
                    placeholder={t('vetInquiry.memoPlaceholder', '초도 샘플 요청, 납품 최소 수량(MOQ), 결제 방식 등 자유롭게 기재해 주세요.')}
                    className="w-full px-3.5 py-2 bg-slate-50 border border-slate-300 rounded-xl text-base sm:text-sm focus:ring-2 focus:ring-emerald-600 focus:bg-white outline-none resize-none"
                  />
                </div>

                <button
                  type="submit"
                  className="w-full min-h-[44px] py-3 bg-gradient-to-r from-emerald-700 to-teal-800 hover:from-emerald-800 hover:to-teal-900 text-white font-extrabold rounded-xl shadow-md text-sm transition-all cursor-pointer mt-2"
                >
                  {t('vetInquiry.submitBtn', '입점 상담 및 공급가 안내 요청하기 🚀')}
                </button>
              </form>
            </>
          )}
        </div>
      </div>
    </div>
  );
};

export default VetInquiryModal;

