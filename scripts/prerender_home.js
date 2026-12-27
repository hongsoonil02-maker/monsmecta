#!/usr/bin/env node
/**
 * 몬스멕타 홈('/') 프리렌더 — build 후 dist/index.html에 정적 본문·FAQPage를 주입한다.
 *
 * 배경: 사이트가 Vite CSR이라 GPTBot·ClaudeBot·PerplexityBot 같은 JS 미실행 크롤러가
 * 받는 본문이 title 36자뿐이었습니다(렌더 후 14,000자). 화면은 그대로 두고,
 * #root 안에 제품·라벨 등록정보·샘플·유통 원칙·FAQ를 정적 HTML로 심습니다.
 * JS가 실행되면 React가 #root를 교체하므로 화면 동작은 바뀌지 않습니다.
 *
 * FAQPage 구조화데이터도 이 스크립트가 src/data/faqs.js 하나만 보고 생성합니다.
 * → 화면 FAQ(FAQSection.jsx)와 스키마가 항상 1:1로 일치합니다.
 */
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { PRODUCTS } from '../src/data/products.js';
import { LABEL_DATA } from '../src/data/labels.js';
import { FAQS } from '../src/data/faqs.js';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const rootDir = path.resolve(__dirname, '..');
const distDir = path.resolve(rootDir, 'dist');
const indexPath = path.resolve(distDir, 'index.html');

const SITE = 'https://monsmecta.kr';
const ORG_ID = `${SITE}/#organization`;
const HOSPITAL_ID = 'https://snj-vet.com/#hospital';

