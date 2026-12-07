import { MONSMECTA_LINEUP, CLINICAL_HIGHLIGHT } from '../data/academicSpecs'

const GEMINI_API_KEY =
  import.meta.env.VITE_FIREBASE_API_KEY || import.meta.env.VITE_GEMINI_API_KEY || ''
const MODEL_CANDIDATES = ['gemini-3.5-flash-lite', 'gemini-3.8-flash', 'gemini-3.5-flash']

function buildRuleBasedFallback(lead) {
  const memo = (lead.consultMemo || '').toLowerCase()
  let score = 55
  if (lead.sampleRequested) score += 20
  if (/(발주|도입|가격|단가|납품|샘플|적극|관심|신부전|파보|장염|구토)/.test(memo)) score += 18
  if (/(거절|필요없|보류|바쁨)/.test(memo)) score -= 22
  score = Math.max(15, Math.min(96, score))

  const aiGrade = score >= 75 ? 'HOT' : score >= 50 ? 'WARM' : 'NURTURE'
  const lineNames = (lead.interestLines || ['ORIGINAL'])
    .map((id) => MONSMECTA_LINEUP.find((l) => l.id === id)?.name || id)
    .join(', ')

  const aiSummary =
    aiGrade === 'HOT'
      ? `진성 도입 유력 거래처(${score}점). 샘플 요청 또는 구체적 임상 적응증 니즈가 확인되어 48시간 내 학술 브로슈어와 함께 1차 샘플 배송·원내 임상 테스트 제안이 최적입니다.`
      : aiGrade === 'WARM'
        ? `관심 형성 단계(${score}점). 기존 스멕타/흡착제 대비 입도(D90<=3μm) 및 1-DNJ·유기산 완충계 차별화 데이터 중심으로 학술 재접촉을 권장합니다.`
        : `장기 육성 거래처(${score}점). 무리한 영업보다 55일령 자견 단독 완치 증례 요약본을 문자로 가볍게 공유해 신뢰를 쌓는 전략이 유리합니다.`

  const aiFollowupSms = `[MONSMECTA 학술팀 안내]
안녕하세요, ${lead.clinicName} ${lead.directorName} 원장님.
오늘 진료로 바쁘신 와중에 귀한 시간 내어 상담해 주셔서 깊이 감사드립니다.

말씀 나누었던 ${lineNames} 관련 핵심 학술 요약을 간략히 정리해 드립니다.
• 초미세 나노 몬모릴로나이트(D90 <= 3μm, 비표면적 > 800m²/g): 체내 흡수율 0%로 간·신장 대사 부담 없이 유해균(살모넬라 99.998%·대장균 99.4%) 및 바이러스만 선택 포획
• DNG1000(1-DNJ) + 유기산 완충계(pH 4.5~5.5): 위산 구토 완충 및 산증 교정 동시 대응
${lead.sampleRequested ? '• 요청해 주신 원장님 전용 임상 샘플 패키지는 준비되는 대로 신속히 발송 후 송장 안내드리겠습니다.' : '• 원내 급성 장염·신부전 환축 케이스에 테스트해 보실 수 있도록 원장님 전용 임상 샘플을 보내드릴까요?'}

추가 임상 프로토콜이나 논문 자료가 필요하시면 언제든 편하게 답신 부탁드립니다. 감사합니다.`

  const aiProposalPitch = `1. 오프닝 공감: "${lead.directorName} 원장님, 기존 지사제나 일반 점토 제제는 투약 순응도나 위산 완충·전해질 산증 교정 측면에서 아쉬움이 있으셨을 겁니다."
2. 핵심 학술 근거 제시:
   - 고순도 나노 몬모릴로나이트(D90 <= 3μm, CEC >= 130mmol/100g, MIC 0.05%)로 유익균 사멸률 0%를 유지하면서 바이러스 캡시드·독소만 정전기적으로 포획합니다.
   - ${CLINICAL_HIGHLIGHT.title} 케이스처럼 응급 장염 환축에서도 단독 경구 투여로 48시간 내 경련 진정 및 7일 회복을 확인했습니다.
3. 라인업 확장 제안 (${lineNames}):
   - 급성 장염은 오리지널, 간독소·백신 역가 보강은 HEPAMAX, 만성 신장병(CKD)·요독증(CRP 48.3% 감소)은 RENAL DETOX로 '장-간-신장 축(Gut-Liver-Kidney Axis)' 처방 세트를 제안합니다.
4. 클로징(Next Action): "우선 원내 응급·입원 환축 3~5케이스에 적용해 보실 수 있도록 샘플 키트와 수의사 전용 급여 프로토콜 차트를 바로 전달드리겠습니다."`

  return { aiGrade, aiScore: score, aiSummary, aiFollowupSms, aiProposalPitch, source: 'rule-fallback' }
}

