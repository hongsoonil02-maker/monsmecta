with open('scripts/build_all_100ml_tight_labels.py', 'r', encoding='utf-8') as f:
    content = f.read()

# wc_grid_rules 복원
old_var_def = '''    neon = p["neon"]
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

orig_var_def = '''    neon = p["neon"]
    neon_sub = p.get("neon_sub", neon)
    neon_pale = p.get("neon_pale", "#ffffff")
    border = p["border"]
    bg_gradient = p["bg_gradient"]
    top_bar = p["top_bar"]'''

old_grid_css = '''        .grid-overlay {{
            position: absolute;
            inset: 0;
            {wc_grid_rules}
            pointer-events: none;
            z-index: 1;
        }}'''

orig_grid_css = '''        .grid-overlay {{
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

if old_var_def in content and old_grid_css in content:
    content = content.replace(old_var_def, orig_var_def)
    content = content.replace(old_grid_css, orig_grid_css)
    print("build_all_100ml_tight_labels.py restored grid overlay successfully.")
else:
    print("WARNING: old_var_def or old_grid_css not found!")

with open('scripts/build_all_100ml_tight_labels.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Saved scripts/build_all_100ml_tight_labels.py")

