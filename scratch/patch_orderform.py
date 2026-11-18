with open('src/components/OrderForm.jsx', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Update handleAddProduct
text = text.replace(
    'if (!p || p.isComingSoon || !p.price) {',
    'if (!p || p.isComingSoon) {'
)

# 2. Update select options
text = text.replace(
    '{Object.values(PRODUCTS).filter(p => !p.isComingSoon && p.price).map(p => (',
    '{Object.values(PRODUCTS).filter(p => !p.isComingSoon).map(p => ('
)

text = text.replace(
    "{getProductDisplayName(p, isKoreanLang)} ({p.volume}) {isPriceRevealed ? `- ${p.price?.toLocaleString()}원 [병원공급가]` : '[🔒 병원공급용]'}",
    "{getProductDisplayName(p, isKoreanLang)} ({p.volume}) - [공급가: 1:1 직통 협의]"
)

text = text.replace(
    '{Object.values(PRODUCTS).filter(p => p.isComingSoon || !p.price).map(p => (',
    '{Object.values(PRODUCTS).filter(p => p.isComingSoon).map(p => ('
)

# 3. Replace price reveal button in header
old_price_btn = '''                  <button
                    type="button"
                    onClick={toggleShowPrice}
                    className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full text-xs font-bold transition-all border ${
                      isPriceRevealed 
                        ? 'bg-emerald-50 text-emerald-800 border-emerald-300 shadow-xs' 
                        : 'bg-slate-100 text-slate-700 border-slate-300 hover:bg-slate-200'
                    }`}
                    title="일반인에게는 도매가가 보호되며, 클릭 시 수의사 전용 도매 공급가가 표시됩니다."
                  >
                    <span>{isPriceRevealed ? '🔓 병원 공급단가 표시 중' : '🔒 수의사 공급단가 확인'}</span>
                    <span className="text-[10px] opacity-80 underline">{isPriceRevealed ? '숨기기' : '클릭'}</span>
                  </button>'''

new_price_badge = '''                  <div className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full text-xs font-bold bg-amber-50 text-amber-900 border border-amber-300/80 shadow-xs">
                    <span>🔒</span>
                    <span>병원 공급단가: 1:1 유선 맞춤 협의제</span>
                  </div>'''

text = text.replace(old_price_btn.replace('\r\n', '\n'), new_price_badge)
text = text.replace(old_price_btn.replace('\n', '\r\n'), new_price_badge)

# 4. Replace supply price display in card
old_card_price = '''                          <div className="text-sm font-medium text-slate-600 mt-1 flex flex-wrap items-center justify-center md:justify-start gap-2">
                            <span>{t('order.supply_price', '공급단가')}:</span>
                            {isPriceRevealed ? (
                              <>
                                <span className="font-black text-emerald-900 font-mono text-sm bg-emerald-100/90 px-2.5 py-0.5 rounded-lg border border-emerald-300">
                                  {p.price ? `${p.price.toLocaleString()}원` : '-'}
                                </span>
                                {q > 0 && p.price && (
                                  <span className="text-xs font-bold text-slate-600 bg-white px-2 py-0.5 rounded border border-slate-200">
                                    소계: <strong className="text-slate-900 font-mono font-black">{((p.price || 0) * q).toLocaleString()}원</strong>
                                  </span>
                                )}
                              </>
                            ) : (
                              <button
                                type="button"
                                onClick={toggleShowPrice}
                                className="font-bold text-slate-700 font-mono text-xs bg-slate-100 hover:bg-slate-200 px-2.5 py-1 rounded border border-slate-200 select-none transition-colors cursor-pointer flex items-center gap-1"
                              >
                                <span>🔒 병원 사업자 인증 시 도매가 적용</span>
                                <span className="text-[10px] text-emerald-700 underline font-sans ml-1 font-bold">확인하기</span>
                              </button>
                            )}
                          </div>'''

new_card_price = '''                          <div className="text-sm font-medium text-slate-600 mt-1 flex flex-wrap items-center justify-center md:justify-start gap-2">
                            <span>{t('order.supply_price', '공급단가')}:</span>
                            <span className="font-extrabold text-emerald-900 font-sans text-xs bg-emerald-50 px-2.5 py-1 rounded-lg border border-emerald-200">
                              1:1 직통 유선 협의 (발주 접수 후 원장님 맞춤 공급가 적용)
                            </span>
                          </div>'''

text = text.replace(old_card_price.replace('\r\n', '\n'), new_card_price)
text = text.replace(old_card_price.replace('\n', '\r\n'), new_card_price)

# 5. Replace total price section
old_total = '''                <div className="flex flex-col md:flex-row justify-between items-center mb-6 sm:mb-8 gap-4 relative z-10">
                  <span className="text-lg sm:text-xl font-bold text-slate-700">{t('order.total_price')}</span>
                  <div className="text-center md:text-right">
                    {isPriceRevealed ? (
                      <div>
                        <div className="flex items-center justify-center md:justify-end gap-2">
                          <span className="text-2xl sm:text-4xl font-black text-rose-600 font-mono tracking-tight">
                            {totalPrice.toLocaleString()}원
                          </span>
                          <span className="text-xs bg-[#00513b] text-emerald-200 font-extrabold px-2.5 py-1 rounded-full shadow-xs">
                            병원 도매가
                          </span>
                        </div>
                        <p className="text-[11px] text-slate-500 mt-1 font-normal">* 세금계산서 청구 기준 / 배송비 무료</p>
                      </div>
                    ) : (
                      <div>
                        <button
                          type="button"
                          onClick={toggleShowPrice}
                          className="text-base sm:text-2xl font-black text-emerald-900 bg-emerald-100/90 hover:bg-emerald-200/90 px-4 py-2 rounded-xl border border-emerald-300 inline-flex items-center gap-2 font-mono transition-colors cursor-pointer"
                        >
                          <span>🔒 동물병원 사업자 전용 도매가 적용</span>
                          <span className="text-xs text-emerald-800 underline font-sans font-bold">금액 보기</span>
                        </button>
                        <p className="text-[11px] text-slate-500 mt-1 font-normal">* 사업자번호 10자리 입력 시 자동 해제 또는 클릭하여 확인</p>
                      </div>
                    )}
                  </div>
                </div>'''

new_total = '''                <div className="flex flex-col md:flex-row justify-between items-center mb-6 sm:mb-8 gap-4 relative z-10">
                  <span className="text-lg sm:text-xl font-bold text-slate-700">{t('order.total_price', '총 공급가액')}</span>
                  <div className="text-center md:text-right">
                    <div className="flex items-center justify-center md:justify-end gap-2">
                      <span className="text-xl sm:text-2xl font-black text-emerald-900 tracking-tight">
                        1:1 직통 유선 협의 후 확정
                      </span>
                      <span className="text-xs bg-[#00513b] text-emerald-200 font-extrabold px-2.5 py-1 rounded-full shadow-xs">
                        병원 마진 보호
                      </span>
                    </div>
                    <p className="text-[11px] text-slate-500 mt-1 font-normal break-keep">
                      * 발주서 접수 즉시 담당 수의사가 원장님께 직접 유선(031-321-6562)으로 연락드려 공급단가 및 세금계산서 청구 안내를 진행합니다.
                    </p>
                  </div>
                </div>'''

text = text.replace(old_total.replace('\r\n', '\n'), new_total)
text = text.replace(old_total.replace('\n', '\r\n'), new_total)

with open('src/components/OrderForm.jsx', 'w', encoding='utf-8') as f:
    f.write(text)

print("OrderForm.jsx successfully updated!")

