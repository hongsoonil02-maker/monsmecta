with open('scripts/build_all_100ml_tight_labels.py', 'r', encoding='utf-8') as f:
    content = f.read()

# grid overlay 치환
target_code = '''        .grid-overlay {{
            position: absolute;
            inset: 0;
            opacity: 0.08;
            background-image: 
                linear-gradient({neon} 1px, transparent 1px),
                linear-gradient(90deg, {neon} 1px, transparent 1px);
            background-size: 3.0mm 3.0mm;
            pointer-events: none;
            z-index: 1;
        }}'''

replacement_code = '''        .grid-overlay {{
            position: absolute;
            inset: 0;
            {wc_grid_rules}
            pointer-events: none;
            z-index: 1;
        }}'''

# render_tight_100ml_label_html 안에서 wc_grid_rules 정의
var_def = '''    neon = p["neon"]
    neon_sub = p.get("neon_sub", neon)
    neon_pale = p.get("neon_pale", "#ffffff")
    border = p["border"]
    bg_gradient = p["bg_gradient"]
    top_bar = p["top_bar"]'''

var_replacement = '''    neon = p["neon"]
    neon_sub = p.get("neon_sub", neon)
    neon_pale = p.get("neon_pale", "#ffffff")
    border = p["border"]
    bg_gradient = p["bg_gradient"]
    top_bar = p["top_bar"]

    if "radial-gradient" in bg_gradient:
        wc_grid_rules = """opacity: 0.35;
            background-image: 
                radial-gradient(ellipse at 25% 35%, rgba(255, 255, 255, 0.12) 0%, transparent 50%),
                radial-gradient(ellipse at 75% 65%, rgba(255, 255, 255, 0.08) 0%, transparent 60%);
            mix-blend-mode: overlay;"""
    else:
        wc_grid_rules = f"""opacity: 0.08;
            background-image: 
                linear-gradient({neon} 1px, transparent 1px),
                linear-gradient(90deg, {neon} 1px, transparent 1px);
            background-size: 3.0mm 3.0mm;"""'''

if target_code in content and var_def in content:
    content = content.replace(var_def, var_replacement)
    content = content.replace(target_code, replacement_code)
    print("build_all_100ml_tight_labels.py updated with dynamic watercolor overlay!")
else:
    print("WARNING: target_code or var_def not found in builder!")

with open('scripts/build_all_100ml_tight_labels.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Saved scripts/build_all_100ml_tight_labels.py")

