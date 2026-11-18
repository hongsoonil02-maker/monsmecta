import os
from playwright.sync_api import sync_playwright

output_dir = r"C:\Users\master\.gemini\antigravity\brain\cacb210e-6377-4186-9128-20025d75e8f6"
labels_dir = r"C:\Users\master\monsmecta_landing\public\assets\labels"

test_items = [
    ("02_monsmecta_hepamax_label_claude.html", "preview_identity_02_hepamax_gold.png"),
    ("03_monsmecta_renal_label_claude.html", "preview_identity_03_renal_indigo.png"),
    ("04_monsmecta_cancercare_label_claude.html", "preview_identity_04_cancercare_purple.png"),
    ("05_monsmecta_coldzero_label_claude.html", "preview_identity_05_coldzero_cyan.png"),
    ("06_monsmecta_skincare_label_claude.html", "preview_identity_06_skincare_pink.png"),
    ("07_monsmecta_heartcare_label_claude.html", "preview_identity_07_heartcare_red.png"),
    ("09_monsmecta_powerase_label_claude.html", "preview_identity_09_powerase_orange.png"),
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    for fname, out_png in test_items:
        page = browser.new_page(device_scale_factor=2)
        fpath = os.path.abspath(os.path.join(labels_dir, fname))
        page.goto(f"file:///{fpath}?size=100")
        page.wait_for_timeout(1000)
        card = page.locator("#card-white .label-sheet")
        out_path = os.path.join(output_dir, out_png)
        card.screenshot(path=out_path)
        print(f"Captured: {out_png}")
        page.close()
    browser.close()
print("All colorful identity previews captured successfully!")

