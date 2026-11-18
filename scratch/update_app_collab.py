with open('src/App.jsx', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Import 추가
old_imp = "import MonsmectaClinicalCase from './components/MonsmectaClinicalCase';"
new_imp = """import MonsmectaClinicalCase from './components/MonsmectaClinicalCase';
import VetCollaborationSection from './components/VetCollaborationSection';"""

if old_imp in content:
    content = content.replace(old_imp, new_imp)
    print("VetCollaborationSection import added.")
else:
    print("WARNING: old_imp not found!")

# 2. Lazy Modal import 추가
old_lazy = "const GeneralNoticeModal = lazy(() => import('./components/GeneralNoticeModal'));"
new_lazy = """const GeneralNoticeModal = lazy(() => import('./components/GeneralNoticeModal'));
const VetInquiryModal = lazy(() => import('./components/VetInquiryModal'));"""

if old_lazy in content:
    content = content.replace(old_lazy, new_lazy)
    print("VetInquiryModal lazy import added.")
else:
    print("WARNING: old_lazy not found!")

# 3. State 추가
old_state = "const [isNoticeModalOpen, setIsNoticeModalOpen] = useState(false);"
new_state = """const [isNoticeModalOpen, setIsNoticeModalOpen] = useState(false);
  const [isVetInquiryModalOpen, setIsVetInquiryModalOpen] = useState(false);"""

if old_state in content:
    content = content.replace(old_state, new_state)
    print("isVetInquiryModalOpen state added.")
else:
    print("WARNING: old_state not found!")

# 4. Navbar prop 추가
old_nav = "onOpenNoticeModal={() => setIsNoticeModalOpen(true)} activeProduct={activeProduct}"
new_nav = "onOpenNoticeModal={() => setIsNoticeModalOpen(true)} onOpenVetInquiryModal={() => setIsVetInquiryModalOpen(true)} activeProduct={activeProduct}"

if old_nav in content:
    content = content.replace(old_nav, new_nav)
    print("Navbar onOpenVetInquiryModal prop added.")
else:
    print("WARNING: old_nav not found!")

# 5. VetCollaborationSection 렌더링 배치
old_hero = "<Hero setIsLabelModalOpen={setIsLabelModalOpen} onOpenSampleModal={() => setIsSampleModalOpen(true)} activeProduct={activeProduct} setActiveProduct={setActiveProduct} />"
new_hero_collab = """<Hero setIsLabelModalOpen={setIsLabelModalOpen} onOpenSampleModal={() => setIsSampleModalOpen(true)} activeProduct={activeProduct} setActiveProduct={setActiveProduct} />
        <VetCollaborationSection />"""

if old_hero in content:
    content = content.replace(old_hero, new_hero_collab)
    print("VetCollaborationSection placed after Hero.")
else:
    print("WARNING: old_hero not found!")

# 6. Suspense modal 렌더링에 VetInquiryModal 추가
old_modal_end = "{isNoticeModalOpen && (\n          <NoticeGeneratorModal isOpen={isNoticeModalOpen} onClose={() => setIsNoticeModalOpen(false)} />\n        )}"
new_modal_end = """{isNoticeModalOpen && (
          <NoticeGeneratorModal isOpen={isNoticeModalOpen} onClose={() => setIsNoticeModalOpen(false)} />
        )}
        {isVetInquiryModalOpen && (
          <VetInquiryModal isOpen={isVetInquiryModalOpen} onClose={() => setIsVetInquiryModalOpen(false)} />
        )}"""

if old_modal_end in content:
    content = content.replace(old_modal_end, new_modal_end)
    print("VetInquiryModal added to Suspense.")
else:
    # Try alternate spacing
    target = "<GeneralNoticeModal />"
    replacement = "<GeneralNoticeModal />\n        {isVetInquiryModalOpen && (\n          <VetInquiryModal isOpen={isVetInquiryModalOpen} onClose={() => setIsVetInquiryModalOpen(false)} />\n        )}"
    content = content.replace(target, replacement)
    print("VetInquiryModal added after GeneralNoticeModal.")

with open('src/App.jsx', 'w', encoding='utf-8') as f:
    f.write(content)

print("App.jsx updated successfully.")

