import { useEffect, useState } from 'react'
import {
  onAuthStateChanged,
  signInWithPopup,
  signInAnonymously,
  signOut,
} from 'firebase/auth'
import {
  doc,
  getDoc,
  setDoc,
  addDoc,
  updateDoc,
  deleteDoc,
  collection,
  query,
  where,
  orderBy,
  onSnapshot,
  serverTimestamp,
} from 'firebase/firestore'
import {
  LayoutDashboard,
  PlusCircle,
  BookOpen,
  LogOut,
  ShieldCheck,
  Sparkles,
  Stethoscope,
} from 'lucide-react'
import { auth, db, googleProvider } from './firebase'
import { analyzeClinicLeadWithGemini } from './services/geminiSales'
import LeadsDashboardTab from './components/LeadsDashboardTab'
import LeadFormTab from './components/LeadFormTab'
import AcademicLibraryTab from './components/AcademicLibraryTab'

export default function App() {
  const [user, setUser] = useState(null)
  const [authReady, setAuthReady] = useState(false)
  const [repProfile, setRepProfile] = useState(null)
  const [leads, setLeads] = useState([])
  const [selectedLeadId, setSelectedLeadId] = useState(null)
  const [activeTab, setActiveTab] = useState('dashboard')
  const [busy, setBusy] = useState(false)
  const [analyzingId, setAnalyzingId] = useState(null)
  const [toast, setToast] = useState('')
  const [authError, setAuthError] = useState('')

  const showToast = (msg) => {
    setToast(msg)
    setTimeout(() => setToast(''), 3400)
  }

  useEffect(() => {
    const unsub = onAuthStateChanged(auth, async (fbUser) => {
      setUser(fbUser)
      if (fbUser) {
        const repRef = doc(db, 'reps', fbUser.uid)
        const snap = await getDoc(repRef)
        if (!snap.exists()) {
          await setDoc(repRef, {
            uid: fbUser.uid,
            displayName: (fbUser.displayName || 'MONSMECTA 학술담당자').slice(0, 60),
            email: fbUser.email || '',
            role: 'rep',
            territory: '전국',
            createdAt: serverTimestamp(),
            updatedAt: serverTimestamp(),
          })
        }
      } else {
        setRepProfile(null)
        setLeads([])
        setSelectedLeadId(null)
      }
      setAuthReady(true)
    })
    return () => unsub()
  }, [])

  useEffect(() => {
    if (!user) return
    const unsubRep = onSnapshot(doc(db, 'reps', user.uid), (snap) => {
      if (snap.exists()) setRepProfile(snap.data())
    })

    const leadsQuery = query(
      collection(db, 'clinic_leads'),
      where('ownerUid', '==', user.uid),
      orderBy('updatedAt', 'desc')
    )
    const unsubLeads = onSnapshot(leadsQuery, (snap) => {
      setLeads(snap.docs.map((d) => ({ id: d.id, ...d.data() })))
    })

    return () => {
      unsubRep()
      unsubLeads()
    }
  }, [user])

  const selectedLead = leads.find((l) => l.id === selectedLeadId) || null

  const handleGoogleLogin = async () => {
    setAuthError('')
    try {
      await signInWithPopup(auth, googleProvider)
    } catch (err) {
      setAuthError(`구글 로그인 실패: ${err.message}`)
    }
  }

  const handleDemoLogin = async () => {
    setAuthError('')
    try {
      await signInAnonymously(auth)
      showToast('학술 영업 체험 계정으로 로그인되었습니다.')
    } catch (err) {
      setAuthError(`로그인 오류: ${err.message}`)
    }
  }

  const handleCreateLead = async ({ autoAnalyze, ...form }) => {
    if (!user) return false
    setBusy(true)
    try {
      let aiFields = {
        aiGrade: 'UNANALYZED',
        aiScore: 0,
        aiSummary: '',
        aiFollowupSms: '',
        aiProposalPitch: '',
      }
      if (autoAnalyze) {
        const res = await analyzeClinicLeadWithGemini(form)
        aiFields = {
          aiGrade: res.aiGrade,
          aiScore: res.aiScore,
          aiSummary: res.aiSummary,
          aiFollowupSms: res.aiFollowupSms,
          aiProposalPitch: res.aiProposalPitch,
        }
      }

      const docRef = await addDoc(collection(db, 'clinic_leads'), {
        ownerUid: user.uid,
        ownerName: (repProfile?.displayName || user.displayName || '학술담당자').slice(0, 60),
        clinicName: form.clinicName,
        directorName: form.directorName,
        phone: form.phone || '',
        region: form.region || '',
        specialty: form.specialty,
        interestLines: form.interestLines,
        sampleRequested: Boolean(form.sampleRequested),
        sampleStatus: form.sampleRequested ? 'requested' : 'none',
        consultMemo: form.consultMemo,
        ...aiFields,
        status: 'new',
        createdAt: serverTimestamp(),
        updatedAt: serverTimestamp(),
      })

      setSelectedLeadId(docRef.id)
      setActiveTab('dashboard')
      showToast(
        autoAnalyze
          ? `✅ 저장 완료! AI 분류: ${aiFields.aiGrade} (${aiFields.aiScore}점)`
          : '✅ 동물병원 리드가 Firebase DB에 실시간 저장되었습니다.'
      )
      return true
    } catch (err) {
      showToast(`저장 오류: ${err.message}`)
      return false
    } finally {
      setBusy(false)
    }
  }

  const handleAnalyzeLead = async (lead) => {
    setAnalyzingId(lead.id)
    try {
      const res = await analyzeClinicLeadWithGemini(lead)
      await updateDoc(doc(db, 'clinic_leads', lead.id), {
        aiGrade: res.aiGrade,
        aiScore: res.aiScore,
        aiSummary: res.aiSummary,
        aiFollowupSms: res.aiFollowupSms,
        aiProposalPitch: res.aiProposalPitch,
        updatedAt: serverTimestamp(),
      })
      showToast(`🎯 AI 분석 완료: ${res.aiGrade} (${res.aiScore}점) 맞춤 팔로업 생성됨`)
    } catch (err) {
      showToast(`AI 분석 오류: ${err.message}`)
    } finally {
      setAnalyzingId(null)
    }
  }

  const handleUpdateStatus = async (lead, nextStatus) => {
    try {
      await updateDoc(doc(db, 'clinic_leads', lead.id), {
        status: nextStatus,
        sampleStatus: nextStatus === 'sample_sent' ? 'shipped' : lead.sampleStatus,
        updatedAt: serverTimestamp(),
      })
      showToast('진행 상태가 업데이트되었습니다.')
    } catch (err) {
      showToast(`상태 변경 오류: ${err.message}`)
    }
  }

  const handleDeleteLead = async (leadId) => {
    try {
      await deleteDoc(doc(db, 'clinic_leads', leadId))
      setSelectedLeadId(null)
      showToast('리드가 삭제되었습니다.')
    } catch (err) {
      showToast(`삭제 오류: ${err.message}`)
    }
  }

  if (!authReady) {
    return (
      <div className="flex min-h-screen items-center justify-center bg-[#081224]">
        <div className="text-center">
          <div className="mx-auto h-10 w-10 animate-spin rounded-full border-4 border-sky-900 border-t-sky-400" />
          <p className="mt-3 text-xs font-semibold text-sky-300">MONSMECTA Pro 로딩 중...</p>
        </div>
      </div>
    )
  }

  if (!user) {
    return (
      <div className="mx-auto flex min-h-screen max-w-md flex-col justify-between bg-gradient-to-b from-[#0A192F] via-[#081224] to-[#050C18] px-6 py-10">
        <div>
          <span className="inline-flex items-center gap-1.5 rounded-full border border-sky-400/30 bg-sky-500/15 px-3 py-1 text-[11px] font-extrabold tracking-wide text-sky-300">
            <ShieldCheck className="h-3.5 w-3.5" /> VETERINARY B2B PARTNERS
          </span>
          <h1 className="mt-5 text-3xl font-black tracking-tight text-white">
            MONSMECTA <span className="text-sky-400">PRO</span>
          </h1>
          <p className="mt-2 text-sm leading-relaxed text-slate-300">
            동물병원 원장님·수의사 전용 MONSMECTA 학술 영업 파트너스 대시보드.
            전국 5,545개 병원 DB 검색, 실시간 상담 리드 기록, 제미나이 AI 진성 거래처 분류 및 원장님 맞춤 학술 팔로업 문자를 즉시 생성합니다.
          </p>

          <div className="mt-8 space-y-3">
            {[
              { icon: LayoutDashboard, title: '실시간 병원 CRM & 샘플 추적', desc: 'Firebase Firestore 기반 영구 저장·진성도 등급 관리' },
              { icon: Sparkles, title: '제미나이 AI 진성 분류 & 팔로업 문자', desc: '초미세 몬모릴로나이트·1-DNJ·CRP 학술 근거 자동 반영' },
              { icon: BookOpen, title: 'Gut-Liver-Kidney 3대 처방 브리프', desc: '오리지널 · HEPAMAX · RENAL DETOX 정량 데이터 즉시 조회' },
            ].map((item) => (
              <div key={item.title} className="med-card flex items-center gap-3.5 rounded-2xl p-4">
                <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-2xl bg-sky-500/15 text-sky-400">
                  <item.icon className="h-5 w-5" />
                </div>
                <div>
                  <div className="text-sm font-bold text-white">{item.title}</div>
                  <div className="text-xs text-slate-400">{item.desc}</div>
                </div>
              </div>
            ))}
          </div>
        </div>

        <div className="mt-8 space-y-2.5">
          {authError && (
            <div className="rounded-xl border border-rose-500/40 bg-rose-500/15 px-3 py-2 text-xs text-rose-200">
              {authError}
            </div>
          )}
          <button
            type="button"
            onClick={handleGoogleLogin}
            className="flex w-full items-center justify-center gap-2 rounded-2xl bg-gradient-to-r from-sky-500 to-blue-600 py-4 text-sm font-extrabold text-white shadow-lg shadow-sky-900/40 transition active:scale-[0.98]"
          >
            <Stethoscope className="h-4 w-4" /> Google 계정으로 파트너스 로그인
          </button>
          <button
            type="button"
            onClick={handleDemoLogin}
            className="flex w-full items-center justify-center gap-2 rounded-2xl border border-sky-400/25 bg-[#0F203D] py-3.5 text-xs font-bold text-sky-200 transition hover:bg-sky-500/15"
          >
            영업 담당자 체험 로그인
          </button>
          <p className="pt-2 text-center text-[11px] text-slate-500">
            MONSMECTA Veterinary B2B Portal | 수의사·학술 담당자 전용
          </p>
        </div>
      </div>
    )
  }

  const navItems = [
    { id: 'dashboard', label: '병원 리드', icon: LayoutDashboard },
    { id: 'register', label: '리드 등록', icon: PlusCircle },
    { id: 'academic', label: '학술 스펙', icon: BookOpen },
  ]

  return (
    <div className="mx-auto min-h-screen max-w-md bg-[#081224] pb-24">
      {/* 상단 메디컬 헤더 */}
      <header className="med-glass sticky top-0 z-30 flex items-center justify-between border-b border-sky-400/15 px-4 py-3">
        <div>
          <div className="flex items-center gap-1.5">
            <span className="text-base font-black tracking-tight text-white">MONSMECTA</span>
            <span className="rounded-md bg-sky-500/20 px-1.5 py-0.5 text-[10px] font-extrabold text-sky-300">
              PRO B2B
            </span>
          </div>
          <div className="text-[11px] text-slate-400">
            {repProfile?.displayName || '학술 담당자'} · 실시간 CRM 동기화
          </div>
        </div>
        <button
          type="button"
          onClick={() => signOut(auth)}
          className="inline-flex items-center gap-1 rounded-xl border border-slate-700 bg-[#0D1E38] px-2.5 py-1.5 text-[11px] font-semibold text-slate-300 hover:bg-slate-800"
        >
          <LogOut className="h-3.5 w-3.5" /> 로그아웃
        </button>
      </header>

      {/* 토스트 */}
      {toast && (
        <div className="fixed top-16 left-1/2 z-50 w-[90%] max-w-sm -translate-x-1/2 rounded-2xl border border-sky-400/40 bg-[#0F2747] px-4 py-3 text-center text-xs font-bold text-white shadow-2xl">
          {toast}
        </div>
      )}

      {/* 메인 */}
      <main className="px-4 pt-4">
        {activeTab === 'dashboard' && (
          <LeadsDashboardTab
            leads={leads}
            selectedLead={selectedLead}
            onSelectLead={(lead) => setSelectedLeadId(lead ? lead.id : null)}
            onAnalyzeLead={handleAnalyzeLead}
            onUpdateStatus={handleUpdateStatus}
            onDeleteLead={handleDeleteLead}
            analyzingId={analyzingId}
          />
        )}
        {activeTab === 'register' && (
          <LeadFormTab onCreateLead={handleCreateLead} busy={busy} />
        )}
        {activeTab === 'academic' && <AcademicLibraryTab />}
      </main>

      {/* 하단 탭 바 */}
      <nav className="med-glass fixed bottom-0 left-1/2 z-40 w-full max-w-md -translate-x-1/2 border-t border-sky-400/15 px-3 py-2">
        <div className="grid grid-cols-3 gap-1.5">
          {navItems.map((item) => {
            const active = activeTab === item.id
            return (
              <button
                key={item.id}
                type="button"
                onClick={() => {
                  setActiveTab(item.id)
                  if (item.id !== 'dashboard') setSelectedLeadId(null)
                }}
                className={`flex flex-col items-center justify-center rounded-2xl py-1.5 transition ${
                  active ? 'bg-sky-500/20 text-sky-300' : 'text-slate-400 hover:text-slate-200'
                }`}
              >
                <item.icon className={`h-5 w-5 ${active ? 'stroke-[2.5]' : ''}`} />
                <span className="mt-0.5 text-[10px] font-bold">{item.label}</span>
              </button>
            )
          })}
        </div>
      </nav>
    </div>
  )
}
