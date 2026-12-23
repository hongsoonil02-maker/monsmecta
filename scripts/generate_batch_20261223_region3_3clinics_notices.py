import asyncio
import csv
import sys
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from playwright.async_api import async_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_batch_20261223_2clinics_notices import (
    BASE_HTML_SHELL,
    PRODUCTS,
    render_sheet_html,
    safe_filename,
)

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "output" / "20261223_신규샘플_권역3_3개병원_알림판"
PER_CLINIC_DIR = OUT_DIR / "병원별_3종_PDF"
OUT_DIR.mkdir(parents=True, exist_ok=True)
PER_CLINIC_DIR.mkdir(parents=True, exist_ok=True)

# 2026-12-23 권역3 추가 신규 샘플 3개 동물병원
CLINICS = [
    # (no, hospital_name, director, director_salutation, road_addr, detail_addr, tel)
    (
        1,
        "가람동물병원",
        "강성진",
        "강성진 원장님 귀하",
        "제주특별자치도 서귀포시 대정읍 최남단해안로29번길 22",
        "",
        "010-4343-7571",
    ),
    (
        2,
        "정직한 동물병원",
        "",
        "원장님 귀하",
        "제주특별자치도 서귀포시 대정읍 글로벌에듀로 370-0",
        "이노에듀파크 117-118호",
        "070-4647-4849",
    ),
    (
        3,
        "브이동물메디컬센터",
        "",
        "V동물메디컬센터 원장님 귀하",
        "제주특별자치도 제주시 수목원서길 3",
        "1층",
        "064-803-0038",
    ),
]


async def build_all():
    shell_path = OUT_DIR / "_shell.html"
    shell_path.write_text(BASE_HTML_SHELL, encoding="utf-8")
    shell_url = shell_path.resolve().as_uri()

    writer = PdfWriter()
    checklist_rows = []
    overflow_issues = []

    async with async_playwright() as pw:
        browser = await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
        page = await browser.new_page(viewport={"width": 794, "height": 1123}, device_scale_factor=2)
        await page.goto(shell_url, wait_until="networkidle")
        await page.evaluate("() => document.fonts.ready")
        await page.emulate_media(media="print")

        for no, clinic_name, director, salutation, road_addr, detail_addr, tel in CLINICS:
            sheets_html = "".join(render_sheet_html(clinic_name, road_addr, detail_addr, tel, p) for p in PRODUCTS)
            await page.evaluate("(html) => { document.getElementById('mount').innerHTML = html; }", sheets_html)
            await page.wait_for_timeout(100)

            metrics = await page.evaluate("""() => Array.from(document.querySelectorAll('.a4-sheet')).map(s => ({
                sh: s.scrollHeight, ch: s.clientHeight
            }))""")
            for idx_m, m in enumerate(metrics):
                if m["sh"] > m["ch"] + 2:
                    overflow_issues.append((no, clinic_name, idx_m + 1, m))

            pdf_name = f"{no:02d}_{safe_filename(clinic_name)}_3종알림판.pdf"
            pdf_path = PER_CLINIC_DIR / pdf_name
            await page.pdf(
                path=str(pdf_path),
                format="A4",
                print_background=True,
                margin={"top": "0mm", "right": "0mm", "bottom": "0mm", "left": "0mm"},
                prefer_css_page_size=True,
            )

            pages_cnt = len(PdfReader(str(pdf_path)).pages)
            if pages_cnt != 3:
                overflow_issues.append((no, clinic_name, "PDF_PAGES", pages_cnt))
            writer.append(str(pdf_path))

            checklist_rows.append({
                "순번": f"{no:02d}",
                "병원명": clinic_name,
                "원장님": director,
                "원장님_표기": salutation,
                "도로명주소": road_addr,
                "상세주소": detail_addr,
                "알림판_대표전화": tel,
                "PDF페이지수": pages_cnt,
                "개별PDF파일": pdf_name,
            })
            print(f"[{no:02d}/{len(CLINICS)}] {clinic_name} ({tel}) -> {pages_cnt}p | metrics={metrics}")

        await browser.close()

    shell_path.unlink(missing_ok=True)

    master_pdf = OUT_DIR / "00_전체_3개병원_9페이지_통합인쇄용.pdf"
    with open(master_pdf, "wb") as f:
        writer.write(f)
    master_pages = len(PdfReader(str(master_pdf)).pages)

    csv_path = OUT_DIR / "00_3개병원_발송리스트_연락처검수표.csv"
    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(checklist_rows[0].keys()))
        w.writeheader()
        w.writerows(checklist_rows)

    print(f"\n=== DONE ===")
    print(f"Master PDF: {master_pdf} -> {master_pages} pages")
    print(f"Checklist CSV: {csv_path}")
    print(f"Overflow/Page Issues: {overflow_issues}")


if __name__ == "__main__":
    asyncio.run(build_all())