const escapeHtml = (str) =>
  String(str ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');

const LINEUP = [
  {
    key: 'monsmecta',
    name: '몬스멕타 오리지널 (MONSMECTA ORIGINAL)',
    use: '장 점막 보호·정장 작용 · 파보·로타·코로나 등 장 질환 저항력 향상에 도움',
  },
  {
    key: 'hepamax',
    name: '몬스멕타 헤파맥스 (HEPAMAX)',
    use: '간 기능 개선·간세포 재생 보조 · 장-간 축(Gut-Liver Axis) 케어',
  },
  {
    key: 'urinary',
    name: '몬스멕타 레날디톡스 (RENAL DETOX)',
    use: '장-신장 축 요독 디톡스 · 비피도박테리움 롱검 1,000억 CFU와 나노 몬모릴로나이트',
  },
];

function buildLineupTable() {
  const rows = LINEUP.map(({ key, name, use }) => {
    const label = LABEL_DATA[key] || {};
    const volume = PRODUCTS[key]?.volume || label.weight_val || '100ml';
    return `<tr>
          <td style="padding:0.75rem 1rem; border:1px solid #e2e8f0; font-weight:700; color:#0f172a;">${escapeHtml(name)}</td>
          <td style="padding:0.75rem 1rem; border:1px solid #e2e8f0; color:#334155;">${escapeHtml(use)}</td>
          <td style="padding:0.75rem 1rem; border:1px solid #e2e8f0; color:#334155;">${escapeHtml(volume)}</td>
          <td style="padding:0.75rem 1rem; border:1px solid #e2e8f0; color:#334155;">${escapeHtml(label.reg_no || '제XX9UY0145호')}</td>
        </tr>`;
  }).join('\n');

  return `<div style="overflow-x:auto; margin:1rem 0;"><table style="width:100%; border-collapse:collapse; font-size:0.95rem; border:1px solid #e2e8f0;">
        <thead><tr style="background:#f8fafc;">
          <th style="padding:0.75rem 1rem; text-align:left; border:1px solid #e2e8f0;">제품</th>
          <th style="padding:0.75rem 1rem; text-align:left; border:1px solid #e2e8f0;">적응·용도</th>
          <th style="padding:0.75rem 1rem; text-align:left; border:1px solid #e2e8f0;">용량</th>
          <th style="padding:0.75rem 1rem; text-align:left; border:1px solid #e2e8f0;">사료성분등록번호</th>
        </tr></thead>
        <tbody>${rows}</tbody>
      </table></div>`;
}

function buildFaqHtml() {
  return FAQS.map(
    (item, idx) => `<div style="margin-bottom:1.25rem;">
          <h3 style="font-size:1.05rem; font-weight:800; color:#0f172a; margin-bottom:0.4rem;">Q${idx + 1}. ${escapeHtml(item.q)}</h3>
          <p style="margin:0; line-height:1.75; color:#334155;">${escapeHtml(item.a)}</p>
        </div>`,
  ).join('\n');
}

function buildFaqJsonLd() {
  const payload = {
    '@context': 'https://schema.org',
    '@type': 'FAQPage',
    '@id': `${SITE}/#faq`,
    url: `${SITE}/#faq`,
    inLanguage: 'ko-KR',
    isPartOf: { '@id': `${SITE}/#website` },
    mainEntity: FAQS.map((item) => ({
      '@type': 'Question',
      name: item.q,
      acceptedAnswer: { '@type': 'Answer', text: item.a },
    })),
  };
  return `<script id="faq-ld" type="application/ld+json">\n${JSON.stringify(payload, null, 2)}\n</script>`;
}

function buildBenefitsHtml() {
  const items = [
    {
      title: '원내 알림판 제공',
      desc: "대기실·진료실 비치용 A4 아크릴 스탠드 안내 알림판을 무상으로 제공합니다. 병원명·주소·연락처를 맞춤 인쇄하고, '반려동물 가정 상비겔 · 활기명수' 처방·안내를 돕습니다.",
    },
    {
      title: '우드륨보드 제공 (420×600×5)',
      desc: '원내 대기실·카운터에 세워 두는 대형 우드륨보드(420×600×5)를 병원명·주소·연락처 맞춤 제작으로 제공해 원내 진열과 보호자 시인성을 높입니다.',
    },
    {
      title: '병원 전용 OEM / PB 제조',
      desc: 'MOQ 500병 단위 주문자 상표 부착 생산(OEM)·병원 전용 브랜드(PB)로 병원 로고·병원명·주소·연락처를 맞춤 인쇄합니다. 디자인·동판·제조비·물류비 등 별도 추가 비용 없이 현행 공급가 그대로 공급하며, MOQ 500병이 유일한 조건입니다. 유통기한 18개월로 월 42병 수준 소진 시 1년 내 여유 있게 판매할 수 있으며, 원내 단독 유통으로 타 병원·온라인 가격 비교를 차단합니다.',
    },
  ];
  const list = items
    .map((item) => `<li style="margin-bottom:0.6rem;"><strong>${escapeHtml(item.title)}</strong> — ${escapeHtml(item.desc)}</li>`)
    .join('');
  return `<h2 style="font-size:1.5rem; font-weight:800; margin:2rem 0 0.75rem;">동물병원 입점 지원 혜택 3종</h2>\n          <ul style="margin:0 0 1rem 1.2rem; padding-left:0.4rem; line-height:1.8; color:#334155;">${list}</ul>\n          <p style="color:#475569; font-size:0.95rem;">OEM/PB는 디자인·동판·제조비·물류비 등 별도 추가 비용 없이 현행 공급가 그대로, MOQ 500병만으로 진행합니다. 알림판·우드륨보드·OEM/PB의 세부 일정과 공급 단가는 병원별 1:1 상담으로 안내합니다.</p>`;
}

function buildIngredientsHtml() {
  return LINEUP.map(({ key, name }) => {
    const label = LABEL_DATA[key] || {};
    const items = (label.ingredients || [])
      .map(
        (ing) =>
          `<li style="margin-bottom:0.35rem;"><strong>${escapeHtml(ing.title)}</strong> — ${escapeHtml(ing.desc)}${
            ing.note ? ` <span style="color:#64748b;">(${escapeHtml(ing.note.replace(/\n/g, ' '))})</span>` : ''
          }</li>`,
      )
      .join('');
    return `<div style="margin:1.25rem 0;">
          <h3 style="font-size:1.1rem; font-weight:800; color:#0f172a; margin-bottom:0.4rem;">${escapeHtml(name)} 핵심 성분</h3>
          <ul style="margin:0.5rem 0 0 1.2rem; padding-left:0.4rem; line-height:1.7; color:#334155;">${items}</ul>
          <p style="margin:0.5rem 0 0; font-size:0.9rem; color:#64748b;">원료: ${escapeHtml(label.ingredients_list_val || '')}</p>
        </div>`;
  }).join('\n');
}

function buildHomeBody() {
  const label = LABEL_DATA.monsmecta || {};
  return `\n      <div id="root">\n        <main id="static-home" style="max-width:900px; margin:2rem auto; padding:1.5rem; font-family:-apple-system,BlinkMacSystemFont,'Pretendard','Malgun Gothic',sans-serif; color:#0f172a;">\n          <h1 style="font-size:2rem; font-weight:900; line-height:1.3; margin-bottom:1rem; word-break:keep-all;">몬스멕타(MONSMECTA) — 동물병원 전용 반려동물 장 점막 보호 솔루션</h1>\n          <p style="font-size:1.05rem; line-height:1.75; color:#334155;">몬스멕타는 개·고양이·조류(앵무새 등)·소동물(햄스터)·특수동물(도롱뇽)의 장 점막 보호와 소화기 케어에 사용하는 <strong>동물병원 전용(B2B) 보조사료</strong>입니다. 동물병원 처방 후 가정에 상비하는 <strong>반려동물 가정 상비겔 · 활기명수</strong> 콘셉트로도 소개됩니다. 고순도 초미세 나노 몬모릴로나이트에 특허 균주(Bacillus subtilis MORI)가 생산하는 DNJ, 비타민A, 전해질을 복합 배합해 장 점막 방어막을 빠르게 복구하도록 돕습니다. 온라인 쇼핑몰·오픈마켓·펫샵에는 유통하지 않으며, 동물병원 원장님께만 공급합니다.</p>\n\n          <h2 style="font-size:1.5rem; font-weight:800; margin:2rem 0 0.75rem;">제품 라인업 (3종 정식 처방 중)</h2>\n          ${buildLineupTable()}\n          <p style="color:#475569; font-size:0.95rem;">오리지널·헤파맥스·레날디톡스 모두 고점도 전용 펌프 적용으로 <strong>1펌핑 ≒ 약 2ml</strong>가 토출됩니다. 급여는 ${escapeHtml(label.feed1 || '1일 두당 2~4ml')} · ${escapeHtml(label.feed2 || '5~7일간 경구 급여 · 고점도 전용 펌프 1펌핑 ≒ 약 2ml')}.</p>\n\n          <h2 style="font-size:1.5rem; font-weight:800; margin:2rem 0 0.75rem;">반려동물 가정 상비겔 · 활기명수</h2>\n          <p style="font-size:1.05rem; line-height:1.75; color:#334155;">몬스멕타는 동물병원 처방 후 가정에 두고 상비하는 <strong>반려동물 가정 상비겔 · 활기명수</strong> 콘셉트로 소개됩니다. 고순도 나노 몬모릴로나이트 정장 지사 보조제로 구토·설사·식욕 저하 등 초기 소화기 증상에 대비하며, 의약품이 아닌 동물병원 전용 보조사료입니다.</p>\n\n          ${buildBenefitsHtml()}\n\n          <h2 style="font-size:1.5rem; font-weight:800; margin:2rem 0 0.75rem;">동물병원 원장님 무료 샘플</h2>\n          <p style="font-size:1.05rem; line-height:1.75; color:#334155;">동물병원 원장님께 <strong>몬스멕타 오리지널(100ml) 2병</strong>을 무료로 보내드립니다. 병원명·성함·연락처·배송 주소를 남겨 주시면 담당 수의사 자문위원이 임상 시험 리포트와 함께 발송합니다. <a href="#order" style="color:#047857; font-weight:600;">발주서 작성하기</a> · <a href="tel:031-321-6562" style="color:#047857; font-weight:600;">031-321-6562</a></p>\n\n          <h2 style="font-size:1.5rem; font-weight:800; margin:2rem 0 0.75rem;">제품별 핵심 성분</h2>
          ${buildIngredientsHtml()}

          <h2 style="font-size:1.5rem; font-weight:800; margin:2rem 0 0.75rem;">유통 원칙</h2>\n          <ul style="margin:0 0 1rem 1.2rem; padding-left:0.4rem; line-height:1.8; color:#334155;">\n            <li>모든 온라인 쇼핑몰·오픈마켓·소셜커머스·일반 펫샵에는 유통하지 않습니다(동물병원 전용).</li>\n            <li>공급 단가와 지역 독점 처방권은 병원별 1:1 상담으로 협의하며, 실제 판매 가격은 원장님이 자율 책정합니다.</li>\n            <li>사료성분등록 제XX9UY0145호 · 보조사료(미생물제·액상·반려동물용) · 유통기한 제조일로부터 18개월.</li>\n          </ul>\n\n          <h2 style="font-size:1.5rem; font-weight:800; margin:2rem 0 0.75rem;">보관·주의사항</h2>
          <ul style="margin:0 0 1rem 1.2rem; padding-left:0.4rem; line-height:1.8; color:#334155;">
            <li>직사광선을 피해 건조하고 서늘한 곳에 보관하고, 제품 특성상 가라앉는 성분이 있으므로 흔들어서 사용합니다.</li>
            <li>본 제품은 반려동물 전용이므로 사람이 섭취하지 않습니다.</li>
            <li>유통기한은 제조일로부터 18개월입니다.</li>
            <li>처방·급여량은 수의사 판단에 따르며, 이상 반응 시 즉시 진료를 받습니다.</li>
          </ul>

          <h2 style="font-size:1.5rem; font-weight:800; margin:2rem 0 0.75rem;">학술 자문과 운영 주체</h2>\n          <p style="font-size:1.05rem; line-height:1.75; color:#334155;">몬스멕타의 학술·자문단은 (전)서울대학교 수의과대학 출신 등 수의학 전문가로 구성되어 임상 데이터와 급여 기준을 검증합니다. 임상·처방 거점 및 브랜드 운영 주체는 경기도 용인시 처인구의 에스앤제이동물병원(홍순일 원장)입니다.</p>\n\n          <section id="faq" style="margin:2.5rem 0;">\n            <h2 style="font-size:1.5rem; font-weight:800; margin:0 0 0.75rem;">자주 묻는 질문 (FAQ)</h2>\n            ${buildFaqHtml()}\n          </section>\n\n          <p style="margin-top:2rem; padding-top:1rem; border-top:1px solid #e2e8f0; color:#64748b; font-size:0.9rem; line-height:1.7;">\n            에스앤제이 동물병원 · 대표 홍순일 · 사업자등록번호 792-66-00615 · 경기도 용인시 처인구 포곡읍 선장1로 98-8 · 031-321-6562<br />\n            몬스멕타는 동물병원 전용 보조사료이며 의약품이 아닙니다. 처방·급여는 수의사 판단에 따릅니다.\n          </p>\n        </main>\n      </div>\n    `;
}

function run() {
  if (!fs.existsSync(indexPath)) {
    console.error('[prerender_home] dist/index.html이 없습니다. `vite build`를 먼저 실행하세요.');
    process.exit(1);
  }

  let html = fs.readFileSync(indexPath, 'utf-8');
  const PLACEHOLDER = '<div id="root"></div>';

  if (!html.includes(PLACEHOLDER)) {
    console.warn('[prerender_home] #root 플레이스홀더를 찾지 못해 홈 프리렌더를 건너뜁니다.');
    return;
  }

  html = html.replace(PLACEHOLDER, buildHomeBody());

  if (!html.includes('id="faq-ld"')) {
    html = html.replace('</head>', `  ${buildFaqJsonLd()}\n</head>`);
  }

  fs.writeFileSync(indexPath, html, 'utf-8');
  console.log(`[prerender_home] dist/index.html 생성 — FAQ ${FAQS.length}문, 라인업 ${LINEUP.length}종`);
}

run();
