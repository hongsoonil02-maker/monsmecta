import os
from playwright.sync_api import sync_playwright

output_dir = r"C:\Users\master\.gemini\antigravity\brain\cacb210e-6377-4186-9128-20025d75e8f6"
labels_dir = r"C:\Users\master\monsmecta_landing\public\assets\labels"

test_items = [
    ("01_monsmecta_original_label_claude.html", "preview_claude_01_original_100ml.png", "100"),
    ("01_monsmecta_original_label_claude.html", "preview_claude_01_original_30ml.png", "30"),
    ("02_monsmecta_hepamax_label_claude.html", "preview_claude_02_hepamax_100ml.png", "100"),
    ("03_monsmecta_renal_label_claude.html", "preview_claude_03_renal_100ml.png", "100"),
    ("10_monsmecta_probiotics_label_claude.html", "preview_claude_10_probiotics_100ml.png", "100"),
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    for fname, out_png, size in test_items:
        page = browser.new_page(device_scale_factor=2)
        fpath = os.path.abspath(os.path.join(labels_dir, fname))
        page.goto(f"file:///{fpath}?size={size}")
        page.wait_for_timeout(1000)
        
        # take screenshot of #card-white
        card = page.locator("#card-white .label-sheet")
        out_path = os.path.join(output_dir, out_png)
        card.screenshot(path=out_path)
        print(f"Captured: {out_png}")
        page.close()
    browser.close()
print("All sample screenshots captured successfully!")

