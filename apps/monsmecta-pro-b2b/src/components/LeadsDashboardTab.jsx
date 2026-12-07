import { useState } from 'react'
import {
  Sparkles,
  Copy,
  Check,
  Flame,
  TrendingUp,
  Clock,
  FlaskConical,
  Phone,
  ChevronRight,
  ArrowLeft,
  Trash2,
} from 'lucide-react'
import { LEAD_STATUS_OPTIONS, SPECIALTY_OPTIONS } from '../data/academicSpecs'

const GRADE_STYLE = {
  HOT: { label: 'HOT 진성 유력', bg: 'bg-rose-500/20 text-rose-300 border-rose-500/40', icon: Flame },
  WARM: { label: 'WARM 관심', bg: 'bg-amber-500/20 text-amber-300 border-amber-500/40', icon: TrendingUp },
  NURTURE: { label: 'NURTURE 육성', bg: 'bg-sky-500/20 text-sky-300 border-sky-500/40', icon: Clock },
  UNANALYZED: { label: 'AI 분석 대기', bg: 'bg-slate-700/60 text-slate-300 border-slate-600', icon: Sparkles },
}

export default function LeadsDashboardTab({
  leads,
  selectedLead,
  onSelectLead,
  onAnalyzeLead,
  onUpdateStatus,
  onDeleteLead,
  analyzingId,
}) {
  const [gradeFilter, setGradeFilter] = useState('ALL')
  const [copiedKey, setCopiedKey] = useState('')

  const stats = {
    total: leads.length,
    hot: leads.filter((l) => l.aiGrade === 'HOT').length,
    samples: leads.filter((l) => l.sampleRequested).length,
    adopted: leads.filter((l) => l.status === 'adopted').length,
  }

  const filtered =
    gradeFilter === 'ALL' ? leads : leads.filter((l) => l.aiGrade === gradeFilter)

  const copyText = async (key, text) => {
    try {
      await navigator.clipboard.writeText(text)
      setCopiedKey(key)
      setTimeout(() => setCopiedKey(''), 2000)
    } catch {
      // ignore
    }
  }

  // 상세 뷰 (특정 원장님 선택 시 AI 분류·팔로업 문자·제안 멘트)
  if (selectedLead) {
    const g = GRADE_STYLE[selectedLead.aiGrade] || GRADE_STYLE.UNANALYZED
    const isAnalyzing = analyzingId === selectedLead.id
    const specialtyLabel =
      SPECIALTY_OPTIONS.find((s) => s.id === selectedLead.specialty)?.label || selectedLead.specialty

    return (
      <div className="space-y-4 pb-6">
        <button
          type="button"
          onClick={() => onSelectLead(null)}
          className="inline-flex items-center gap-1.5 text-xs font-bold text-sky-300 hover:text-sky-200"
        >
          <ArrowLeft className="h-4 w-4" /> 동물병원 리스트로 돌아가기
        </button>

        {/* 병원 헤더 카드 */}
        <section className="med-card rounded-3xl p-4">
          <div className="flex items-start justify-between gap-2">
            <div>
              <span className={`inline-flex items-center gap-1 rounded-full border px-2.5 py-0.5 text-[11px] font-extrabold ${g.bg}`}>
                <g.icon className="h-3 w-3" /> {g.label} {selectedLead.aiScore > 0 ? `(${selectedLead.aiScore}점)` : ''}
              </span>
              <h2 className="mt-2 text-lg font-black text-white">{selectedLead.clinicName}</h2>
              <p className="text-xs text-slate-300">
                {selectedLead.directorName} 원장님 · {specialtyLabel} {selectedLead.region ? `· ${selectedLead.region}` : ''}
              </p>
            </div>
            <button
              type="button"
              onClick={() => onDeleteLead(selectedLead.id)}
              className="rounded-xl border border-slate-700 p-2 text-slate-400 hover:border-rose-500/40 hover:text-rose-400"
              title="리드 삭제"
            >
              <Trash2 className="h-4 w-4" />
            </button>
          </div>

          <div className="mt-3 flex flex-wrap items-center gap-2 text-[11px]">
            {selectedLead.phone && (
              <a
                href={`tel:${selectedLead.phone}`}
                className="inline-flex items-center gap-1 rounded-lg bg-sky-500/15 px-2.5 py-1 font-semibold text-sky-300"
              >
                <Phone className="h-3 w-3" /> {selectedLead.phone}
              </a>
            )}
            <span className="inline-flex items-center gap-1 rounded-lg bg-slate-800 px-2.5 py-1 font-semibold text-slate-300">
              <FlaskConical className="h-3 w-3 text-sky-400" />
              샘플: {selectedLead.sampleRequested ? '요청됨' : '미요청'}
            </span>
            {(selectedLead.interestLines || []).map((line) => (
              <span key={line} className="rounded-lg bg-blue-500/20 px-2 py-1 font-bold text-blue-200">
                {line}
              </span>
            ))}
          </div>

          {/* 영업 단계 변경 */}
          <div className="mt-3.5 border-t border-slate-800 pt-3">
            <div className="text-[11px] font-semibold text-slate-400">진행 상태</div>
            <div className="mt-1.5 flex flex-wrap gap-1.5">
              {LEAD_STATUS_OPTIONS.map((st) => (
                <button
                  key={st.id}
                  type="button"
                  onClick={() => onUpdateStatus(selectedLead, st.id)}
                  className={`rounded-lg px-2.5 py-1 text-[11px] font-bold transition ${
                    selectedLead.status === st.id
                      ? 'bg-sky-500 text-slate-950'
                      : 'bg-slate-800 text-slate-300 hover:bg-slate-700'
                  }`}
                >
                  {st.label}
                </button>
              ))}
            </div>
          </div>

          {/* 현장 상담 메모 */}
          <div className="mt-3.5 rounded-2xl bg-[#081224] p-3 text-xs leading-relaxed text-slate-300">
            <div className="mb-1 text-[10px] font-bold uppercase tracking-wider text-sky-400">
              현장 상담 메모
            </div>
            {selectedLead.consultMemo}
          </div>

          {/* 제미나이 AI 재분석 버튼 */}
          <button
            type="button"
            disabled={isAnalyzing}
            onClick={() => onAnalyzeLead(selectedLead)}
            className="mt-3.5 flex w-full items-center justify-center gap-2 rounded-2xl bg-gradient-to-r from-sky-500 to-indigo-600 py-3 text-xs font-extrabold text-white shadow-md transition active:scale-[0.99] disabled:opacity-60"
          >
            <Sparkles className="h-4 w-4" />
            {isAnalyzing
              ? '제미나이 AI가 진성도 분석 및 학술 팔로업 멘트 작성 중...'
              : selectedLead.aiFollowupSms
                ? '제미나이 AI 분석 & 맞춤 팔로업 멘트 새로고침'
                : '제미나이 AI 진성 분류 & 맞춤 팔로업 즉시 생성'}
          </button>
        </section>

        {/* AI 분석 요약 */}
        {selectedLead.aiSummary && (
          <section className="med-card rounded-3xl border-sky-400/30 p-4">
            <div className="text-xs font-extrabold text-sky-300">AI 진성 거래처 분석 리포트</div>
            <p className="mt-2 text-xs leading-relaxed text-slate-200">{selectedLead.aiSummary}</p>
          </section>
        )}

        {/* 원장님 맞춤 학술 팔로업 문자 */}
        {selectedLead.aiFollowupSms && (
          <section className="med-card rounded-3xl p-4">
            <div className="flex items-center justify-between">
              <div className="text-xs font-extrabold text-white">원장님 발송용 학술 팔로업 문자</div>
              <button
                type="button"
                onClick={() => copyText('sms', selectedLead.aiFollowupSms)}
                className="inline-flex items-center gap-1 rounded-xl bg-sky-500/20 px-2.5 py-1 text-[11px] font-bold text-sky-200"
              >
                {copiedKey === 'sms' ? <Check className="h-3.5 w-3.5 text-emerald-400" /> : <Copy className="h-3.5 w-3.5" />}
                {copiedKey === 'sms' ? '복사 완료' : '문자 복사'}
              </button>
            </div>
            <div className="mt-2.5 whitespace-pre-wrap rounded-2xl bg-[#081224] p-3.5 text-xs leading-relaxed text-slate-200">
              {selectedLead.aiFollowupSms}
            </div>
          </section>
        )}

        {/* 방문/콜 제안 스크립트 */}
        {selectedLead.aiProposalPitch && (
          <section className="med-card rounded-3xl p-4">
            <div className="flex items-center justify-between">
              <div className="text-xs font-extrabold text-white">학술 디테일링 제안 멘트 (미팅/콜)</div>
              <button
                type="button"
                onClick={() => copyText('pitch', selectedLead.aiProposalPitch)}
                className="inline-flex items-center gap-1 rounded-xl bg-sky-500/20 px-2.5 py-1 text-[11px] font-bold text-sky-200"
              >
                {copiedKey === 'pitch' ? <Check className="h-3.5 w-3.5 text-emerald-400" /> : <Copy className="h-3.5 w-3.5" />}
                {copiedKey === 'pitch' ? '복사 완료' : '멘트 복사'}
              </button>
            </div>
            <div className="mt-2.5 whitespace-pre-wrap rounded-2xl bg-[#081224] p-3.5 text-xs leading-relaxed text-slate-300">
              {selectedLead.aiProposalPitch}
            </div>
          </section>
        )}
      </div>
    )
  }

  // 메인 대시보드 리스트 뷰
  return (
    <div className="space-y-4 pb-6">
      {/* KPI 메디컬 대시보드 카드 */}
      <section className="grid grid-cols-4 gap-2">
        {[
          { label: '등록 병원', value: stats.total, accent: 'text-white' },
          { label: 'HOT 진성', value: stats.hot, accent: 'text-rose-400' },
          { label: '샘플 요청', value: stats.samples, accent: 'text-sky-400' },
          { label: '도입 확정', value: stats.adopted, accent: 'text-emerald-400' },
        ].map((kpi) => (
          <div key={kpi.label} className="med-card rounded-2xl p-3 text-center">
            <div className={`text-xl font-black ${kpi.accent}`}>{kpi.value}</div>
            <div className="mt-0.5 text-[10px] font-semibold text-slate-400">{kpi.label}</div>
          </div>
        ))}
      </section>

      {/* 등급 필터 칩 */}
      <div className="flex gap-1.5 overflow-x-auto pb-1">
        {[
          { id: 'ALL', label: `전체 (${leads.length})` },
          { id: 'HOT', label: `HOT 진성 (${stats.hot})` },
          { id: 'WARM', label: 'WARM 관심' },
          { id: 'NURTURE', label: 'NURTURE 육성' },
        ].map((f) => (
          <button
            key={f.id}
            type="button"
            onClick={() => setGradeFilter(f.id)}
            className={`shrink-0 rounded-full px-3 py-1.5 text-[11px] font-bold transition ${
              gradeFilter === f.id
                ? 'bg-sky-500 text-slate-950'
                : 'border border-slate-700 bg-[#0D1C34] text-slate-300'
            }`}
          >
            {f.label}
          </button>
        ))}
      </div>

      {/* 동물병원 리스트 */}
      {filtered.length === 0 ? (
        <div className="med-card rounded-3xl p-8 text-center">
          <p className="text-sm font-bold text-slate-200">등록된 동물병원 리드가 없습니다.</p>
          <p className="mt-1 text-xs text-slate-400">
            하단 [리드 등록] 탭에서 전국 5,545개 병원 DB를 검색해 첫 현장 상담을 등록해 보세요.
          </p>
        </div>
      ) : (
        <div className="space-y-2.5">
          {filtered.map((lead) => {
            const g = GRADE_STYLE[lead.aiGrade] || GRADE_STYLE.UNANALYZED
            return (
              <button
                key={lead.id}
                type="button"
                onClick={() => onSelectLead(lead)}
                className="med-card block w-full rounded-3xl p-4 text-left transition hover:border-sky-400/50 active:scale-[0.99]"
              >
                <div className="flex items-start justify-between gap-2">
                  <div>
                    <div className="flex items-center gap-1.5">
                      <span className={`inline-flex items-center gap-1 rounded-full border px-2 py-0.5 text-[10px] font-extrabold ${g.bg}`}>
                        {g.label} {lead.aiScore > 0 ? `${lead.aiScore}점` : ''}
                      </span>
                      {lead.sampleRequested && (
                        <span className="rounded-full bg-sky-500/20 px-2 py-0.5 text-[10px] font-bold text-sky-300">
                          샘플요청
                        </span>
                      )}
                    </div>
                    <h3 className="mt-1.5 text-base font-extrabold text-white">{lead.clinicName}</h3>
                    <div className="text-xs text-slate-400">
                      {lead.directorName} 원장님 {lead.region ? `· ${lead.region}` : ''}
                    </div>
                  </div>
                  <ChevronRight className="mt-1 h-5 w-5 shrink-0 text-slate-500" />
                </div>
                <p className="mt-2 line-clamp-2 text-xs text-slate-300">{lead.consultMemo}</p>
              </button>
            )
          })}
        </div>
      )}
    </div>
  )
}
