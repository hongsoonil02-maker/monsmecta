with open('src/components/Navbar.jsx', 'r', encoding='utf-8') as f:
    content = f.read()

# Props에 onOpenVetInquiryModal 추가
old_props = "const Navbar = ({ isMobileMenuOpen, setIsMobileMenuOpen, onOpenNoticeModal, activeProduct, setActiveProduct }) => {"
new_props = "const Navbar = ({ isMobileMenuOpen, setIsMobileMenuOpen, onOpenNoticeModal, onOpenVetInquiryModal, activeProduct, setActiveProduct }) => {"

if old_props in content:
    content = content.replace(old_props, new_props)
    print("Navbar props updated.")
else:
    print("WARNING: old_props not found!")

# 데스크톱 버튼 추가
old_desktop_btns = '''          {/* Desktop Action Buttons */}
          <button onClick={onOpenNoticeModal} className="hidden md:inline-block bg-teal-50 text-[#00513b] border border-[#00513b] px-4 py-2.5 rounded-full text-sm font-bold shadow-sm hover:bg-teal-100 transition-all duration-200">
            {t('nav.noticeBtn')}
          </button>'''

new_desktop_btns = '''          {/* Desktop Action Buttons */}
          <button 
            onClick={onOpenVetInquiryModal} 
            className="hidden md:inline-flex items-center gap-1.5 bg-amber-50 text-amber-900 border border-amber-300 px-3.5 py-2 rounded-full text-xs font-black shadow-xs hover:bg-amber-100 transition-all duration-200 cursor-pointer"
          >
            <span>🏥</span>
            <span>병원 입점 문의</span>
          </button>
          <button onClick={onOpenNoticeModal} className="hidden md:inline-block bg-teal-50 text-[#00513b] border border-[#00513b] px-4 py-2.5 rounded-full text-sm font-bold shadow-sm hover:bg-teal-100 transition-all duration-200">
            {t('nav.noticeBtn')}
          </button>'''

if old_desktop_btns in content:
    content = content.replace(old_desktop_btns, new_desktop_btns)
    print("Desktop button added to Navbar.")
else:
    print("WARNING: old_desktop_btns not found!")

# 모바일 드로어 상단에 추가
old_mobile_top = '''          {/* Quick Product Switcher in Mobile Drawer */}'''

new_mobile_top = '''          {/* B2B Vet Inquiry Banner in Mobile Drawer */}
          <div className="pb-3 border-b border-slate-100">
            <button
              onClick={() => { setIsMobileMenuOpen(false); onOpenVetInquiryModal && onOpenVetInquiryModal(); }}
              className="w-full py-2.5 px-3 bg-amber-50 border border-amber-300 text-amber-900 rounded-xl text-xs font-black flex items-center justify-between shadow-xs"
            >
              <span className="flex items-center gap-1.5">
                <span>🏥</span>
                <span>동물병원 원장님 전용 1:1 입점 문의</span>
              </span>
              <span className="text-[10px] text-amber-700 bg-amber-100 px-1.5 py-0.5 rounded">유선 상담 ↗</span>
            </button>
          </div>

          {/* Quick Product Switcher in Mobile Drawer */}'''

if old_mobile_top in content:
    content = content.replace(old_mobile_top, new_mobile_top)
    print("Mobile drawer banner added to Navbar.")
else:
    print("WARNING: old_mobile_top not found!")

with open('src/components/Navbar.jsx', 'w', encoding='utf-8') as f:
    f.write(content)

print("Navbar.jsx updated successfully.")

