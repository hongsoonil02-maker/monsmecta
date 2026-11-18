import os, sys, pathlib
from playwright.sync_api import sync_playwright
import pymupdf

sys.stdout.reconfigure(encoding='utf-8')

LABELS_DIR = pathlib.Path("public/assets/labels").resolve()
ARTIFACT_DIR = pathlib.Path(r"C:\Users\master\.gemini\antigravity\brain\cacb210e-6377-4186-9128-20025d75e8f6")
DESKTOP_DIR = pathlib.Path(r"C:\Users\master\Desktop\몬스멕타_인쇄소전달용_85x40mm")

with sync_playwright() as p:
    browser = p.chromium.launch()
    
    # 1. Capture 01 youth 30ml
    page = browser.new_page(viewport={"width": 1280, "height": 1000}, device_scale_factor=3)
    uri = (LABELS_DIR / "01_monsmecta_original_youth.html").as_uri()
    page.goto(f"{uri}?size=30")
    page.wait_for_timeout(300)
    
    # Sticker element snapshot
    label_el = page.locator(".sticker")
    label_el.screenshot(path=str(ARTIFACT_DIR / "final_01_youth_30ml_full.png"))
    
    # Right column (back label) snapshot
    right_el = page.locator(".col-right")
    right_el.screenshot(path=str(ARTIFACT_DIR / "final_01_youth_30ml_back.png"))
    
    # Ingredients box snapshot (circles 1~5)
    ing_el = page.locator(".ing")
    ing_el.screenshot(path=str(ARTIFACT_DIR / "final_01_youth_30ml_ing_circles.png"))
    
    # Dosage & Warning & Meta box snapshot
    back_boxes_el = page.locator(".legal")
    back_boxes_el.screenshot(path=str(ARTIFACT_DIR / "final_01_youth_30ml_legal.png"))
    
    # 2. Capture 02 hepamax 30ml & 03 renal 30ml
    for code, fname in [("02", "02_monsmecta_hepamax_youth.html"), ("03", "03_monsmecta_renal_youth.html")]:
        uri_code = (LABELS_DIR / fname).as_uri()
        page.goto(f"{uri_code}?size=30")
        page.wait_for_timeout(300)
        page.locator(".sticker").screenshot(path=str(ARTIFACT_DIR / f"final_{code}_youth_30ml_full.png"))
        page.locator(".col-right").screenshot(path=str(ARTIFACT_DIR / f"final_{code}_youth_30ml_back.png"))
    
    # 3. Capture 100ml size snapshot for 01
    page.goto(f"{uri}?size=100")
    page.wait_for_timeout(300)
    page.locator(".sticker").screenshot(path=str(ARTIFACT_DIR / "final_01_youth_100ml_full.png"))
    page.locator(".col-right").screenshot(path=str(ARTIFACT_DIR / "final_01_youth_100ml_back.png"))
    
    page.close()
    browser.close()

# 4. Render PDF page 1 for 01 and 00 combo
for pdf_name, out_img in [
    ("01_monsmecta_original_youth_30ml_3up.pdf", "final_01_youth_3up_pdf_preview.png"),
    ("00_monsmecta_youth_30ml_3up_combo.pdf", "final_00_combo_3up_pdf_preview.png")
]:
    pdf_path = DESKTOP_DIR / pdf_name
    doc = pymupdf.open(str(pdf_path))
    page = doc[0]
    pix = page.get_pixmap(dpi=200)
    pix.save(str(ARTIFACT_DIR / out_img))
    doc.close()

print("All screenshots and PDF previews successfully rendered to artifacts!")