export async function analyzeClinicLeadWithGemini(lead) {
  const lineDetails = (lead.interestLines || ['ORIGINAL'])
    .map((id) => {
      const item = MONSMECTA_LINEUP.find((x) => x.id === id)
      return item ? `${item.name}: ${item.subtitle} (${item.metrics.join(' / ')})` : id
    })
    .join('\n')

  const systemPrompt = `당신은 동물병원 원장님 및 전문 수의사를 대상으로 전문 처방 솔루션 '몬스멕타(MONSMECTA)'를 제안하는 수의약리학 기반 B2B 학술 영업 전략 AI입니다.
반드시 아래 규칙을 준수하여 순수 JSON 객체만 출력하세요(마크다운 코드블록 금지):
1. 반드시 '몬모릴로나이트'로 정확히 표기하세요('몽모릴로나이트' 금지).
2. B2C 제품명(파보겔 등)을 절대 언급하지 마세요. 오직 '몬스멕타(MONSMECTA)' 3대 라인업(오리지널, HEPAMAX, RENAL DETOX)만 사용하세요.
3. 수의사 원장님께 보내는 문자는 극도로 정중하고, 과장 없이 특허·정량 학술 수치(D90<=3μm, 비표면적>800m²/g, MIC 0.05%, 유익균 사멸률 0%, pH 4.5~5.5, 1-DNJ, CRP 48.3% 감소 등)를 자연스럽게 녹여 작성하세요.
4. 반환 JSON 스키마:
{
  "aiGrade": "HOT" | "WARM" | "NURTURE",
  "aiScore": 0~100 사이 정수,
  "aiSummary": "진성 거래처 분류 사유 및 공략 포인트 (2~3문장, 250자 이내)",
  "aiFollowupSms": "수의사 원장님께 바로 발송할 수 있는 정중하고 학술적인 팔로업 문자 전문",
  "aiProposalPitch": "다음 방문/전화 미팅 시 영업·학술 담당자가 활용할 3단계 맞춤 제안 스크립트"
}`

  const userPrompt = `[동물병원 현장 상담 데이터]
- 병원명: ${lead.clinicName}
- 원장님 성함: ${lead.directorName}
- 지역: ${lead.region || '미입력'}
- 주력 진료: ${lead.specialty}
- 관심 라인업: ${(lead.interestLines || []).join(', ')}
- 샘플 요청 여부: ${lead.sampleRequested ? '요청함' : '미요청'}
- 현장 상담 메모: ${lead.consultMemo}

[참고 학술 스펙]
${lineDetails}
[임상 증례] ${CLINICAL_HIGHLIGHT.title}: ${CLINICAL_HIGHLIGHT.summary}`

  if (!GEMINI_API_KEY) {
    return buildRuleBasedFallback(lead)
  }

  for (const model of MODEL_CANDIDATES) {
    try {
      const resp = await fetch(
        `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent?key=${GEMINI_API_KEY}`,
        {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            systemInstruction: { parts: [{ text: systemPrompt }] },
            contents: [{ role: 'user', parts: [{ text: userPrompt }] }],
            generationConfig: {
              temperature: 0.45,
              maxOutputTokens: 1600,
              responseMimeType: 'application/json',
            },
          }),
        }
      )
      if (!resp.ok) continue
      const data = await resp.json()
      const rawText = data?.candidates?.[0]?.content?.parts?.map((p) => p.text).join('').trim()
      if (!rawText) continue
      const cleaned = rawText.replace(/^```json\s*/i, '').replace(/```$/i, '').trim()
      const parsed = JSON.parse(cleaned)
      const grade = ['HOT', 'WARM', 'NURTURE'].includes(parsed.aiGrade) ? parsed.aiGrade : 'WARM'
      const score = Math.max(0, Math.min(100, Math.round(Number(parsed.aiScore) || 70)))
      return {
        aiGrade: grade,
        aiScore: score,
        aiSummary: String(parsed.aiSummary || '').slice(0, 950),
        aiFollowupSms: String(parsed.aiFollowupSms || '').slice(0, 1950),
        aiProposalPitch: String(parsed.aiProposalPitch || '').slice(0, 2900),
        source: model,
      }
    } catch {
      // try next candidate
    }
  }

  return buildRuleBasedFallback(lead)
}
