import { useState, useRef, useEffect, useCallback } from 'react';
import { useTranslation } from 'react-i18next';
import { useModalBehavior, handleBackdropClick } from '../hooks/useModalBehavior';

const SUPPORTED_PRODUCTS = ['monsmecta', 'hepamax', 'urinary'];
const DEFAULT_PRICES = {
  monsmecta: '18,000',
  hepamax: '20,000',
  urinary: '24,000',
};
const LOGO_STORAGE_KEY = 'monsmecta_notice_logo';

const NoticeGeneratorModal = ({ isOpen, onClose, activeProduct = 'monsmecta' }) => {
  const { t } = useTranslation();
  const iframeRef = useRef(null);
  const fileInputRef = useRef(null);
  const panelRef = useModalBehavior(isOpen, onClose);

  const initialProd = SUPPORTED_PRODUCTS.includes(activeProduct) ? activeProduct : 'monsmecta';

  const [selectedProduct, setSelectedProduct] = useState(initialProd);
  const [selectedStyle, setSelectedStyle] = useState('light'); // 'light' | 'dark' | 'empathy'
  const [hospitalName, setHospitalName] = useState('');
  const [address, setAddress] = useState('');
  const [tel, setTel] = useState('');
  const [vetTel, setVetTel] = useState('');
  const [prices, setPrices] = useState(DEFAULT_PRICES);
  const [logoDataUrl, setLogoDataUrl] = useState('');
  const [logoFileName, setLogoFileName] = useState('');
  const [activeTab, setActiveTab] = useState('form'); // 'form' | 'preview' for mobile

  // Persist logo to localStorage so new-tab / mobile / batch print picks it up
  useEffect(() => {
    try {
      if (logoDataUrl) {
        localStorage.setItem(LOGO_STORAGE_KEY, logoDataUrl);
      } else {
        localStorage.removeItem(LOGO_STORAGE_KEY);
      }
    } catch {
      // Ignore storage quota errors
    }
  }, [logoDataUrl]);

  const sendUpdateToIframe = useCallback(() => {
    if (iframeRef.current && iframeRef.current.contentWindow) {
      iframeRef.current.contentWindow.postMessage(
        {
          type: 'UPDATE_POSTER',
          product: selectedProduct,
          style: selectedStyle,
          name: hospitalName,
          address,
          tel,
          vetTel,
          prices,
          logoDataUrl,
        },
        '*'
      );
    }
  }, [selectedProduct, selectedStyle, hospitalName, address, tel, vetTel, prices, logoDataUrl]);

  useEffect(() => {
    sendUpdateToIframe();
  }, [sendUpdateToIframe]);

  useEffect(() => {
    const handleReadyMessage = (event) => {
      if (event.data && event.data.type === 'POSTER_READY') {
        sendUpdateToIframe();
      }
    };
    window.addEventListener('message', handleReadyMessage);
    return () => window.removeEventListener('message', handleReadyMessage);
  }, [sendUpdateToIframe]);

  // Construct URL with query parameters for new window, mobile autoprint, and 3-in-1 batch print
  const getPosterUrl = (autoprint = false, productOverride = null) => {
    const params = new URLSearchParams();
    params.set('product', productOverride || selectedProduct);
    params.set('style', selectedStyle);
    if (hospitalName) params.set('name', hospitalName);
    if (address) params.set('address', address);
    if (tel) params.set('tel', tel);
    if (vetTel) params.set('vetTel', vetTel);
    params.set('priceMonsmecta', prices.monsmecta);
    params.set('priceHepamax', prices.hepamax);
    params.set('priceUrinary', prices.urinary);
    if (logoDataUrl) params.set('useLogo', '1');
    if (autoprint) params.set('autoprint', '1');
    return `${import.meta.env.BASE_URL}notice_a4_winner_poster.html?${params.toString()}`;
  };

  const handlePrint = () => {
    const isMobileDevice =
      /Android|webOS|iPhone|iPad|iPod|BlackBerry|IEMobile|Opera Mini/i.test(navigator.userAgent) ||
      window.innerWidth < 1024;

    if (isMobileDevice) {
      window.open(getPosterUrl(true), '_blank');
    } else if (iframeRef.current && iframeRef.current.contentWindow) {
      try {
        iframeRef.current.contentWindow.postMessage({ type: 'PRINT_POSTER' }, '*');
      } catch {
        window.open(getPosterUrl(true), '_blank');
      }
    } else {
      window.open(getPosterUrl(true), '_blank');
    }
  };

  const handleBatchPrintAll = () => {
    window.open(getPosterUrl(true, 'all'), '_blank');
  };

  const handleOpenDirect = () => {
    window.open(getPosterUrl(false), '_blank');
  };

  const handleLogoUpload = (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    setLogoFileName(file.name);

    const reader = new FileReader();
    reader.onload = () => {
      const img = new Image();
      img.onload = () => {
        const maxW = 500;
        const maxH = 120;
        const ratio = Math.min(maxW / img.width, maxH / img.height, 1);
        const w = Math.max(1, Math.round(img.width * ratio));
        const h = Math.max(1, Math.round(img.height * ratio));
        const canvas = document.createElement('canvas');
        canvas.width = w;
        canvas.height = h;
        const ctx = canvas.getContext('2d');
        if (ctx) {
          ctx.drawImage(img, 0, 0, w, h);
          setLogoDataUrl(canvas.toDataURL('image/png'));
        } else {
          setLogoDataUrl(String(reader.result || ''));
        }
      };
      img.onerror = () => {
        setLogoDataUrl(String(reader.result || ''));
      };
      img.src = String(reader.result || '');
    };
    reader.readAsDataURL(file);
  };

  const handleRemoveLogo = () => {
    setLogoDataUrl('');
    setLogoFileName('');
    if (fileInputRef.current) fileInputRef.current.value = '';
  };

  const handlePriceChange = (val) => {
    setPrices((prev) => ({
      ...prev,
      [selectedProduct]: val,
    }));
  };

  if (!isOpen) return null;

  const productOptions = [
    {
      id: 'monsmecta',
      dot: 'bg-emerald-500',
      activeCls: 'bg-emerald-50 border-emerald-600 text-emerald-900 shadow-sm',
      label: t('notice.prodOriginal', '오리지널'),
      sub: t('notice.prodOriginalSub', '장 건강'),
    },
    {
      id: 'hepamax',
      dot: 'bg-orange-500',
      activeCls: 'bg-orange-50 border-orange-600 text-orange-900 shadow-sm',
      label: t('notice.prodHepamax', '헤파맥스'),
      sub: t('notice.prodHepamaxSub', '간 해독'),
    },
    {
      id: 'urinary',
      dot: 'bg-blue-600',
      activeCls: 'bg-blue-50 border-blue-600 text-blue-900 shadow-sm',
      label: t('notice.prodRenal', '레날 디톡스'),
      sub: t('notice.prodRenalSub', '신장·요독'),
    },
  ];

  const styleOptions = [
    {
      id: 'light',
      icon: '🖨️',
      label: t('notice.styleLight', '클린 인쇄형'),
      desc: t('notice.styleLightDesc', '잉크젯 밴딩 방지 추천'),
    },
    {
      id: 'dark',
      icon: '✨',
      label: t('notice.styleDark', '프리미엄 컬러'),
      desc: t('notice.styleDarkDesc', '다크 라벨 · 레이저용'),
    },
    {
      id: 'empathy',
      icon: '🐾',
      label: t('notice.styleEmpathy', '보호자 공감형'),
      desc: t('notice.styleEmpathyDesc', '실물 사진 · 증상 카드'),
    },
  ];

  return (
    <div
      className="fixed inset-0 z-[70] flex items-center justify-center p-2 sm:p-4 bg-black/80 backdrop-blur-sm transition-opacity"
      role="dialog"
      aria-modal="true"
      aria-labelledby="notice-modal-title"
      onClick={(e) => handleBackdropClick(e, onClose)}
    >
      <div
        ref={panelRef}
        tabIndex={-1}
        className="bg-slate-100 rounded-2xl sm:rounded-3xl shadow-2xl w-full max-w-6xl max-h-[96dvh] overflow-hidden flex flex-col relative animate-in fade-in zoom-in duration-300 focus:outline-none"
      >
        {/* Modal Header */}
        <div className="bg-white border-b border-slate-200 p-4 md:p-5 flex flex-col sm:flex-row justify-between items-center shrink-0 text-center sm:text-start relative">
          <div className="w-full sm:flex-1 pe-8 sm:pe-0">
            <h3
              id="notice-modal-title"
              className="text-base sm:text-xl md:text-2xl font-black text-[#00513b] flex flex-col sm:flex-row items-center sm:items-start gap-1.5 sm:gap-2 text-center sm:text-start"
            >
              <span className="text-lg md:text-2xl shrink-0 select-none">🖨️</span>
              <span className="break-keep flex-1">
                {t('notice.title', '동물병원 알림판 커스텀 출력')}
              </span>
            </h3>
            <p className="text-xs text-slate-500 hidden sm:block mt-1">
              {t(
                'notice.descV2',
                '오리지널·헤파맥스·레날 디톡스 3종과 3가지 인쇄 스타일을 선택하고, 병원명·로고·연락처를 넣어 바로 출력하세요.'
              )}
            </p>
          </div>
          <button
            onClick={onClose}
            aria-label={t('common.close', '닫기')}
            className="absolute top-2.5 end-2.5 sm:relative sm:top-auto sm:end-auto text-slate-400 hover:text-slate-600 bg-slate-100 hover:bg-slate-200 rounded-full min-w-[44px] min-h-[44px] flex items-center justify-center transition-colors focus:outline-none cursor-pointer"
          >
            <svg className="w-5 h-5 md:w-6 md:h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>

        {/* Mobile Tabs */}
        <div className="lg:hidden flex border-b border-slate-200 bg-white shrink-0" role="tablist">
          <button
            type="button"
            role="tab"
            aria-selected={activeTab === 'form'}
            onClick={() => setActiveTab('form')}
            className={`flex-1 py-3 text-sm font-bold text-center border-b-2 transition-all flex items-center justify-center gap-1.5 min-h-[44px] ${
              activeTab === 'form'
                ? 'border-[#00513b] text-[#00513b] bg-emerald-50/50'
                : 'border-transparent text-slate-500 hover:text-slate-700'
            }`}
          >
            <span>✏️</span> {t('notice.tabForm', '정보 입력')}
          </button>
          <button
            type="button"
            role="tab"
            aria-selected={activeTab === 'preview'}
            onClick={() => setActiveTab('preview')}
            className={`flex-1 py-3 text-sm font-bold text-center border-b-2 transition-all flex items-center justify-center gap-1.5 min-h-[44px] ${
              activeTab === 'preview'
                ? 'border-[#00513b] text-[#00513b] bg-emerald-50/50'
                : 'border-transparent text-slate-500 hover:text-slate-700'
            }`}
          >
            <span>👁️</span> {t('notice.tabPreview', '알림판 미리보기')}
          </button>
        </div>

        {/* Modal Body */}
        <div className="flex flex-col lg:flex-row flex-1 overflow-hidden">
          {/* Left: Configuration & Hospital Form */}
          <div
            className={`${
              activeTab === 'form' ? 'flex' : 'hidden'
            } lg:flex flex-col w-full lg:w-[38%] xl:w-[36%] bg-white p-4 md:p-5 overflow-y-auto border-e border-slate-200 shrink-0`}
          >
            <div className="space-y-4 flex-1">
              {/* 1. 제품 선택 (3종) */}
              <div>
                <div className="text-xs font-extrabold text-slate-700 mb-1.5 flex items-center justify-between">
                  <span>{t('notice.selectProduct', '1. 제품 선택 (3종)')}</span>
                </div>
                <div className="grid grid-cols-3 gap-1.5" role="radiogroup" aria-label={t('notice.selectProduct', '제품 선택')}>
                  {productOptions.map((opt) => {
                    const active = selectedProduct === opt.id;
                    return (
                      <button
                        key={opt.id}
                        type="button"
                        role="radio"
                        aria-checked={active}
                        onClick={() => setSelectedProduct(opt.id)}
                        className={`min-h-[48px] px-2 py-2 rounded-xl border text-center transition-all cursor-pointer flex flex-col items-center justify-center gap-0.5 ${
                          active
                            ? opt.activeCls
                            : 'bg-slate-50 border-slate-200 text-slate-600 hover:bg-slate-100'
                        }`}
                      >
                        <span className="flex items-center gap-1 text-xs font-black leading-tight">
                          <span className={`w-2 h-2 rounded-full ${opt.dot}`} aria-hidden="true" />
                          {opt.label}
                        </span>
                        <span className="text-[10px] font-semibold opacity-75">{opt.sub}</span>
                      </button>
                    );
                  })}
                </div>
              </div>

              {/* 2. 디자인 스타일 선택 (3종) */}
              <div>
                <div className="text-xs font-extrabold text-slate-700 mb-1.5">
                  {t('notice.selectStyle', '2. 인쇄 스타일 선택')}
                </div>
                <div className="grid grid-cols-3 gap-1.5" role="radiogroup" aria-label={t('notice.selectStyle', '인쇄 스타일 선택')}>
                  {styleOptions.map((st) => {
                    const active = selectedStyle === st.id;
                    return (
                      <button
                        key={st.id}
                        type="button"
                        role="radio"
                        aria-checked={active}
                        onClick={() => setSelectedStyle(st.id)}
                        className={`min-h-[54px] px-1.5 py-2 rounded-xl border text-center transition-all cursor-pointer flex flex-col items-center justify-center gap-0.5 ${
                          active
                            ? 'bg-emerald-50 border-[#00513b] text-[#00513b] shadow-sm'
                            : 'bg-slate-50 border-slate-200 text-slate-600 hover:bg-slate-100'
                        }`}
                      >
                        <span className="text-xs font-black leading-tight">
                          {st.icon} {st.label}
                        </span>
                        <span className="text-[10px] font-semibold opacity-75 leading-tight break-keep">
                          {st.desc}
                        </span>
                      </button>
                    );
                  })}
                </div>
              </div>

              {/* 3. 병원 정보 입력 */}
              <div className="space-y-3 pt-1 border-t border-slate-100" translate="no">
                <div>
                  <label htmlFor="notice-hospital-name" className="block text-xs font-bold text-slate-700 mb-1">
                    {t('notice.hospitalName', '동물병원명')}
                  </label>
                  <input
                    id="notice-hospital-name"
                    type="text"
                    value={hospitalName}
                    onChange={(e) => setHospitalName(e.target.value)}
                    placeholder={t('notice.hospitalNamePlaceholder', '예) 에스앤제이 동물병원')}
                    className="w-full px-3.5 py-2 rounded-xl border border-slate-300 focus:ring-2 focus:ring-[#10B981] focus:border-[#10B981] transition-all bg-slate-50 focus:bg-white text-base sm:text-sm"
                  />
                </div>

                {/* 병원 로고 업로드 */}
                <div>
                  <label htmlFor="notice-hospital-logo" className="block text-xs font-bold text-slate-700 mb-1">
                    {t('notice.hospitalLogo', '병원 로고 이미지 (선택)')}
                  </label>
                  <input
                    ref={fileInputRef}
                    id="notice-hospital-logo"
                    type="file"
                    accept="image/png,image/jpeg,image/webp,image/svg+xml"
                    onChange={handleLogoUpload}
                    className="hidden"
                  />
                  {logoDataUrl ? (
                    <div className="flex items-center justify-between gap-2 px-3 py-2 rounded-xl border border-emerald-300 bg-emerald-50/50">
                      <div className="flex items-center gap-2 min-w-0">
                        <img
                          src={logoDataUrl}
                          alt={logoFileName || 'logo'}
                          className="h-7 max-w-[110px] object-contain bg-white rounded px-1 border border-slate-200"
                        />
                        <span className="text-xs font-semibold text-slate-700 truncate">{logoFileName}</span>
                      </div>
                      <button
                        type="button"
                        onClick={handleRemoveLogo}
                        className="text-xs font-bold text-rose-600 hover:text-rose-800 px-2 py-1 rounded-lg bg-white border border-rose-200 shrink-0 cursor-pointer"
                      >
                        {t('notice.removeLogo', '삭제')}
                      </button>
                    </div>
                  ) : (
                    <button
                      type="button"
                      onClick={() => fileInputRef.current?.click()}
                      className="w-full min-h-[42px] px-3 py-2 rounded-xl border border-dashed border-slate-300 hover:border-[#00513b] bg-slate-50 hover:bg-emerald-50/30 text-slate-600 text-xs font-bold transition-colors flex items-center justify-center gap-1.5 cursor-pointer"
                    >
                      <span aria-hidden="true">🏥</span>
                      {t('notice.uploadLogoBtn', '병원 로고 PNG/JPG 올리기 (없으면 상호 텍스트 표시)')}
                    </button>
                  )}
                </div>

                <div>
                  <label htmlFor="notice-hospital-address" className="block text-xs font-bold text-slate-700 mb-1">
                    {t('notice.hospitalAddress', '병원주소(선택)')}
                  </label>
                  <input
                    id="notice-hospital-address"
                    type="text"
                    value={address}
                    onChange={(e) => setAddress(e.target.value)}
                    placeholder={t('notice.hospitalAddressPlaceholder', '예) 경기도 용인시 처인구 포곡읍 ...')}
                    className="w-full px-3.5 py-2 rounded-xl border border-slate-300 focus:ring-2 focus:ring-[#10B981] focus:border-[#10B981] transition-all bg-slate-50 focus:bg-white text-base sm:text-sm"
                  />
                </div>

                <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                  <div>
                    <label htmlFor="notice-hospital-tel" className="block text-xs font-bold text-slate-700 mb-1">
                      {t('notice.hospitalTel', '병원전화번호(선택)')}
                    </label>
                    <input
                      id="notice-hospital-tel"
                      type="tel"
                      inputMode="tel"
                      value={tel}
                      onChange={(e) => setTel(e.target.value)}
                      placeholder={t('notice.hospitalTelPlaceholder', '예) 031-321-6562')}
                      className="w-full px-3 py-2 rounded-xl border border-slate-300 focus:ring-2 focus:ring-[#10B981] focus:border-[#10B981] transition-all bg-slate-50 focus:bg-white text-base sm:text-sm"
                    />
                  </div>
                  <div>
                    <label htmlFor="notice-vet-tel" className="block text-xs font-bold text-slate-700 mb-1">
                      {t('notice.vetTel', '원장님전화번호(선택)')}
                    </label>
                    <input
                      id="notice-vet-tel"
                      type="tel"
                      inputMode="tel"
                      value={vetTel}
                      onChange={(e) => setVetTel(e.target.value)}
                      placeholder={t('notice.vetTelPlaceholder', '예) 010-1234-5678')}
                      className="w-full px-3 py-2 rounded-xl border border-slate-300 focus:ring-2 focus:ring-[#10B981] focus:border-[#10B981] transition-all bg-slate-50 focus:bg-white text-base sm:text-sm"
                    />
                  </div>
                </div>

                <div>
                  <div className="flex items-center justify-between mb-1">
                    <label htmlFor="notice-price" className="text-xs font-bold text-slate-700">
                      {t('notice.price', '판매가(선택)')}
                    </label>
                    <span className="text-[11px] font-semibold text-slate-400">
                      {t('notice.priceHint', '비우면 "데스크 문의"로 표시')}
                    </span>
                  </div>
                  <input
                    id="notice-price"
                    type="text"
                    inputMode="numeric"
                    value={prices[selectedProduct]}
                    onChange={(e) => handlePriceChange(e.target.value)}
                    placeholder={DEFAULT_PRICES[selectedProduct]}
                    className="w-full px-3.5 py-2 rounded-xl border border-slate-300 focus:ring-2 focus:ring-[#10B981] focus:border-[#10B981] transition-all bg-slate-50 focus:bg-white text-base sm:text-sm"
                  />
                </div>
              </div>
            </div>

            {/* Mobile quick preview toggle */}
            <button
              type="button"
              onClick={() => setActiveTab('preview')}
              className="lg:hidden w-full my-3 min-h-[44px] py-2.5 bg-emerald-50 text-[#00513b] border border-emerald-300 rounded-xl font-bold text-xs flex items-center justify-center gap-1.5 hover:bg-emerald-100 transition-colors cursor-pointer"
            >
              <span aria-hidden="true">👁️</span> {t('notice.checkPreviewBtn', '알림판 미리보기 확인하기')}
            </button>

            {/* Print Action Buttons */}
            <div className="space-y-2 pt-3 mt-3 border-t border-slate-200">
              <button
                type="button"
                onClick={handlePrint}
                className="w-full min-h-[46px] py-3 bg-[#00513b] hover:bg-[#003b2b] text-white rounded-xl font-bold text-sm sm:text-base shadow-lg hover:shadow-xl transition-all flex items-center justify-center gap-2 cursor-pointer"
              >
                <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17 17h2a2 2 0 002-2v-4a2 2 0 00-2-2H5a2 2 0 00-2 2v4a2 2 0 002 2h2m2 4h6a2 2 0 002-2v-4a2 2 0 00-2-2H9a2 2 0 00-2 2v4a2 2 0 002 2zm8-12V5a2 2 0 00-2-2H9a2 2 0 00-2 2v4h10z" />
                </svg>
                {t('notice.printBtn', 'A4 알림판 인쇄하기')}
              </button>

              <button
                type="button"
                onClick={handleBatchPrintAll}
                className="w-full min-h-[44px] py-2.5 bg-amber-50 hover:bg-amber-100 text-amber-900 border-2 border-amber-400 rounded-xl font-extrabold text-xs sm:text-sm transition-colors flex items-center justify-center gap-1.5 cursor-pointer"
              >
                <span aria-hidden="true">📚</span>
                {t('notice.printAll3Btn', '3종 한 번에 인쇄하기 (오리지널·헤파맥스·레날)')}
              </button>

              <button
                type="button"
                onClick={handleOpenDirect}
                className="w-full min-h-[40px] py-2 bg-slate-100 hover:bg-slate-200 text-slate-700 rounded-xl font-semibold text-xs transition-colors flex items-center justify-center gap-1.5 border border-slate-300 cursor-pointer"
              >
                <svg className="w-3.5 h-3.5 text-slate-500" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
                </svg>
                {t('notice.openNewTab', '새 창에서 원본 보기 & Wi-Fi 출력')}
              </button>

              <p className="text-[11px] text-slate-400 text-center leading-snug">
                {t(
                  'notice.printHelp',
                  "모바일 Wi-Fi 프린터 및 PC 인쇄를 모두 지원합니다. 인쇄 창에서 '머리글/바닥글'을 해제하시면 깔끔합니다."
                )}
              </p>
            </div>
          </div>

          {/* Right: Live A4 Preview */}
          <div
            className={`${
              activeTab === 'preview' ? 'flex' : 'hidden'
            } lg:flex flex-col flex-1 bg-slate-200/70 border-s border-slate-200 p-3 sm:p-5 items-center justify-start overflow-y-auto relative`}
          >
            {/* Mobile preview action bar */}
            <div className="lg:hidden w-full max-w-[400px] flex items-center justify-between gap-2 mb-3 bg-white p-2.5 rounded-xl border border-slate-300 shadow-sm shrink-0">
              <button
                type="button"
                onClick={() => setActiveTab('form')}
                className="text-xs font-bold text-slate-600 px-3 py-2 rounded-lg bg-slate-100 hover:bg-slate-200 transition-colors min-h-[40px]"
              >
                ← {t('notice.editInfo', '정보 수정')}
              </button>
              <button
                type="button"
                onClick={handlePrint}
                className="text-xs font-bold text-white px-4 py-2 rounded-lg bg-[#00513b] hover:bg-[#003b2b] shadow transition-colors flex items-center gap-1 min-h-[40px]"
              >
                <span>🖨️</span> {t('notice.printNow', '바로 인쇄하기')}
              </button>
            </div>

            {/* Poster Canvas */}
            <div className="w-full flex justify-center items-start my-auto py-1">
              <div className="origin-top transform scale-[0.38] xs:scale-[0.45] sm:scale-[0.55] md:scale-[0.65] lg:scale-[0.5] xl:scale-[0.62] 2xl:scale-[0.7] transition-transform duration-200">
                <div className="w-[794px] h-[1123px] bg-white shadow-2xl overflow-hidden border border-slate-300 relative rounded-sm">
                  <iframe
                    ref={iframeRef}
                    src={`${import.meta.env.BASE_URL}notice_a4_winner_poster.html?product=${initialProd}&style=light`}
                    onLoad={sendUpdateToIframe}
                    className="w-[794px] h-[1123px] border-0 absolute top-0 left-0"
                    title={t('notice.previewTitle', '알림판 미리보기')}
                  />
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default NoticeGeneratorModal;
