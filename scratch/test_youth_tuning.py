import pathlib
from playwright.sync_api import sync_playwright

test_css = """
body.size-30 .col-left {
  top: 0.800mm !important;
  bottom: 0.800mm !important;
}
body.size-30 .tag {
  font-size: 1.380mm !important;
  padding: 0.300mm 1.500mm !important;
  margin-bottom: 0.180mm !important;
}
body.size-30 .title-orig {
  font-size: 6.000mm !important;
  margin-bottom: 0.150mm !important;
}
body.size-30 .title-under {
  width: 15.000mm !important;
  height: 0.600mm !important;
  margin-bottom: 0.250mm !important;
}
body.size-30 .sub-orig {
  font-size: 1.500mm !important;
}
body.size-30 .brand-sub-main {
  font-size: 4.100mm !important;
}
body.size-30 .brand-sub-name {
  font-size: 3.200mm !important;
  margin-top: 0.080mm !important;
}
body.size-30 .title-under-sub {
  width: 10.000mm !important;
  height: 0.600mm !important;
  margin: 0.150mm 0 0.250mm !important;
}
body.size-30 .brand-sub-en {
  font-size: 1.200mm !important;
}
body.size-30 .fx {
  margin-top: 0.350mm !important;
}
body.size-30 .fx-tab {
  top: -1.200mm !important;
  font-size: 1.220mm !important;
  padding: 0.220mm 1.200mm !important;
}
body.size-30 .fx-card {
  padding: 1.150mm 1.050mm 0.700mm !important;
  gap: 0.320mm !important;
}
body.size-30 .fx-item {
  font-size: 1.360mm !important;
  gap: 0.650mm !important;
}
body.size-30 .chk {
  width: 1.550mm !important;
  height: 1.550mm !important;
  font-size: 0.980mm !important;
}
body.size-30 .ing {
  padding: 0.500mm 0.850mm 0.400mm !important;
}
body.size-30 .ing-h {
  padding-bottom: 0.180mm !important;
  margin-bottom: 0.200mm !important;
}
body.size-30 .ing-h .ti {
  font-size: 1.260mm !important;
}
body.size-30 .ing-h .ref {
  font-size: 1.000mm !important;
  padding: 0.180mm 0.850mm !important;
}
body.size-30 .row {
  gap: 0.500mm !important;
  margin-bottom: 0.100mm !important;
}
body.size-30 .no {
  width: 1.320mm !important;
  height: 1.320mm !important;
  font-size: 0.900mm !important;
}
body.size-30 .rm-name {
  font-size: 1.150mm !important;
}
body.size-30 .rm-val {
  font-size: 1.180mm !important;
}
body.size-30 .rn {
  font-size: 0.880mm !important;
  margin-top: 0.060mm !important;
}
body.size-30 .pack {
  padding: 0.480mm 2.100mm !important;
  font-size: 1.520mm !important;
  margin-bottom: 0.080mm !important;
}
"""

files = [
    ("01", "public/assets/labels/01_monsmecta_original_youth.html"),
    ("02", "public/assets/labels/02_monsmecta_hepamax_youth.html"),
    ("03", "public/assets/labels/03_monsmecta_renal_youth.html"),
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    for num, rel_path in files:
        page = browser.new_page(viewport={"width": 1280, "height": 1200})
        uri = pathlib.Path(rel_path).resolve().as_uri()
        page.goto(f"{uri}?size=30")
        page.add_style_tag(content=test_css)
        page.wait_for_timeout(300)
        
        info = page.evaluate("""() => {
            const colLeft = document.querySelector('.col-left');
            const colRight = document.querySelector('.col-right');
            return {
                lDiff: colLeft ? colLeft.scrollHeight - colLeft.clientHeight : 0,
                rDiff: colRight ? colRight.scrollHeight - colRight.clientHeight : 0,
                lSh: colLeft ? colLeft.scrollHeight : 0,
                lCh: colLeft ? colLeft.clientHeight : 0,
            };
        }""")
        print(f"[{num}] lDiff: {info['lDiff']:+2d} (sh={info['lSh']}, ch={info['lCh']}) | rDiff: {info['rDiff']:+2d}")
        page.close()
    browser.close()

