import asyncio
import csv
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import generate_batch_20261223_2clinics_notices as base
import pymupdf
from playwright.async_api import async_playwright

OUT_DIR = ROOT / "output" / "20261230_신규샘플_11곳_알림판"
OUT_DIR.mkdir(parents=True, exist_ok=True)

QA_DIR = pathlib.Path(
    "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/6816aa9e-7ffe-458e-be5b-caea40f58476/scratch/verify_20261230_11"
)
QA_DIR.mkdir(parents=True, exist_ok=True)

# 2026-12-30 신규 샘플 신청 11곳 (구글시트 몬스멕타 주문내역 > 샘플신청 탭 Rows 114~124)
# (no, row_no, hospital_name, director, salutation, road_addr, detail_addr, poster_tel, tel_source, mobile_tel)
CLINICS = [
    (1, 114, "도도동물병원", "", "도도동물병원", "충청북도 청주시 상당구 월평로 151-1", "(용암동)", "043-294-8855", "시트 확인", ""),
    (2, 115, "해피동물병원", "", "해피동물병원", "광주광역시 광산구 하남대로 279", "", "062-954-4306", "시트 확인", "010-6287-1448"),
    (3, 116, "가야동물병원", "", "가야동물병원", "광주광역시 북구 동문대로 131", "(우산동 206-8)", "062-251-8597", "시트 확인", "010-2415-0208"),
    (4, 117, "금빛동물병원", "", "금빛동물병원", "부산광역시 금정구 식물원로 38", "2층 (장전동)", "051-515-5179", "시트 확인", ""),
    (5, 118, "드림동물병원", "김재동", "김재동 님", "부산광역시 금정구 금강로 539", "(구서동)", "051-517-8575", "웹 교차검증 보완", "010-2932-9210"),
    (6, 119, "우리들동물병원", "이재길", "이재길 원장님", "경기도 성남시 분당구 야탑로 103", "노블리치2 오피스텔 206호 (야탑동)", "031-706-7588", "시트 확인", "010-5123-6123"),
    (7, 120, "서래동물병원", "", "서래동물병원", "서울특별시 서초구 서래로 38", "", "02-6052-8275", "시트 확인", "010-4676-1305"),
    (8, 121, "서초힐스동물병원", "", "서초힐스동물병원", "서울특별시 서초구 태봉로2길 30", "서초네이처힐 6단지상가 104호", "02-574-7582", "시트 확인", "010-7109-9926"),
    (9, 122, "한동물병원", "한영민", "한영민 님", "서울특별시 서초구 동산로 66", "", "02-577-3690", "시트 확인", "010-8534-2709"),
    (10, 123, "해뜨는동물병원 해질녘책방", "김은정", "김은정 님", "서울특별시 서초구 잠원동 58-24", "뉴타운상가 1층", "02-536-6469", "시트 확인", "010-2204-9829"),
    (11, 124, "헤이븐동물병원", "", "헤이븐동물병원", "서울특별시 서초구 동광로 15", "1층", "02-532-5119", "시트 확인", ""),
]


