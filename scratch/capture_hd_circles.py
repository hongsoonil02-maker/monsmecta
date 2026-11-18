import pathlib
from playwright.sync_api import sync_playwright

uri = pathlib.Path("public/assets/labels/01_monsmecta_original_youth.html").resolve().as_uri()

with sync_playwright() as p:
    browser = p.chromium.launch()
    # High DPI rendering
    page = browser.new_page(viewport={"width": 1280, "height": 1200}, device_scale_factor=4)
    page.goto(f"{uri}?size=30")
    page.wait_for_timeout(400)
    
    ing = page.query_selector(".ing-body-30")
    if ing:
        ing.screenshot(path="scratch/current_ing_30_hd.png")
        print("Saved scratch/current_ing_30_hd.png")
    browser.close()

