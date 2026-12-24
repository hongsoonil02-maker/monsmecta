import asyncio
import csv
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import generate_batch_20261223_2clinics_notices as base
import pymupdf
from playwright.async_api import async_playwright

OUT_DIR = ROOT / "output" / "20261224_신규샘플_10곳_알림판"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# 2026-12-24 신규 샘플 신청 10곳
# (no, hospital_name, director, salutation, road_addr, detail_addr, poster_tel, mobile_tel)
CLINICS = [
    (1, "화정쿨펫동물병원", "", "화정쿨펫동물병원", "경기도 고양시 덕양구 화중로 66", "롯데마트 2층 (화정동)", "031-971-7585", ""),
    (2, "구자동동물병원", "구자동", "구자동 원장님", "경기도 과천시 별양상가1로 38", "백두빌딩 1층 110호 (별양동)", "02-504-7588", ""),
    (3, "광주동물병원", "전상호", "전상호 원장님", "경기도 광주시 양벌로 212", "(오포읍 양벌리)", "031-763-8825", ""),
    (4, "시온종합동물병원", "", "시온종합동물병원", "서울특별시 강서구 까치산로 74", "", "02-2692-9290", ""),
    (5, "서진동물병원", "박승찬", "박승찬 원장님", "서울특별시 관악구 봉천로 236", "(신림동)", "02-887-2165", ""),
    (6, "힘찬동물메디컬센터", "", "힘찬동물메디컬센터", "제주특별자치도 제주시 연북로 556", "1층 (아라일동)", "064-805-7585", ""),
    (7, "장성동물병원", "", "장성동물병원", "전라남도 장성군 장성읍 영천로 83", "", "061-394-7753", ""),
    (8, "남지동물병원", "박태명", "박태명 원장님", "경상남도 창녕군 남지읍 동포로 9", "", "055-526-4455", ""),
    (9, "24시 팔용feel동물병원", "장상필", "장상필 원장님", "경상남도 창원시 의창구 평산로 102", "102호 (팔용동)", "055-255-1275", "010-8662-2166"),
    (10, "미래펫동물병원", "", "미래펫동물병원", "경상남도 창원시 성산구 원이대로473번길 28", "103호 (반림동)", "055-262-7590", ""),
]


async def build_all():
    shell_path = OUT_DIR / "_shell.html"
    shell_path.write_text(base.BASE_HTML_SHELL, encoding="utf-8")
    shell_url = shell_path.resolve().as_uri()

    qa_dir = pathlib.Path(
        r"C:\Users\master\.gemini\antigravity\brain\932d03b2-aa8e-4d41-93d4-ce21efa459e2\scratch\verify_20261224_10"
    )
    qa_dir.mkdir(parents=True, exist_ok=True)

    merged = pymupdf.open()
    checklist_rows = []
    overflow_issues = []
    text_issues = []
    dim_issues = []

    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        page = await browser.new_page(
            viewport={"width": 794, "height": 1123}, device_scale_factor=2
        )
        await page.goto(shell_url, wait_until="networkidle")
        await page.evaluate("() => document.fonts.ready")
        await page.emulate_media(media="print")

        for no, clinic_name, director, salutation, road_addr, detail_addr, tel, mobile in CLINICS:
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
                    bad = [w for w in ("한국아그로", "파보겔") if w in txt]
                    has_clinic = clinic_name in txt
                    has_tel = tel in txt
                    has_snj = "에스앤제이동물병원" in txt
                    if bad or not (has_clinic and has_tel and has_snj):
                        text_issues.append((no, clinic_name, i + 1, bad, has_clinic, has_tel, has_snj))
                    if no in (1, 6, 9, 10) and i == 0:
                        pg.get_pixmap(dpi=130).save(
                            qa_dir / f"{no:02d}_{base.safe_filename(clinic_name)}_p1.png"
                        )
                merged.insert_pdf(d)

            checklist_rows.append({
                "순번": f"{no:02d}",
                "병원명": clinic_name,
                "원장님": director,
                "수령인": salutation,
                "도로명주소": road_addr,
                "상세주소": detail_addr,
                "알림판_대표전화": tel,
                "원장님_휴대폰": mobile,
                "PDF페이지수": pages_cnt,
                "개별PDF파일": pdf_name,
            })
            print(f"[{no:02d}/{len(CLINICS)}] {clinic_name} ({tel}) -> {pages_cnt}p | metrics={metrics}")

        await browser.close()

    shell_path.unlink(missing_ok=True)

    master_pdf = OUT_DIR / "00_1224_신규10곳_3종알림판_합본_30p.pdf"
    merged.save(str(master_pdf), deflate=True)
    master_pages = len(merged)
    merged.close()

    csv_path = OUT_DIR / "00_10곳_발송리스트_연락처검수표.csv"
    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(checklist_rows[0].keys()))
        w.writeheader()
        w.writerows(checklist_rows)

    print("\n=== QA SUMMARY ===")
    print(f"Master PDF: {master_pdf} ({master_pages} pages, {master_pdf.stat().st_size:,} bytes)")
    print(f"Checklist CSV: {csv_path}")
    print(f"Overflow/Page Issues: {overflow_issues}")
    print(f"Text/Brand Issues: {text_issues}")
    print(f"A4 Dimension Issues: {dim_issues}")


if __name__ == "__main__":
    asyncio.run(build_all())
