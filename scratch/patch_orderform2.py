with open('src/components/OrderForm.jsx', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Biz number helper text
text = text.replace(
    '✓ 도매 공급가 자동 해제됨',
    '✓ 사업자 확인 완료'
)

text = text.replace(
    "isBizNumberFilled\n                            ? '✓ 사업자등록번호 10자리 확인 완료: 하단 발주 품목의 병원 도매단가와 결제금액이 활성화되었습니다.'\n                            : '※ 사업자등록번호 10자리를 입력하시면 병원 도매단가 및 결제금액이 자동으로 표시됩니다.'",
    "isBizNumberFilled\n                            ? '✓ 사업자등록번호 10자리 확인 완료: 세금계산서 청구 및 맞춤 도매 공급가 협의가 연동됩니다.'\n                            : '※ 정확한 세금계산서 발행 및 도매 공급단가 안내를 위해 사업자등록번호 10자리를 입력해주세요.'"
)
text = text.replace(
    "isBizNumberFilled\r\n                            ? '✓ 사업자등록번호 10자리 확인 완료: 하단 발주 품목의 병원 도매단가와 결제금액이 활성화되었습니다.'\r\n                            : '※ 사업자등록번호 10자리를 입력하시면 병원 도매단가 및 결제금액이 자동으로 표시됩니다.'",
    "isBizNumberFilled\r\n                            ? '✓ 사업자등록번호 10자리 확인 완료: 세금계산서 청구 및 맞춤 도매 공급가 협의가 연동됩니다.'\r\n                            : '※ 정확한 세금계산서 발행 및 도매 공급단가 안내를 위해 사업자등록번호 10자리를 입력해주세요.'"
)

# 2. Toggle button in step 2 header
old_btn = '''                  {/* 수의사/관리자 전용 가격 토글 버튼 */}
                  <button
                    type="button"
                    onClick={toggleShowPrice}
                    className={`inline-flex items-center gap-1.5 px-3 sm:px-3.5 py-1.5 rounded-full text-xs font-bold transition-all cursor-pointer shadow-xs active:scale-95 ${
                      isPriceRevealed
                        ? 'bg-emerald-600 hover:bg-emerald-700 text-white ring-2 ring-emerald-300'
                        : 'bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-[#00513b] border border-slate-300 hover:border-emerald-300'
                    }`}
                    title="일반인에게는 도매가가 보호되며, 클릭 시 수의사 전용 도매 공급가가 표시됩니다."
                  >
                    <span>{isPriceRevealed ? '🔓 병원 공급단가 표시 중' : '🔒 수의사 공급단가 확인'}</span>
                    <span className="text-[10px] opacity-80 underline">{isPriceRevealed ? '숨기기' : '클릭'}</span>
                  </button>'''

new_badge = '''                  <div className="inline-flex items-center gap-1.5 px-3 sm:px-3.5 py-1.5 rounded-full text-xs font-bold bg-amber-50 text-amber-900 border border-amber-300/80 shadow-xs">
                    <span>🔒</span>
                    <span>병원 공급단가: 1:1 유선 협의제</span>
                  </div>'''

text = text.replace(old_btn.replace('\r\n', '\n'), new_badge)
text = text.replace(old_btn.replace('\n', '\r\n'), new_badge)

# 3. Supply price colon fix
text = text.replace(
    "<span>{t('order.supply_price', '공급단가')}:</span>",
    "<span>{t('order.supply_price_label', '공급단가')}:</span>"
)

# 4. Button & bank info
old_submit = '''                <button type="submit" disabled={isSubmitting} className="w-full bg-gradient-to-r from-amber-400 to-yellow-500 hover:from-amber-300 hover:to-yellow-400 text-slate-950 text-xl sm:text-2xl font-black py-4 sm:py-5 rounded-2xl transition duration-300 shadow-lg shadow-amber-500/20 transform hover:-translate-y-1 flex justify-center items-center gap-3 disabled:opacity-50 disabled:cursor-not-allowed disabled:hover:translate-y-0 cursor-pointer">
                  <span>{isSubmitting ? t('order.submitting') : t('order.btn')}</span>
                  {!isSubmitting && <svg className="w-6 h-6 sm:w-7 sm:h-7 animate-bounce-x text-slate-950" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="3" d="M14 5l7 7m0 0l-7 7m7-7H3"></path></svg>}
                </button>
                <p className="text-center text-slate-600 text-xs sm:text-sm mt-5 sm:mt-6 font-medium">{t('order.bank_info')}</p>'''

new_submit = '''                <button type="submit" disabled={isSubmitting} className="w-full bg-gradient-to-r from-amber-400 to-yellow-500 hover:from-amber-300 hover:to-yellow-400 text-slate-950 text-xl sm:text-2xl font-black py-4 sm:py-5 rounded-2xl transition duration-300 shadow-lg shadow-amber-500/20 transform hover:-translate-y-1 flex justify-center items-center gap-3 disabled:opacity-50 disabled:cursor-not-allowed disabled:hover:translate-y-0 cursor-pointer">
                  <span>{isSubmitting ? t('order.submitting', '접수 중...') : '발주 신청서 접수하기 (유선 상담 확정)'}</span>
                  {!isSubmitting && <svg className="w-6 h-6 sm:w-7 sm:h-7 animate-bounce-x text-slate-950" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="3" d="M14 5l7 7m0 0l-7 7m7-7H3"></path></svg>}
                </button>
                <p className="text-center text-slate-600 text-xs sm:text-sm mt-5 sm:mt-6 font-medium">* 발주서 접수 즉시 담당 수의사가 원장님과 1:1 유선 협의를 통해 최종 공급단가 및 세금계산서 청구를 진행합니다.</p>'''

text = text.replace(old_submit.replace('\r\n', '\n'), new_submit)
text = text.replace(old_submit.replace('\n', '\r\n'), new_submit)

with open('src/components/OrderForm.jsx', 'w', encoding='utf-8') as f:
    f.write(text)

print("OrderForm cleaned up successfully!")