async def build_all():
    shell_path = OUT_DIR / "_shell.html"
    shell_path.write_text(base.BASE_HTML_SHELL, encoding="utf-8")
    shell_url = shell_path.resolve().as_uri()

    merged = pymupdf.open()
    checklist_rows = []
    overflow_issues = []
    text_issues = []
    dim_issues = []

    async with async_playwright() as pw:
        browser = await pw.chromium.launch(
            executable_path="/usr/bin/google-chrome",
            args=["--no-sandbox", "--disable-dev-shm-usage"],
        )
        page = await browser.new_page(
            viewport={"width": 794, "height": 1123}, device_scale_factor=2
        )
        await page.goto(shell_url, wait_until="networkidle")
        await page.evaluate("() => document.fonts.ready")
        await page.emulate_media(media="print")

        for no, row_no, clinic_name, director, salutation, road_addr, detail_addr, tel, tel_source, mobile in CLINICS:
            sheets_html = "".join(
                base.render_sheet_html(clinic_name, road_addr, detail_addr, tel, p)
                for p in base.PRODUCTS
            )
            await page.evaluate(
                "(html) => { document.getElementById('mount').innerHTML = html; }",
                sheets_html,
            )
            await page.wait_for_timeout(80)

            metrics = await page.evaluate(
                """() => Array.from(document.querySelectorAll('.a4-sheet')).map(s => ({
                    sh: s.scrollHeight, ch: s.clientHeight
                }))"""
            )
            for idx_m, m in enumerate(metrics):
                if m["sh"] > m["ch"] + 2:
                    overflow_issues.append((no, clinic_name, idx_m + 1, m))

            pdf_name = f"{no:02d}_{base.safe_filename(clinic_name)}_3종알림판.pdf"
            pdf_path = OUT_DIR / pdf_name
            await page.pdf(
                path=str(pdf_path),
                format="A4",
                print_background=True,
                margin={"top": "0mm", "right": "0mm", "bottom": "0mm", "left": "0mm"},
                prefer_css_page_size=True,
            )

            with pymupdf.open(pdf_path) as d:
                pages_cnt = len(d)
                if pages_cnt != 3:
                    overflow_issues.append((no, clinic_name, "PDF_PAGES", pages_cnt))
                for i, pg in enumerate(d):
                    if abs(pg.rect.width - 595.0) > 1.5 or abs(pg.rect.height - 841.9) > 1.5:
                        dim_issues.append((no, clinic_name, i + 1, pg.rect.width, pg.rect.height))
                    txt = pg.get_text()
                    bad = [
                        w
                        for w in ("한국아그로", "파보겔", "(주)에스앤제이바이오", "010-")
                        if w in txt
                    ]
                    has_clinic = clinic_name in txt
                    has_tel = tel in txt
                    has_snj = "에스앤제이동물병원" in txt
                    has_snj_tel = "031-321-6562" in txt
                    has_domain = "monsmecta.kr" in txt
                    if bad or not (has_clinic and has_tel and has_snj and has_snj_tel and has_domain):
                        text_issues.append((
                            no,
                            clinic_name,
                            i + 1,
                            bad,
                            has_clinic,
                            has_tel,
                            has_snj,
                            has_snj_tel,
                            has_domain,
                        ))
                    if no == 1 or (no in (5, 6, 10) and i == 0):
                        pg.get_pixmap(dpi=130).save(
                            QA_DIR / f"{no:02d}_{base.safe_filename(clinic_name)}_p{i+1}.png"
                        )
                merged.insert_pdf(d)

            checklist_rows.append({
                "순번": f"{no:02d}",
                "시트행": row_no,
                "병원명": clinic_name,
                "원장님": director,
                "수령인": salutation,
                "도로명주소": road_addr,
                "상세주소": detail_addr,
                "알림판_대표전화": tel,
                "전화확인구분": tel_source,
                "원장님_휴대폰": mobile,
                "PDF페이지수": pages_cnt,
                "개별PDF파일": pdf_name,
            })
            print(f"[{no:02d}/{len(CLINICS)}] {clinic_name} ({tel}) -> {pages_cnt}p | metrics={metrics}")

        await browser.close()

    shell_path.unlink(missing_ok=True)

    master_pdf = OUT_DIR / "00_1230_신규11곳_3종알림판_합본_33p.pdf"
    merged.save(str(master_pdf), deflate=True)
    master_pages = len(merged)
    merged.close()

    csv_path = OUT_DIR / "00_11곳_발송리스트_연락처검수표.csv"
    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(checklist_rows[0].keys()))
        w.writeheader()
        w.writerows(checklist_rows)

    print("\n=== QA SUMMARY ===")
    print(f"Master PDF: {master_pdf} ({master_pages} pages, {master_pdf.stat().st_size:,} bytes)")
    print(f"Checklist CSV: {csv_path}")
    print(f"QA PNG Dir: {QA_DIR}")
    print(f"Overflow/Page Issues: {overflow_issues}")
    print(f"Text/Brand Issues: {text_issues}")
    print(f"A4 Dimension Issues: {dim_issues}")

    if overflow_issues or text_issues or dim_issues or master_pages != 33:
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(build_all())
