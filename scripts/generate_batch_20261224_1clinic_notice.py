import asyncio
import csv
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import generate_batch_20261223_2clinics_notices as base
import pymupdf
from playwright.async_api import async_playwright

OUT_DIR = ROOT / "output" / "20261224_신규샘플_대학동물병원_알림판"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# 2026-12-24 신규 샘플 발송 대상 1개 동물병원
CLINICS = [
    # (no, hospital_name, director, director_salutation, road_addr, detail_addr, poster_tel, mobile_tel)
    (
        1,
        "대학동물병원",
        "조은홍",
        "조은홍 원장님 귀하",
        "경기도 용인시 수지구 문인로39번길 3-1",
        "(풍덕천동)",
        "031-261-8277",
        "010-6346-6959",
    ),
]


async def build_all():
    shell_path = OUT_DIR / "_shell.html"
    shell_path.write_text(base.BASE_HTML_SHELL, encoding="utf-8")
    shell_url = shell_path.resolve().as_uri()

    qa_dir = pathlib.Path(
        r"C:\Users\master\.gemini\antigravity\brain\932d03b2-aa8e-4d41-93d4-ce21efa459e2\scratch\verify_20261224_daehak"
    )
    qa_dir.mkdir(parents=True, exist_ok=True)

    checklist_rows = []
    overflow_issues = []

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
            await page.wait_for_timeout(100)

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
                    txt = pg.get_text()
                    bad = [w for w in ("한국아그로", "파보겔") if w in txt]
                    print(
                        f"  Page {i+1}: {pg.rect.width:.1f}x{pg.rect.height:.1f} "
                        f"clinic={'대학동물병원' in txt} tel={tel in txt} "
                        f"snj={'에스앤제이동물병원' in txt} bad={bad}"
                    )
                    pg.get_pixmap(dpi=130).save(qa_dir / f"page_{i+1}.png")

            checklist_rows.append({
                "순번": f"{no:02d}",
                "병원명": clinic_name,
                "원장님": director,
                "원장님_표기": salutation,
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

    csv_path = OUT_DIR / "00_1개병원_발송리스트_연락처검수표.csv"
    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(checklist_rows[0].keys()))
        w.writeheader()
        w.writerows(checklist_rows)

    print(f"\n=== DONE ===")
    print(f"PDF: {OUT_DIR / '01_대학동물병원_3종알림판.pdf'}")
    print(f"CSV: {csv_path}")
    print(f"Overflow/Page Issues: {overflow_issues}")


if __name__ == "__main__":
    asyncio.run(build_all())
