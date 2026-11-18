from playwright.sync_api import sync_playwright
import pathlib

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 1000})
    
    # 1. 02 modern
    page.goto(pathlib.Path("public/assets/labels/02_monsmecta_hepamax_modern.html").resolve().as_uri() + "?size=100")
    page.wait_for_timeout(200)
    hero = page.query_selector('.hero')
    if hero:
        hero.screenshot(path="scratch/hero_02_modern.png")
    col_l = page.query_selector('.col-left')
    if col_l:
        col_l.screenshot(path="scratch/col_02_modern.png")

    # 2. 03 modern
    page.goto(pathlib.Path("public/assets/labels/03_monsmecta_renal_modern.html").resolve().as_uri() + "?size=100")
    page.wait_for_timeout(200)
    hero = page.query_selector('.hero')
    if hero:
        hero.screenshot(path="scratch/hero_03_modern.png")
    col_l = page.query_selector('.col-left')
    if col_l:
        col_l.screenshot(path="scratch/col_03_modern.png")

    # 3. 02 100ml label
    page.goto(pathlib.Path("public/assets/labels/02_몬스멕타_헤파맥스_100ml_라벨.html").resolve().as_uri())
    page.wait_for_timeout(200)
    hero = page.query_selector('#card-dark .hero-section')
    if hero:
        hero.screenshot(path="scratch/hero_02_100ml.png")
    col_l = page.query_selector('#card-dark .col-left')
    if col_l:
        col_l.screenshot(path="scratch/col_02_100ml.png")

    # 4. 03 100ml label
    page.goto(pathlib.Path("public/assets/labels/03_몬스멕타_레날_디톡스_100ml_라벨.html").resolve().as_uri())
    page.wait_for_timeout(200)
    hero = page.query_selector('#card-dark .hero-section')
    if hero:
        hero.screenshot(path="scratch/hero_03_100ml.png")
    col_l = page.query_selector('#card-dark .col-left')
    if col_l:
        col_l.screenshot(path="scratch/col_03_100ml.png")

    browser.close()
    print("Screenshots taken!")

