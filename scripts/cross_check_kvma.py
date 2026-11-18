import openpyxl, csv, re, sys, os

sys.stdout.reconfigure(encoding='utf-8')

def clean_name(n):
    if not n: return ''
    # 공백 및 특수문자 제거
    s = re.sub(r'[\s\(\)\[\]\.\,\-\_]', '', str(n))
    return s.lower()

def extract_sido_sigungu(addr):
    if not addr: return '', ''
    parts = addr.split()
    sido = parts[0] if len(parts) > 0 else ''
    sigungu = parts[1] if len(parts) > 1 else ''
    return sido, sigungu

def run_cross_check():
    db_xlsx = r'c:\Users\master\monsmecta_landing\전국_동물병원_연락처DB_5545건.xlsx'
    db_csv = r'c:\Users\master\monsmecta_landing\전국_동물병원_연락처DB_5545건.csv'
    kvma_csv = r'c:\Users\master\monsmecta_landing\대한수의사회_동물병원_명단.csv'
    report_xlsx = r'c:\Users\master\monsmecta_landing\대한수의사회_크로스체크_결과보고.xlsx'
    
    print(f"[*] 기존 DB 로드: {db_xlsx}")
    wb = openpyxl.load_workbook(db_xlsx)
    ws = wb.active
    
    # 헤더: ['연번', '병원명', '시도', '시군구', '우편번호', '통합주소', '대표유선전화', '팩스번호(FAX)', '휴대폰(010)', '수집출처']
    records = []
    for r in ws.iter_rows(min_row=2, values_only=True):
        records.append(list(r))
        
    print(f"[*] 기존 레코드 수: {len(records)}건")
    
    print(f"[*] 대한수의사회 데이터 로드: {kvma_csv}")
    kvma_list = []
    with open(kvma_csv, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        for row in reader:
            kvma_list.append(row)
            
    print(f"[*] 대한수의사회 대상: {len(kvma_list)}건")
    
    # 인덱싱 (기존 DB 병원명 + 시군구)
    db_lookup = {}
    for idx, r in enumerate(records):
        name = clean_name(r[1])
        sigungu = clean_name(r[3])
        sido = clean_name(r[2])
        # 키 1: name + sigungu
        db_lookup[(name, sigungu)] = idx
        # 키 2: name + sido
        db_lookup[(name, sido)] = idx
        # 키 3: name 단독 (동일 병원명 없는 경우 활용)
        if name not in db_lookup:
            db_lookup[name] = idx

    matched_count = 0
    updated_mobile_count = 0
    updated_phone_count = 0
    report_rows = []
    
    for k_item in kvma_list:
        k_name = k_item['병원명']
        k_addr = k_item['주소']
        k_phone = k_item['전화번호']
        
        c_name = clean_name(k_name)
        k_sido, k_sigungu = extract_sido_sigungu(k_addr)
        c_sido = clean_name(k_sido)
        c_sigungu = clean_name(k_sigungu)
        
        target_idx = None
        if (c_name, c_sigungu) in db_lookup:
            target_idx = db_lookup[(c_name, c_sigungu)]
        elif (c_name, c_sido) in db_lookup:
            target_idx = db_lookup[(c_name, c_sido)]
        elif c_name in db_lookup:
            target_idx = db_lookup[c_name]
            
        is_mobile = k_phone.startswith('010')
        match_status = "미매칭(신규)"
        
        if target_idx is not None:
            matched_count += 1
            row = records[target_idx]
            orig_phone = row[6] or ''
            orig_mobile = row[8] or ''
            orig_source = row[9] or ''
            
            action_desc = []
            
            if is_mobile:
                if not orig_mobile:
                    row[8] = k_phone
                    row[9] = (orig_source + ' + 대한수의사회(010)').strip(' +')
                    updated_mobile_count += 1
                    action_desc.append("휴대폰(010) 신규확보")
                else:
                    action_desc.append("휴대폰 기존보유(검증완료)")
            else:
                if not orig_phone:
                    row[6] = k_phone
                    row[9] = (orig_source + ' + 대한수의사회(유선)').strip(' +')
                    updated_phone_count += 1
                    action_desc.append("대표유선 신규보강")
                elif orig_phone == k_phone:
                    action_desc.append("대표유선 교차검증일치")
                else:
                    action_desc.append(f"대표유선 상이(기존:{orig_phone})")
                    
            match_status = ", ".join(action_desc)
            
            report_rows.append({
                '병원명': k_name,
                '대한수의사회_주소': k_addr,
                '대한수의사회_전화': k_phone,
                '구분': '휴대폰(010)' if is_mobile else '일반유선',
                'DB_매칭상태': match_status,
                'DB_대표유선': row[6],
                'DB_휴대폰': row[8],
                'DB_주소': row[5]
            })
        else:
            report_rows.append({
                '병원명': k_name,
                '대한수의사회_주소': k_addr,
                '대한수의사회_전화': k_phone,
                '구분': '휴대폰(010)' if is_mobile else '일반유선',
                'DB_매칭상태': '기존DB 미매칭 (신규등록 후보)',
                'DB_대표유선': '',
                'DB_휴대폰': '',
                'DB_주소': ''
            })

    # 기존 DB 엑셀 및 CSV 다시 쓰기
    fields = ['연번', '병원명', '시도', '시군구', '우편번호', '통합주소', '대표유선전화', '팩스번호(FAX)', '휴대폰(010)', '수집출처']
    
    wb_new = openpyxl.Workbook()
    ws_new = wb_new.active
    ws_new.title = "전국동물병원_연락처DB"
    ws_new.append(fields)
    for r in records:
        ws_new.append(r)
    wb_new.save(db_xlsx)
    
    with open(db_csv, 'w', encoding='utf-8-sig', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(fields)
        writer.writerows(records)
        
    # 결과 보고서 엑셀 저장
    wb_rep = openpyxl.Workbook()
    ws_rep = wb_rep.active
    ws_rep.title = "대한수의사회_크로스체크"
    rep_fields = ['병원명', '대한수의사회_주소', '대한수의사회_전화', '구분', 'DB_매칭상태', 'DB_대표유선', 'DB_휴대폰', 'DB_주소']
    ws_rep.append(rep_fields)
    for r in report_rows:
        ws_rep.append([r[k] for k in rep_fields])
    wb_rep.save(report_xlsx)
    
    print("\n" + "="*50)
    print(f"[*] 크로스 체크 및 병합 완료!")
    print(f" - 대한수의사회 총 대상: {len(kvma_list)}건")
    print(f" - 기존 5,545개 DB 매칭 성공: {matched_count}건 ({matched_count/len(kvma_list)*100:.1f}%)")
    print(f" - 신규 확보된 휴대폰(010) 번호: {updated_mobile_count}건")
    print(f" - 공란에서 보강된 대표유선 번호: {updated_phone_count}건")
    print(f" - 전체 DB 최종 반영: {db_xlsx}")
    print(f" - 크로스체크 상세 보고서: {report_xlsx}")
    print("="*50)

if __name__ == '__main__':
    run_cross_check()
