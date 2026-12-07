import { useState, useEffect, useMemo } from 'react'
import { Building2, Search, Check, FlaskConical, Save } from 'lucide-react'
import { MONSMECTA_LINEUP, SPECIALTY_OPTIONS } from '../data/academicSpecs'

export default function LeadFormTab({ onCreateLead, busy }) {
  const [clinicIndex, setClinicIndex] = useState([])
  const [searchTerm, setSearchTerm] = useState('')
  const [clinicName, setClinicName] = useState('')
  const [directorName, setDirectorName] = useState('')
  const [phone, setPhone] = useState('')
  const [region, setRegion] = useState('')
  const [specialty, setSpecialty] = useState('small_animal')
  const [interestLines, setInterestLines] = useState(['ORIGINAL'])
  const [sampleRequested, setSampleRequested] = useState(true)
  const [consultMemo, setConsultMemo] = useState('')
  const [autoAnalyze, setAutoAnalyze] = useState(true)

  useEffect(() => {
    fetch('/clinics-index.json')
      .then((r) => (r.ok ? r.json() : []))
      .then((data) => setClinicIndex(Array.isArray(data) ? data : []))
      .catch(() => setClinicIndex([]))
  }, [])

  const matches = useMemo(() => {
    const q = searchTerm.trim()
    if (q.length < 2) return []
    return clinicIndex.filter((c) => c[0].includes(q) || c[1].includes(q)).slice(0, 6)
  }, [searchTerm, clinicIndex])

  const pickClinic = (row) => {
    setClinicName(row[0])
    setRegion(row[1])
    setPhone(row[2] || '')
    setSearchTerm('')
  }

  const toggleLine = (id) => {
    setInterestLines((prev) => {
      if (prev.includes(id)) {
        return prev.length === 1 ? prev : prev.filter((x) => x !== id)
      }
      return [...prev, id]
    })
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!clinicName.trim() || !directorName.trim() || !consultMemo.trim()) return
    const ok = await onCreateLead({
      clinicName: clinicName.trim(),
      directorName: directorName.trim(),
      phone: phone.trim(),
      region: region.trim(),
      specialty,
      interestLines,
      sampleRequested,
      consultMemo: consultMemo.trim(),
      autoAnalyze,
    })
    if (ok) {
      setClinicName('')
      setDirectorName('')
      setPhone('')
      setRegion('')
      setConsultMemo('')
      setInterestLines(['ORIGINAL'])
    }
  }

  return (
    <div className="space-y-4 pb-6">
      {/* 전국 5,545개 동물병원 DB 빠른 자동완성 */}
      <section className="med-card rounded-3xl p-4">
        <div className="flex items-center gap-2 text-xs font-bold text-sky-300">
          <Search className="h-4 w-4" /> 전국 5,545개 동물병원 DB 빠른 검색
        </div>
        <input
          type="text"
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          placeholder="병원명 또는 지역명 입력 (예: 사랑동물병원, 강남, 강릉)"
          className="mt-2.5 w-full rounded-xl border border-sky-400/25 bg-[#0A192F] px-3.5 py-2.5 text-sm text-white outline-none placeholder:text-slate-500 focus:border-sky-400"
        />
        {matches.length > 0 && (
          <ul className="mt-2 divide-y divide-slate-800 overflow-hidden rounded-xl border border-sky-400/20 bg-[#0D213D]">
            {matches.map((row, idx) => (
              <li key={`${row[0]}-${idx}`}>
                <button
                  type="button"
                  onClick={() => pickClinic(row)}
                  className="flex w-full items-center justify-between px-3.5 py-2.5 text-left text-xs transition hover:bg-sky-500/15"
                >
                  <div>
                    <div className="font-bold text-white">{row[0]}</div>
                    <div className="text-[11px] text-slate-400">{row[1]}</div>
                  </div>
                  <span className="font-mono text-[11px] text-sky-300">{row[2] || '번호 미등록'}</span>
                </button>
              </li>
            ))}
          </ul>
        )}
      </section>

      {/* 현장 상담 리드 등록 폼 */}
      <form onSubmit={handleSubmit} className="med-card space-y-3.5 rounded-3xl p-4">
        <div className="flex items-center gap-2">
          <Building2 className="h-4 w-4 text-sky-400" />
          <h2 className="text-sm font-extrabold text-white">동물병원 현장 상담 등록</h2>
        </div>

        <div className="grid grid-cols-2 gap-2.5">
          <label className="block">
            <span className="text-[11px] font-semibold text-slate-400">동물병원명 *</span>
            <input
              type="text"
              value={clinicName}
              onChange={(e) => setClinicName(e.target.value)}
              maxLength={90}
              required
              placeholder="예: 하남 사랑동물병원"
              className="mt-1 w-full rounded-xl border border-slate-700 bg-[#0A192F] px-3 py-2.5 text-sm text-white outline-none focus:border-sky-400"
            />
          </label>
          <label className="block">
            <span className="text-[11px] font-semibold text-slate-400">원장님 / 수의사 성함 *</span>
            <input
              type="text"
              value={directorName}
              onChange={(e) => setDirectorName(e.target.value)}
              maxLength={50}
              required
              placeholder="예: 김동준"
              className="mt-1 w-full rounded-xl border border-slate-700 bg-[#0A192F] px-3 py-2.5 text-sm text-white outline-none focus:border-sky-400"
            />
          </label>
        </div>

        <div className="grid grid-cols-2 gap-2.5">
          <label className="block">
            <span className="text-[11px] font-semibold text-slate-400">지역</span>
            <input
              type="text"
              value={region}
              onChange={(e) => setRegion(e.target.value)}
              maxLength={55}
              placeholder="예: 경기 하남시"
              className="mt-1 w-full rounded-xl border border-slate-700 bg-[#0A192F] px-3 py-2.5 text-xs text-white outline-none focus:border-sky-400"
            />
          </label>
          <label className="block">
            <span className="text-[11px] font-semibold text-slate-400">연락처</span>
            <input
              type="text"
              value={phone}
              onChange={(e) => setPhone(e.target.value)}
              maxLength={25}
              placeholder="02-000-0000 / 010-..."
              className="mt-1 w-full rounded-xl border border-slate-700 bg-[#0A192F] px-3 py-2.5 text-xs text-white outline-none focus:border-sky-400"
            />
          </label>
        </div>

        {/* 주력 진료 축종 */}
        <div>
          <span className="text-[11px] font-semibold text-slate-400">주력 진료 분야</span>
          <div className="mt-1.5 flex flex-wrap gap-1.5">
            {SPECIALTY_OPTIONS.map((opt) => (
              <button
                key={opt.id}
                type="button"
                onClick={() => setSpecialty(opt.id)}
                className={`rounded-xl px-2.5 py-1.5 text-[11px] font-bold transition ${
                  specialty === opt.id
                    ? 'bg-sky-500 text-slate-950'
                    : 'border border-slate-700 bg-[#0A192F] text-slate-300'
                }`}
              >
                {opt.label}
              </button>
            ))}
          </div>
        </div>

        {/* 관심 처방 라인업 */}
        <div>
          <span className="text-[11px] font-semibold text-slate-400">관심 MONSMECTA 처방 라인업 (복수 선택)</span>
          <div className="mt-1.5 grid grid-cols-3 gap-1.5">
            {MONSMECTA_LINEUP.map((line) => {
              const selected = interestLines.includes(line.id)
              return (
                <button
                  key={line.id}
                  type="button"
                  onClick={() => toggleLine(line.id)}
                  className={`flex items-center justify-center gap-1 rounded-xl border px-2 py-2 text-[11px] font-bold transition ${
                    selected
                      ? 'border-sky-400 bg-sky-500/20 text-sky-200'
                      : 'border-slate-700 bg-[#0A192F] text-slate-400'
                  }`}
                >
                  {selected && <Check className="h-3 w-3 text-sky-400" />}
                  {line.id === 'ORIGINAL' ? '오리지널' : line.id === 'HEPAMAX' ? 'HEPAMAX' : 'RENAL DETOX'}
                </button>
              )
            })}
          </div>
        </div>

        {/* 샘플 요청 토글 */}
        <div className="flex items-center justify-between rounded-2xl border border-slate-700/80 bg-[#0A192F] px-3.5 py-3">
          <div className="flex items-center gap-2">
            <FlaskConical className="h-4 w-4 text-sky-400" />
            <div>
              <div className="text-xs font-bold text-white">임상 테스트 샘플 요청 여부</div>
              <div className="text-[10px] text-slate-400">수의사·동물병원 전문가 전용 임상 샘플</div>
            </div>
          </div>
          <button
            type="button"
            onClick={() => setSampleRequested((v) => !v)}
            className={`rounded-full px-3 py-1 text-xs font-extrabold transition ${
              sampleRequested ? 'bg-sky-500 text-slate-950' : 'bg-slate-700 text-slate-300'
            }`}
          >
            {sampleRequested ? '요청함' : '미요청'}
          </button>
        </div>

        {/* 현장 상담 메모 */}
        <label className="block">
          <span className="text-[11px] font-semibold text-slate-400">현장 상담 메모 (AI 진성 분류 핵심 입력) *</span>
          <textarea
            rows={4}
            value={consultMemo}
            onChange={(e) => setConsultMemo(e.target.value)}
            maxLength={2800}
            required
            placeholder="예) 기존 스멕타 현탁액 투여 시 자견 거부감이 크다고 하심. 파보·급성 구토 케이스 및 노령견 만성 신부전(CKD) 환축이 많아 RENAL DETOX와 오리지널 임상 샘플 1세트 요청하심."
            className="mt-1 w-full resize-none rounded-xl border border-slate-700 bg-[#0A192F] p-3 text-sm text-white outline-none placeholder:text-slate-500 focus:border-sky-400"
          />
        </label>

        <label className="flex items-center gap-2 text-xs text-sky-200">
          <input
            type="checkbox"
            checked={autoAnalyze}
            onChange={(e) => setAutoAnalyze(e.target.checked)}
            className="h-4 w-4 rounded accent-sky-400"
          />
          등록 즉시 제미나이 AI로 진성 거래처 분류 및 원장님 맞춤 문자 자동 생성
        </label>

        <button
          type="submit"
          disabled={busy || !clinicName.trim() || !directorName.trim() || !consultMemo.trim()}
          className="flex w-full items-center justify-center gap-2 rounded-2xl bg-gradient-to-r from-sky-500 to-blue-600 py-3.5 text-sm font-extrabold text-white shadow-lg shadow-sky-900/40 transition active:scale-[0.99] disabled:opacity-50"
        >
          <Save className="h-4 w-4" />
          {busy ? 'Firebase DB 저장 & AI 분석 중...' : '동물병원 리드 실시간 저장'}
        </button>
      </form>
    </div>
  )
}
