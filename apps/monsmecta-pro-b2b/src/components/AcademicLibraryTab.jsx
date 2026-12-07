import { Microscope, Award, CheckCircle2 } from 'lucide-react'
import { MONSMECTA_LINEUP, CLINICAL_HIGHLIGHT } from '../data/academicSpecs'

export default function AcademicLibraryTab() {
  return (
    <div className="space-y-4 pb-6">
      <section className="rounded-3xl bg-gradient-to-br from-[#0F2747] to-[#0B1C36] border border-sky-400/30 p-5">
        <span className="inline-flex items-center gap-1 rounded-full bg-sky-500/20 px-2.5 py-0.5 text-[11px] font-extrabold text-sky-300">
          <Microscope className="h-3.5 w-3.5" /> GUT-LIVER-KIDNEY AXIS 3중 처방
        </span>
        <h2 className="mt-2 text-lg font-black text-white">MONSMECTA 수의학 학술 브리프</h2>
        <p className="mt-1 text-xs leading-relaxed text-slate-300">
          동물병원 원장님 디테일링 현장에서 즉시 인용할 수 있는 특허 출원 정량 스펙 및 임상 근거 요약본입니다.
        </p>
      </section>

      {MONSMECTA_LINEUP.map((line) => (
        <article key={line.id} className="med-card rounded-3xl p-4">
          <div className="flex items-center justify-between">
            <h3 className="text-base font-extrabold text-white">{line.name}</h3>
            <span className="rounded-full bg-sky-500/15 px-2.5 py-0.5 text-[10px] font-bold text-sky-300">
              {line.tag}
            </span>
          </div>
          <p className="mt-1 text-xs font-medium text-sky-200/90">{line.subtitle}</p>
          <ul className="mt-3 space-y-1.5">
            {line.metrics.map((m) => (
              <li key={m} className="flex items-start gap-2 text-xs text-slate-300">
                <CheckCircle2 className="mt-0.5 h-3.5 w-3.5 shrink-0 text-sky-400" />
                <span>{m}</span>
              </li>
            ))}
          </ul>
          <div className="mt-3 rounded-xl bg-[#081224] px-3 py-2 text-[11px] text-slate-400">
            <span className="font-bold text-sky-300">주요 적응증: </span>
            {line.indications}
          </div>
        </article>
      ))}

      <section className="med-card rounded-3xl border-emerald-400/25 p-4">
        <div className="flex items-center gap-2 text-xs font-extrabold text-emerald-300">
          <Award className="h-4 w-4" /> 핵심 응급 임상 증례 (수의사 디테일링 인용)
        </div>
        <h3 className="mt-2 text-sm font-bold text-white">{CLINICAL_HIGHLIGHT.title}</h3>
        <p className="mt-1.5 text-xs leading-relaxed text-slate-300">{CLINICAL_HIGHLIGHT.summary}</p>
      </section>
    </div>
  )
}
