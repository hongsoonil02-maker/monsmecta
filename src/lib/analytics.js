/**
 * GA4 + UTM 유입 추적 유틸리티
 *
 * 1) UTM 캡처: 문자/DM/블로그 등에 붙인 링크의 utm_source·utm_medium·utm_campaign·
 *    utm_content·utm_term 을 세션 최초 방문 시점에 읽어 sessionStorage 에 보관한다.
 *    이후 모달 신청·발주 제출 시 `appendTrackingFields()` 로 폼 데이터에 실어 보내면
 *    Google Sheets(샘플신청/프로나오 시트)에 "어느 채널이 이 병원을 데려왔는지"가 남는다.
 *
 * 2) GA4: 측정 ID(G-XXXXXXX)가 확인되면 gtag.js 를 주입한다. ID 는 아래 상수에 직접
 *    붙여넣거나 GitHub Actions secret `VITE_GA_MEASUREMENT_ID` 로 주입할 수 있다.
 *    ID 가 없으면 아무 것도 주입하지 않고, 이미 페이지에 gtag(예: GTM)가 있으면 그대로 쓴다.
 */

const GA_ID_PATTERN = /^G-[A-Z0-9]{4,}$/;

// GA4 측정 ID를 여기에 붙여넣으면 코드 배포만으로 수집이 시작된다. (예: 'G-ABC1234DEF')
// 비워두면 `import.meta.env.VITE_GA_MEASUREMENT_ID` 를 사용한다.
//
// 몬스멕타 전용 속성(parvogel.kr 의 G-TCS7K95KBC 와 분리). index.html <head> 의 gtag 태그와
// 같은 ID 이며, 그 태그가 이미 있으면 initAnalytics() 는 중복 주입을 건너뛰고 이벤트만 보낸다.
const HARDCODED_GA_MEASUREMENT_ID = 'G-E05C8HBQB8';

export const UTM_KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term'];

const UTM_STORAGE_KEY = 'monsmecta_utm_v1';
const UTM_TTL = 30 * 24 * 60 * 60 * 1000; // 30일 (sessionStorage 만료를 대비한 안전장치)

let cachedUtm = null;
let initialized = false;

const sessionGet = (key) => {
  try {
    return window.sessionStorage.getItem(key);
  } catch {
    return null;
  }
};

const sessionSet = (key, value) => {
  try {
    window.sessionStorage.setItem(key, value);
  } catch {
    /* 사파리 프라이빗 모드 등 저장 불가 환경은 무시 */
  }
};

const readUtmFromUrl = () => {
  const params = {};
  try {
    const search = new URLSearchParams(window.location.search);
    UTM_KEYS.forEach((key) => {
      const value = search.get(key);
      if (value && value.trim()) params[key] = value.trim().slice(0, 200);
    });
  } catch {
    /* ignore */
  }
  return params;
};

const readLanding = () => {
  try {
    return window.location.pathname || '/';
  } catch {
    return '';
  }
};

const readReferrer = () => {
  try {
    const ref = document.referrer;
    if (!ref) return '';
    const host = new URL(ref).hostname;
    return host && host !== window.location.hostname ? host : '';
  } catch {
    return '';
  }
};

const hasUtmValues = (utm) => !!utm && UTM_KEYS.some((key) => !!utm[key]);

/**
 * 이번 세션의 유입 정보. URL 에 utm 이 있으면 새로 저장하고,
 * 없으면 같은 세션에서 먼저 저장된 값을 재사용한다.
 */
export function getUtm() {
  if (typeof window === 'undefined') return {};
  if (hasUtmValues(cachedUtm)) return cachedUtm;

  const fromUrl = readUtmFromUrl();
  if (Object.keys(fromUrl).length > 0) {
    cachedUtm = {
      ...fromUrl,
      landing: readLanding(),
      referrer: readReferrer(),
      capturedAt: new Date().toISOString(),
    };
    sessionSet(UTM_STORAGE_KEY, JSON.stringify(cachedUtm));
    return cachedUtm;
  }

  try {
    const saved = JSON.parse(sessionGet(UTM_STORAGE_KEY) || 'null');
    const fresh = saved && saved.capturedAt
      && (Date.now() - new Date(saved.capturedAt).getTime()) < UTM_TTL;
    if (fresh && hasUtmValues(saved)) {
      cachedUtm = saved;
      return cachedUtm;
    }
  } catch {
    /* ignore */
  }

  cachedUtm = { landing: readLanding(), referrer: readReferrer(), capturedAt: new Date().toISOString() };
  return cachedUtm;
}

/**
 * 폼 제출 데이터(URLSearchParams)에 유입 정보를 덧붙인다.
 * Apps Script 는 헤더에 없는 필드를 자동으로 새 열로 추가하므로,
 * 기존 시트 구조를 깨지 않고 utm_* 열이 뒤에 붙는다.
 */
export function appendTrackingFields(params) {
  const utm = getUtm();
  UTM_KEYS.forEach((key) => params.append(key, utm[key] || ''));
  params.append('utm_landing', utm.landing || '');
  params.append('utm_referrer', utm.referrer || '');
  return params;
}

function ensureGtag() {
  if (typeof window === 'undefined') return false;
  window.dataLayer = window.dataLayer || [];
  if (typeof window.gtag !== 'function') {
    window.gtag = function gtag() {
      window.dataLayer.push(arguments);
    };
  }
  return true;
}

function resolveMeasurementId() {
  let fromEnv;
  try {
    fromEnv = (import.meta.env && import.meta.env.VITE_GA_MEASUREMENT_ID) || '';
  } catch {
    fromEnv = '';
  }
  const candidates = [HARDCODED_GA_MEASUREMENT_ID, String(fromEnv).trim()];
  for (const id of candidates) {
    if (id && GA_ID_PATTERN.test(id)) return id;
  }
  return '';
}

/** 앱 시작 시 한 번 호출: UTM 확정 + (ID가 있으면) GA4 초기화 */
export function initAnalytics() {
  if (initialized || typeof window === 'undefined') return;
  initialized = true;

  getUtm();

  const measurementId = resolveMeasurementId();
  if (!measurementId) return; // 측정 ID 미설정: 주입하지 않음 (기존 gtag 가 있으면 trackEvent 가 그대로 사용)

  ensureGtag();

  if (!document.querySelector('script[data-monsmecta-ga4]')) {
    const script = document.createElement('script');
    script.async = true;
    script.src = `https://www.googletagmanager.com/gtag/js?id=${encodeURIComponent(measurementId)}`;
    script.setAttribute('data-monsmecta-ga4', 'true');
    document.head.appendChild(script);

    window.gtag('js', new Date());
    window.gtag('config', measurementId, { send_page_view: true });
  }
}

/** GA4 이벤트 전송 (gtag 없으면 조용히 무시) */
export function trackEvent(eventName, params = {}) {
  if (typeof window === 'undefined' || typeof window.gtag !== 'function') return;
  try {
    const payload = { ...params };
    const utm = getUtm();
    UTM_KEYS.forEach((key) => {
      if (utm[key]) payload[key] = utm[key];
    });
    if (utm.landing) payload.utm_landing = utm.landing;
    window.gtag('event', eventName, payload);
  } catch {
    /* 추적 실패가 사용자 흐름을 막지 않도록 무시 */
  }
}

/** GA4 전환(키 이벤트)로 표시할 이벤트 이름 목록 (PR 본문·GA4 설정 안내용) */
export const CONVERSION_EVENTS = ['sample_request_submit', 'order_submit'];
