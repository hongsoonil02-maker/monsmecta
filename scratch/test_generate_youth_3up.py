import os, pathlib, shutil
from playwright.sync_api import sync_playwright
import pymupdf

labels_dir = os.path.abspath("public/assets/labels")
desktop_dir = r"C:\Users\master\Desktop\몬스멕타_인쇄소전달용_85x40mm"
scratch_dir = os.path.abspath("scratch/youth_3up_test")
os.makedirs(scratch_dir, exist_ok=True)
os.makedirs(desktop_dir, exist_ok=True)

TARGETS = [
    ("01_monsmecta_original_youth.html", "몬스멕타 오리지널", "01_monsmecta_original_youth_30ml_3up.pdf", "01_몬스멕타_유스_30ml_3구_A4실측.pdf"),
    ("02_monsmecta_hepamax_youth.html", "몬스멕타 헤파맥스", "02_monsmecta_hepamax_youth_30ml_3up.pdf", "02_몬스멕타_헤파맥스_유스_30ml_3구_A4실측.pdf"),
    ("03_monsmecta_renal_youth.html", "몬스멕타 레날디톡스", "03_monsmecta_renal_youth_30ml_3up.pdf", "03_몬스멕타_레날디톡스_유스_30ml_3구_A4실측.pdf"),
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    for html_name, prod_title, pdf_en, pdf_ko in TARGETS:
        page = browser.new_page(viewport={"width": 1280, "height": 1400})
        html_path = pathlib.Path(os.path.join(labels_dir, html_name)).resolve().as_uri()
        page.goto(f"{html_path}?size=30")
        page.wait_for_timeout(400)
        
        # Inject 3-up layout
        page.evaluate(f"""() => {{
            if (typeof setSize === 'function') setSize('30');
            if (typeof setPaper === 'function') setPaper('a4');
            
            const titleEl = document.querySelector('.a4-header-guide h2');
            if (titleEl) {{
                titleEl.textContent = '[30ml 실물 테스트용] {prod_title} 유스 3구 실측 라벨 (좌측 7mm + 중간 7mm + 우측 3mm 접착 = 총 101×42mm × 3개)';
            }}
            
            const originalCropBox = document.querySelector('.crop-marks-box');
            if (!originalCropBox) return;
            
            const container = document.createElement('div');
            container.className = 'multi-label-print-container';
            container.style.display = 'flex';
            container.style.flexDirection = 'column';
            container.style.alignItems = 'center';
            container.style.gap = '8mm';
            container.style.marginTop = '2mm';
            container.style.width = '100%';
            
            for (let i = 1; i <= 3; i++) {{
                const itemWrap = document.createElement('div');
                itemWrap.style.display = 'flex';
                itemWrap.style.flexDirection = 'column';
                itemWrap.style.alignItems = 'center';
                
                const tag = document.createElement('div');
                tag.style.textAlign = 'center';
                tag.style.fontSize = '7.5pt';
                tag.style.fontWeight = '700';
                tag.style.color = '#64748b';
                tag.style.marginBottom = '1.5mm';
                tag.textContent = '▼ 테스트 라벨 #' + i + ' ({prod_title} 유스 / 좌 7 + 중 7 + 우 3 = 총 101×42mm)';
                
                const clone = originalCropBox.cloneNode(true);
                clone.style.margin = '0 auto';
                
                itemWrap.appendChild(tag);
                itemWrap.appendChild(clone);
                container.appendChild(itemWrap);
            }}
            
            originalCropBox.parentNode.replaceChild(container, originalCropBox);
            
            const header = document.querySelector('.a4-header-guide');
            if (header) {{
                header.style.marginBottom = '3mm';
            }}
            const cutInst = document.querySelector('.a4-cut-instructions');
            if (cutInst) {{
                cutInst.style.marginTop = '4mm';
                cutInst.style.fontSize = '7.5pt';
            }}
        }}""")
        page.wait_for_timeout(300)
        page.emulate_media(media="print")
        page.wait_for_timeout(200)
        
        target_pdf_path = os.path.join(labels_dir, pdf_en)
        page.pdf(
            path=target_pdf_path,
            format="A4",
            print_background=True,
            margin={"top": "0mm", "bottom": "0mm", "left": "0mm", "right": "0mm"}
        )
        print(f"Generated PDF: {target_pdf_path}")
        
        # Verify with pymupdf
        doc = pymupdf.open(target_pdf_path)
        page_count = len(doc)
        print(f"[{prod_title}] Page count: {page_count}")
        page0 = doc[0]
        pix = page0.get_pixmap(dpi=150)
        preview_png = os.path.join(scratch_dir, f"{html_name[:2]}_preview_page.png")
        pix.save(preview_png)
        print(f"Saved preview: {preview_png}")
        doc.close()
        
        # Copy to desktop and ko alias
        shutil.copyfile(target_pdf_path, os.path.join(labels_dir, pdf_ko))
        shutil.copyfile(target_pdf_path, os.path.join(desktop_dir, pdf_en))
        shutil.copyfile(target_pdf_path, os.path.join(desktop_dir, pdf_ko))
        
        page.close()
    browser.close()

