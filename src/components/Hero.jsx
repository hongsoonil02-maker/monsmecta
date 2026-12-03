import { useEffect, useState } from 'react';
import { useTranslation } from 'react-i18next';
import { PRODUCTS } from '../data/products';

const Hero = ({ setIsLabelModalOpen, onOpenSampleModal, activeProduct }) => {
  const { t } = useTranslation();
  const [deferredMediaReady, setDeferredMediaReady] = useState(false);

  useEffect(() => {
    const mount = () => setDeferredMediaReady(true);
    if ('requestIdleCallback' in window) {
      const id = window.requestIdleCallback(mount, { timeout: 4000 });
      return () => window.cancelIdleCallback && window.cancelIdleCallback(id);
    }
    const timer = setTimeout(mount, 2500);
    return () => clearTimeout(timer);
  }, []);

  const pData = PRODUCTS[activeProduct] || PRODUCTS['monsmecta'];
  
  const current = {
    title: pData.hero?.titleKey
      ? t(pData.hero.titleKey)
      : t(`products.${pData.id}.heroTitle`, { defaultValue: pData.hero?.title || pData.name_ko }),
    subtitle: pData.hero?.subtitleKey
      ? t(pData.hero.subtitleKey)
      : t(`products.${pData.id}.heroSubtitle`, { defaultValue: pData.hero?.subtitle || pData.desc }),
    badge: pData.id === 'monsmecta'
      ? t('heroBadge', pData.hero?.badge || '동물병원 전용 B2B 처방 솔루션')
      : t(`products.${pData.id}.heroBadge`, { defaultValue: pData.hero?.badge || t('heroBadge', '동물병원 전용 B2B 처방 솔루션') }),
    imgSrc: `${import.meta.env.BASE_URL}assets/${activeProduct === 'monsmecta' ? 'bottle' : activeProduct}_mockup.png`,
    badgeColor: pData.hero?.badgeColor || `bg-${pData.color}-600`,
    badgeText: t(`products.${pData.id}.heroBadgeText`, { defaultValue: pData.hero?.badgeText || '건강 케어' }),
    borderColor: pData.hero?.borderColor || `border-${pData.color}-100`,
    bgColor: pData.hero?.bgColor || `bg-${pData.color}-50`,
    poster: activeProduct === 'monsmecta' ? `${import.meta.env.BASE_URL}assets/bottle_mockup_2.png` : `${import.meta.env.BASE_URL}assets/${activeProduct}_mockup.png`,
    video: activeProduct === 'monsmecta' ? `${import.meta.env.BASE_URL}assets/video.mp4` : null
  };

  const handleOrderClick = (e) => {
    e.preventDefault();
    const orderSection = document.getElementById('order');
    if (orderSection) {
      orderSection.scrollIntoView({ behavior: 'smooth' });
    }
  };

  return (
    <section id="about" className="relative bg-gradient-to-br from-[#00513b] via-[#004230] to-[#00281d] text-white overflow-hidden pt-4 pb-8 sm:pt-8 sm:pb-12 md:py-[76px]">
      <div className="absolute inset-0 opacity-10 bg-[radial-gradient(circle_at_20%_20%,rgba(255,255,255,0.25),transparent_45%)]"></div>
      <div className="absolute inset-0 opacity-20 bg-[radial-gradient(circle_at_center,_var(--tw-gradient-stops))] from-emerald-400 via-transparent to-transparent mix-blend-overlay"></div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10 flex flex-col md:flex-row items-center gap-8 md:gap-12">
        <div className="md:w-1/2 space-y-4 sm:space-y-6 md:space-y-8 text-center md:text-start">
          <div className="inline-flex items-center gap-1.5 sm:gap-2 px-3 sm:px-4 py-1 sm:py-1.5 rounded-full bg-white/10 text-[11px] sm:text-sm font-medium border border-white/20 backdrop-blur-sm shadow-xl max-w-full text-balance">
            <span className="w-2 sm:w-2.5 h-2 sm:h-2.5 rounded-full bg-green-400 animate-pulse shadow-[0_0_8px_rgba(74,222,128,0.8)] shrink-0"></span>
            <span className="truncate max-w-[280px] xs:max-w-[340px] sm:max-w-none">{current.badge}</span>
          </div>
          <h1 className="text-2xl xs:text-3xl sm:text-4xl md:text-6xl font-black leading-snug sm:leading-tight tracking-tight drop-shadow-xl break-keep text-balance whitespace-pre-line">
            {current.title}
          </h1>
          <p className="text-xs sm:text-base md:text-xl text-emerald-50/95 leading-relaxed max-w-xl mx-auto md:mx-0 font-light whitespace-pre-line break-keep text-balance">
            {current.subtitle}
          </p>
          <div className="pt-2 sm:pt-4 flex flex-col sm:flex-row gap-2.5 sm:gap-3 w-full max-w-md mx-auto md:mx-0 justify-center md:justify-start">
            <button type="button" onClick={handleOrderClick} className="w-full sm:w-auto min-h-[44px] text-center bg-gradient-to-r from-yellow-400 to-yellow-500 text-[#00513b] text-sm sm:text-base md:text-lg font-black px-5 sm:px-7 py-3 sm:py-3.5 rounded-full shadow-[0_10px_30px_rgba(250,204,21,0.3)] hover:shadow-[0_15px_40px_rgba(250,204,21,0.5)] transform hover:-translate-y-0.5 hover:scale-105 active:scale-95 transition-all duration-300 flex items-center justify-center focus:outline-none focus-visible:ring-2 focus-visible:ring-yellow-200 cursor-pointer">
              {t('hero.orderBtn')}
            </button>
            <button type="button" onClick={onOpenSampleModal} className="w-full sm:w-auto min-h-[44px] text-center bg-emerald-500/80 hover:bg-emerald-500 text-white text-sm sm:text-base md:text-lg font-bold px-5 sm:px-7 py-3 sm:py-3.5 rounded-full border border-emerald-300/60 shadow-lg hover:shadow-emerald-500/40 transform hover:-translate-y-0.5 hover:scale-105 active:scale-95 transition-all duration-300 flex items-center justify-center focus:outline-none focus-visible:ring-2 focus-visible:ring-emerald-200 cursor-pointer">
              {t('hero.sampleBtn', '📦 원장님 무료 샘플')}
            </button>
            <button type="button" onClick={() => setIsLabelModalOpen(true)} className="w-full sm:w-auto min-h-[44px] text-center bg-white/10 backdrop-blur-md border border-white/30 text-white text-xs sm:text-sm font-semibold px-4 sm:px-5 py-2.5 sm:py-3 rounded-full hover:bg-white/20 transform hover:-translate-y-0.5 active:scale-95 transition-all duration-300 flex items-center justify-center focus:outline-none focus-visible:ring-2 focus-visible:ring-white cursor-pointer">
              {t('hero.specBtn')}
            </button>
          </div>
        </div>
        <div className="md:w-1/2 flex justify-center w-full relative group perspective">
          {/* Mockup Container */}
          <div className="relative w-full max-w-md transform transition-all duration-700 hover:scale-105 z-20">
            <div className="absolute -inset-1 bg-gradient-to-r from-yellow-400 to-emerald-500 rounded-3xl blur opacity-30 group-hover:opacity-50 transition duration-500"></div>
            <div className="relative bg-white rounded-3xl shadow-2xl overflow-hidden border border-white/40 aspect-[5/4]">
              {current.video && deferredMediaReady ? (
                <video
                  autoPlay
                  loop
                  muted
                  playsInline
                  preload="metadata"
                  poster={current.poster}
                  className="w-full h-full object-cover"
                >
                  <source src={current.video} type="video/mp4" />
                </video>
              ) : (
                <img
                  src={current.poster}
                  alt={current.title}
                  className="w-full h-full object-cover"
                />
              )}
            </div>

            {/* Overlaid Product Badge/Thumbnail */}
            <div className="absolute -bottom-6 -end-2 w-24 sm:-bottom-10 sm:-end-6 sm:w-36 h-auto drop-shadow-2xl hover:scale-110 transition-transform duration-500 z-30">
              <div className={`${current.badgeColor} text-white text-[10px] sm:text-xs font-bold px-2 py-1 rounded-t-lg text-center shadow-lg`}>{current.badgeText}</div>
              <img src={current.imgSrc} alt={current.title} className={`w-full h-auto object-contain rounded-b-2xl border-4 ${current.borderColor} shadow-xl ${current.bgColor}`} />
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};

export default Hero;
