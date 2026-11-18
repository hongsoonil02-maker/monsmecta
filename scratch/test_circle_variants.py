import pathlib
from playwright.sync_api import sync_playwright

uri = pathlib.Path("public/assets/labels/01_monsmecta_original_youth.html").resolve().as_uri()

variants = [
    ("test_A_pretendard_padded", """
        body.size-30 .row { display: flex !important; align-items: flex-start !important; gap: 0.550mm !important; }
        body.size-30 .no {
            width: 1.550mm !important;
            height: 1.550mm !important;
            min-width: 1.550mm !important;
            min-height: 1.550mm !important;
            flex: 0 0 1.550mm !important;
            border-radius: 50% !important;
            font-size: 0.880mm !important;
            font-weight: 900 !important;
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            text-align: center !important;
            line-height: 1 !important;
            padding-top: 0.120mm !important;
            margin-top: 0.080mm !important;
        }
    """),
    ("test_B_outfit", """
        body.size-30 .row { display: flex !important; align-items: flex-start !important; gap: 0.550mm !important; }
        body.size-30 .no {
            font-family: 'Outfit', sans-serif !important;
            width: 1.550mm !important;
            height: 1.550mm !important;
            min-width: 1.550mm !important;
            min-height: 1.550mm !important;
            flex: 0 0 1.550mm !important;
            border-radius: 50% !important;
            font-size: 0.950mm !important;
            font-weight: 900 !important;
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            text-align: center !important;
            line-height: 1 !important;
            margin-top: 0.080mm !important;
        }
    """),
    ("test_C_outfit_tuned", """
        body.size-30 .row { display: flex !important; align-items: flex-start !important; gap: 0.550mm !important; }
        body.size-30 .no {
            font-family: 'Outfit', sans-serif !important;
            width: 1.550mm !important;
            height: 1.550mm !important;
            min-width: 1.550mm !important;
            min-height: 1.550mm !important;
            flex: 0 0 1.550mm !important;
            border-radius: 50% !important;
            font-size: 0.920mm !important;
            font-weight: 900 !important;
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            text-align: center !important;
            line-height: 1 !important;
            padding-top: 0.060mm !important;
            margin-top: 0.080mm !important;
        }
    """),
    ("test_D_svg_badge", """
        /* Test with SVG or grid */
        body.size-30 .row { display: flex !important; align-items: flex-start !important; gap: 0.550mm !important; }
        body.size-30 .no {
            font-family: 'Outfit', 'Pretendard', sans-serif !important;
            width: 1.600mm !important;
            height: 1.600mm !important;
            min-width: 1.600mm !important;
            min-height: 1.600mm !important;
            flex: 0 0 1.600mm !important;
            border-radius: 50% !important;
            font-size: 0.950mm !important;
            font-weight: 900 !important;
            display: grid !important;
            place-items: center !important;
            line-height: 1 !important;
            margin-top: 0.050mm !important;
        }
    """)
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    for name, css in variants:
        page = browser.new_page(viewport={"width": 1280, "height": 1200}, device_scale_factor=4)
        page.goto(f"{uri}?size=30")
        page.add_style_tag(content=css)
        page.wait_for_timeout(300)
        
        ing = page.query_selector(".ing-body-30")
        if ing:
            out_path = f"scratch/{name}.png"
            ing.screenshot(path=out_path)
            print(f"Captured {out_path}")
        page.close()
    browser.close()

