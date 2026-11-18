import os, sys, pathlib
from playwright.sync_api import sync_playwright
import fitz # PyMuPDF

sys.stdout.reconfigure(encoding='utf-8')

ARTIFACT_DIR = r"C:\Users\master\.gemini\antigravity\brain\cacb210e-6377-4186-9128-20025d75e8f6"
LABELS_DIR = "public/assets/labels"
DESKTOP_DIR = r"C:\Users\master\Desktop\몬스멕타_인쇄소전달용_85x40mm"

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 900})

    # 1. 01 Original Youth 30ml
    page.goto(pathlib.Path(os.path.join(LABELS_DIR, "01_monsmecta_original_youth.html")).resolve().as_uri() + "?size=30")
    page.wait_for_timeout(300)
    sheet = page.query_selector(".label-sheet")
    if sheet:
        sheet.screenshot(path=os.path.join(ARTIFACT_DIR, "preview_youth_01_original_30ml_updated.png"))

    # 2. 02 Hepamax Youth 30ml (Deep Orange)
    page.goto(pathlib.Path(os.path.join(LABELS_DIR, "02_monsmecta_hepamax_youth.html")).resolve().as_uri() + "?size=30")
    page.wait_for_timeout(300)
    sheet = page.query_selector(".label-sheet")
    if sheet:
        sheet.screenshot(path=os.path.join(ARTIFACT_DIR, "preview_youth_02_hepamax_deep_orange_30ml.png"))

    # 3. 03 Renal Detox Youth 30ml (Deep Blue)
    page.goto(pathlib.Path(os.path.join(LABELS_DIR, "03_monsmecta_renal_youth.html")).resolve().as_uri() + "?size=30")
    page.wait_for_timeout(300)
    sheet = page.query_selector(".label-sheet")
    if sheet:
        sheet.screenshot(path=os.path.join(ARTIFACT_DIR, "preview_youth_03_renal_deep_blue_30ml.png"))

    # 4. 01 100ml Tight Label (White & Dark)
    page.goto(pathlib.Path(os.path.join(LABELS_DIR, "01_몬스멕타_100ml_라벨.html")).resolve().as_uri())
    page.wait_for_timeout(300)
    white_sheet = page.query_selector("#card-white .label-sheet")
    if white_sheet:
        white_sheet.screenshot(path=os.path.join(ARTIFACT_DIR, "preview_100ml_01_white_updated.png"))

    browser.close()

# 5. Render 1 page of 3-up combo PDF as image
combo_pdf = os.path.join(DESKTOP_DIR, "00_몬스멕타_유스_30ml_3구_혼합_A4실측.pdf")
if os.path.exists(combo_pdf):
    doc = fitz.open(combo_pdf)
    page = doc[0]
    pix = page.get_pixmap(dpi=150)
    pix.save(os.path.join(ARTIFACT_DIR, "preview_youth_3up_combo_desktop_pdf.png"))
    doc.close()

print("Screenshots and PDF renders captured successfully!")

