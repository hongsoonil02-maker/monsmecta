import { useState, useEffect, useRef } from 'react';
import { useTranslation } from 'react-i18next';
import { useModalBehavior, handleBackdropClick } from '../hooks/useModalBehavior';
import { trackEvent, appendTrackingFields } from '../lib/analytics';

// 기본(대표) 샘플: 2026-12-15부터 몬스멕타 오리지널(100ml) 2병으로 변경
const DEFAULT_REQUEST_TYPE = '몬스멕타 무료 샘플 - 오리지널(100ml) 2병';

const SUBMISSION_KEY = 'monsmecta_sample_done_v1';
const LAST_KEY = 'monsmecta_sample_last_v1';
const DONE_TTL = 30 * 24 * 60 * 60 * 1000;
const LAST_TTL = 5 * 60 * 1000;
const FETCH_TIMEOUT = 60000;

const genId = () =>
  (typeof crypto !== 'undefined' && crypto.randomUUID)
    ? crypto.randomUUID()
    : 'id-' + Date.now().toString(36) + '-' + Math.random().toString(36).slice(2);

export default function VetSampleModal({ isOpen, onClose }) {
  const { t } = useTranslation();
  const [submitted, setSubmitted] = useState(false);
  const [alreadySubmitted, setAlreadySubmitted] = useState(false);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const submittingRef = useRef(false);
  const requestIdRef = useRef(null);
  const [form, setForm] = useState({
    hospitalName: '',
    vetName: '',
    phone: '',
    address: '',
    requestType: DEFAULT_REQUEST_TYPE,
    // (선택) 동물병원 전용 공급가·제품 안내 수신 동의 — 미체크여도 샘플 신청 가능
    marketingConsent: false,
  });

  // 모달 공통 동작 (ESC 닫기, 스크롤 잠금, 포커스 관리)
  const panelRef = useModalBehavior(isOpen, onClose);

  // 모달이 열릴 때마다 완료 기록을 확인 (같은 브라우저 중복 신청 방지)
  useEffect(() => {
    if (!isOpen) return;
    requestIdRef.current = genId();
    trackEvent('sample_modal_open', { request_type: DEFAULT_REQUEST_TYPE });
    const timer = setTimeout(() => {
      let done = null;
      try {
        done = JSON.parse(localStorage.getItem(SUBMISSION_KEY));
      } catch { /* ignore */ }
      setAlreadySubmitted(!!(done && done.ts && Date.now() - done.ts < DONE_TTL));
    }, 0);
    return () => clearTimeout(timer);
  }, [isOpen]);

  if (!isOpen) return null;

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (submittingRef.current || isSubmitting) return;
    submittingRef.current = true;
    setIsSubmitting(true);

    const normPhone = form.phone.replace(/[^0-9]/g, '');
    let last = null;
    try {
      last = JSON.parse(localStorage.getItem(LAST_KEY));
    } catch { /* ignore */ }
    if (last && last.phone && last.phone === normPhone && Date.now() - last.ts < LAST_TTL) {
      submittingRef.current = false;
      setIsSubmitting(false);
      alert(t('sampleModal.recentSubmit'));
      return;
    }

    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), FETCH_TIMEOUT);

    try {
      const scriptURL = import.meta.env.VITE_GOOGLE_APPS_SCRIPT_URL;
      if (!scriptURL) {
        throw new Error('Google Apps Script URL is not configured');
      }

      const formData = new URLSearchParams();
      formData.append('type', 'sample_request');
      formData.append('requestId', requestIdRef.current);
      formData.append('동물병원명', form.hospitalName);
      formData.append('원장님 성함', form.vetName);
      formData.append('연락처', form.phone);
      formData.append('배송지 주소', form.address);
      formData.append('신청 구분', form.requestType);
      formData.append('marketingConsent', form.marketingConsent ? 'Y' : 'N');
      formData.append('접수일시', new Date().toLocaleString('ko-KR'));
      appendTrackingFields(formData);

      const response = await fetch(scriptURL, {
        method: 'POST',
        body: formData,
        signal: controller.signal
      });

      let json = null;
      try {
        json = await response.json();
      } catch { /* ignore */ }

      if (!response.ok) {
        alert(t('sampleModal.error', '신청 처리 중 서버 오류가 발생했습니다. 잠시 후 다시 시도해 주세요.'));
        return;
      }
      if (json && json.status === 'duplicate') {
        alert(t('sampleModal.duplicateError'));
        return;
      }
      if (json && json.status === 'error') {
        alert(t('sampleModal.error', '신청 처리 중 서버 오류가 발생했습니다. 잠시 후 다시 시도해 주세요.'));
        return;
      }

      try {
        localStorage.setItem(SUBMISSION_KEY, JSON.stringify({ hospital: form.hospitalName, phone: normPhone, ts: Date.now() }));
        localStorage.setItem(LAST_KEY, JSON.stringify({ phone: normPhone, ts: Date.now() }));
      } catch { /* ignore */ }
      trackEvent('sample_request_submit', {
        request_type: form.requestType,
        marketing_consent: form.marketingConsent ? 'yes' : 'no',
      });
      setAlreadySubmitted(true);
      setSubmitted(true);
    } catch (error) {
      console.error('Error!', error.message);
      if (error.name === 'AbortError') {
        alert(t('sampleModal.timeoutError'));
      } else {
        alert(t('sampleModal.networkError', '신청이 정상 접수되지 않았습니다. 네트워크 상태를 확인한 뒤 다시 시도해 주세요.'));
      }
    } finally {
      clearTimeout(timer);
      submittingRef.current = false;
      setIsSubmitting(false);
    }
  };

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/60 backdrop-blur-sm animate-fadeIn"
      role="dialog"
      aria-modal="true"
      aria-labelledby="modal-title"
      onClick={(e) => handleBackdropClick(e, onClose)}
    >
      <div ref={panelRef} tabIndex={-1} className="bg-white rounded-2xl max-w-lg w-full max-h-[92dvh] overflow-y-auto p-5 sm:p-6 shadow-2xl relative border border-blue-100 focus:outline-none">
        <button
          onClick={onClose}
          aria-label={t('common.close')}
          className="absolute top-3 right-3 text-gray-400 hover:text-gray-600 text-2xl font-bold min-w-[44px] min-h-[44px] flex items-center justify-center rounded-full hover:bg-gray-100 transition-colors focus:ring-2 focus:ring-blue-500 focus:outline-none cursor-pointer"
        >
          &times;
        </button>

        <div className="flex flex-col sm:flex-row items-center sm:items-start gap-2.5 sm:gap-3 mb-5 pr-8 sm:pr-8 text-center sm:text-start">
          <span className="text-3xl shrink-0 select-none mt-0.5">🩺</span>
          <div className="flex-1">
            <h3 id="modal-title" className="text-base sm:text-xl font-extrabold text-blue-900 leading-snug break-keep text-center sm:text-start">
              {t('sampleModal.title', '수의사 원장님 전용 샘플 & 처방권 문의')}
            </h3>
            <p className="text-xs text-gray-500 mt-1 leading-relaxed break-keep text-center sm:text-start">
              {t('sampleModal.sub', '동물병원 독점 처방용 몬스멕타 오리지널(MONSMECTA ORIGINAL, 100ml) 2병을 무료로 보내드립니다.')}
            </p>
            <p className="text-[11px] text-amber-800 bg-amber-50 border border-amber-200 rounded-lg px-2.5 py-1.5 mt-1.5 leading-relaxed break-keep text-center sm:text-start">
              {t('sampleModal.pumpNote', '※ 오리지널·헤파맥스·레날디톡스 모두 고점도 전용 펌프 적용으로 1펌핑 ≒ 약 2ml 토출됩니다. 기존 1ml 펌프 여분이 병행 출하되면 라벨 표기(1펌프 = 1ml)와 다를 수 있으니 급여량은 ml 기준으로 확인해 주세요.')}
            </p>
          </div>
        </div>

        {submitted ? (
          <div className="py-8 text-center space-y-3" aria-live="polite">
            <div className="w-14 h-14 bg-emerald-100 text-emerald-600 rounded-full flex items-center justify-center mx-auto text-2xl font-bold">
              ✓
            </div>
            <h4 className="text-lg font-bold text-gray-900">
              {t('sampleModal.successTitle', '신청이 완료되었습니다!')}
            </h4>
            <p className="text-xs text-gray-600 leading-relaxed max-w-xs mx-auto">
              {t('sampleModal.successDesc', '담당 수의사 자문위원이 입력해주신 주소로 몬스멕타 샘플 및 임상 시험 리포트를 신속히 배송해 드리겠습니다.')}
            </p>
            <button
              onClick={() => {
                setSubmitted(false);
                onClose();
              }}
              className="mt-4 px-6 py-2 bg-blue-600 text-white font-bold text-sm rounded-xl hover:bg-blue-700 transition-colors focus:ring-2 focus:ring-blue-500"
            >
              {t('sampleModal.confirmBtn', '확인')}
            </button>
          </div>
        ) : alreadySubmitted ? (
          <div className="py-8 text-center space-y-3" aria-live="polite">
            <div className="w-14 h-14 bg-emerald-100 text-emerald-600 rounded-full flex items-center justify-center mx-auto text-2xl font-bold">
              ✓
            </div>
            <h4 className="text-lg font-bold text-gray-900">
              {t('sampleModal.alreadyTitle')}
            </h4>
            <p className="text-xs text-gray-600 leading-relaxed max-w-xs mx-auto">
              {t('sampleModal.alreadyDesc')}
            </p>
            <button
              onClick={onClose}
              className="mt-4 px-6 py-2 bg-blue-600 text-white font-bold text-sm rounded-xl hover:bg-blue-700 transition-colors focus:ring-2 focus:ring-blue-500"
            >
              {t('sampleModal.confirmBtn', '확인')}
            </button>
            <button
              onClick={() => {
                try {
                  localStorage.removeItem(SUBMISSION_KEY);
                } catch { /* ignore */ }
                setAlreadySubmitted(false);
              }}
              className="block mx-auto mt-2 text-xs text-blue-600 underline hover:text-blue-800"
            >
              {t('sampleModal.resubmit')}
            </button>
          </div>
        ) : (
          <form onSubmit={handleSubmit} className="space-y-3 text-left">
            <div
              role="note"
              aria-label={t('sampleModal.scheduleTitle', '무료 샘플 발송 일정 안내')}
              className="flex items-start gap-2.5 rounded-xl bg-blue-50 border border-blue-100 px-3.5 py-3"
            >
              <span aria-hidden="true" className="text-base leading-none mt-0.5 select-none">📦</span>
              <div className="min-w-0">
                <p className="text-xs font-bold text-blue-900 leading-snug break-keep">
                  {t('sampleModal.scheduleTitle', '무료 샘플 발송 일정 안내')}
                </p>
                <p className="text-[11px] sm:text-xs text-blue-800 mt-0.5 leading-relaxed break-keep">
                  {t('sampleModal.scheduleNote', '접수 확인 후 영업일 기준 1~2일 내 순차 발송 · 택배 무료배송 (주말·공휴일 제외)')}
                </p>
              </div>
            </div>

            <div>
              <label htmlFor="sample-hospital" className="block text-xs font-bold text-gray-700 mb-1">
                {t('sampleModal.hospitalName', '동물병원명 *')}
              </label>
              <input
                id="sample-hospital"
                type="text"
                autoComplete="organization"
                required
                value={form.hospitalName}
                onChange={(e) => setForm({ ...form, hospitalName: e.target.value })}
                className="w-full px-3.5 py-2.5 border border-gray-300 rounded-xl text-base sm:text-sm focus:ring-2 focus:ring-blue-500 outline-none"
              />
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div>
                <label htmlFor="sample-vet" className="block text-xs font-bold text-gray-700 mb-1">
                  {t('sampleModal.vetName', '원장님 성함 *')}
                </label>
                <input
                  id="sample-vet"
                  type="text"
                  autoComplete="name"
                  required
                  value={form.vetName}
                  onChange={(e) => setForm({ ...form, vetName: e.target.value })}
                  className="w-full px-3.5 py-2.5 border border-gray-300 rounded-xl text-base sm:text-sm focus:ring-2 focus:ring-blue-500 outline-none"
                />
              </div>

              <div>
                <label htmlFor="sample-phone" className="block text-xs font-bold text-gray-700 mb-1">
                  {t('sampleModal.phone', '연락처 *')}
                </label>
                <input
                  id="sample-phone"
                  type="tel"
                  inputMode="tel"
                  autoComplete="tel"
                  required
                  value={form.phone}
                  onChange={(e) => setForm({ ...form, phone: e.target.value })}
                  className="w-full px-3.5 py-2.5 border border-gray-300 rounded-xl text-base sm:text-sm focus:ring-2 focus:ring-blue-500 outline-none"
                />
              </div>
            </div>

            <div>
              <label htmlFor="sample-address" className="block text-xs font-bold text-gray-700 mb-1">
                {t('sampleModal.address', '샘플 배송 주소 *')}
              </label>
              <input
                id="sample-address"
                type="text"
                autoComplete="street-address"
                required
                value={form.address}
                onChange={(e) => setForm({ ...form, address: e.target.value })}
                className="w-full px-3.5 py-2.5 border border-gray-300 rounded-xl text-base sm:text-sm focus:ring-2 focus:ring-blue-500 outline-none"
              />
            </div>

            <div>
              <label htmlFor="sample-category" className="block text-xs font-bold text-gray-700 mb-1">
                {t('sampleModal.category', '신청 구분')}
              </label>
              <select
                id="sample-category"
                value={form.requestType}
                onChange={(e) => setForm({ ...form, requestType: e.target.value })}
                className="w-full px-3.5 py-2.5 border border-gray-300 rounded-xl text-base sm:text-sm focus:ring-2 focus:ring-blue-500 outline-none bg-white font-medium"
              >
                <option value={DEFAULT_REQUEST_TYPE}>
                  {t('sampleModal.optOriginal', '🎁 [무료 샘플] 몬스멕타 오리지널(100ml) 2병')}
                </option>
                <option value="지역 독점 공급권 및 단가 문의">
                  {t('sampleModal.type2', '🔒 병원 공급 단가 및 지역 독점 처방권 문의')}
                </option>
                <option value="임상 연구 데이터 및 학술 자료 요청">
                  {t('sampleModal.type3', '📚 임상 연구 데이터 및 학술 자료 요청')}
                </option>
              </select>
            </div>

            <label
              htmlFor="sample-marketing-consent"
              className="flex items-start gap-2.5 rounded-xl border border-gray-200 bg-gray-50 px-3.5 py-3 cursor-pointer hover:bg-gray-100/80 transition-colors"
            >
              <input
                id="sample-marketing-consent"
                name="marketingConsent"
                type="checkbox"
                checked={form.marketingConsent}
                onChange={(e) => setForm({ ...form, marketingConsent: e.target.checked })}
                className="mt-0.5 h-4 w-4 shrink-0 accent-blue-600 cursor-pointer"
              />
              <span className="min-w-0">
                <span className="block text-xs font-bold text-gray-800 leading-snug break-keep">
                  {t('sampleModal.marketingConsent', '(선택) 동물병원 전용 공급가 및 제품 안내 수신 동의')}
                </span>
                <span className="block text-[11px] text-gray-500 mt-1 leading-relaxed break-keep">
                  {t('sampleModal.marketingConsentNote', '선택 항목으로, 동의하지 않아도 무료 샘플 신청이 가능합니다. 동의 시 동물병원 전용 공급가·제품 소식을 문자·이메일로 안내드리며, 언제든 수신 거부할 수 있습니다.')}
                </span>
              </span>
            </label>

            <button
              type="submit"
              disabled={isSubmitting}
              className="w-full min-h-[44px] py-3.5 bg-blue-600 hover:bg-blue-700 text-white font-bold rounded-xl shadow-lg hover:shadow-blue-600/30 transition-all text-sm mt-2 focus:ring-2 focus:ring-blue-500 flex justify-center items-center gap-2 disabled:opacity-70 disabled:cursor-not-allowed cursor-pointer"
            >
              {isSubmitting ? (
                <>
                  <svg className="animate-spin h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                    <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                    <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                  </svg>
                  {t('sampleModal.submitting', '처리 중...')}
                </>
              ) : (
                t('sampleModal.submitBtn', '샘플 키트 무료 신청하기')
              )}
            </button>
          </form>
        )}
      </div>
    </div>
  );
}
