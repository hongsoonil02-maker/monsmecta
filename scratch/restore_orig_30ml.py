with open('scripts/generate_all_30ml_labels.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Hepamax 원래 오렌지로 복원
old_h = '''        "neon": "#fb7185",
        "neon_sub": "#f43f5e",
        "neon_pale": "#ffe4e6",
        "border": "#f43f5e",
        "bg_gradient": "radial-gradient(circle at 25% 20%, rgba(251, 113, 133, 0.7) 0%, transparent 50%), radial-gradient(circle at 80% 75%, rgba(225, 29, 72, 0.75) 0%, transparent 60%), radial-gradient(circle at 50% 50%, rgba(190, 18, 60, 0.85) 0%, transparent 75%), linear-gradient(145deg, #4c0519 0%, #29030d 50%, #150106 100%)",
        "top_bar": "linear-gradient(90deg, #e11d48, #fb7185, #ffe4e6, #e11d48)",'''

orig_h = '''        "neon": "#ea580c",
        "neon_sub": "#fb923c",
        "neon_pale": "#fed7aa",
        "border": "#c2410c",
        "bg_gradient": "linear-gradient(135deg, #3d1406 0%, #230b02 50%, #150601 100%)",
        "top_bar": "linear-gradient(90deg, #c2410c, #ea580c, #fed7aa, #c2410c)",'''

# Urinary (Renal Detox) 원래 블루로 복원
old_u = '''        "neon": "#38bdf8",
        "neon_sub": "#60a5fa",
        "neon_pale": "#e0f2fe",
        "border": "#0ea5e9",
        "bg_gradient": "radial-gradient(circle at 25% 20%, rgba(56, 189, 248, 0.7) 0%, transparent 50%), radial-gradient(circle at 80% 75%, rgba(37, 99, 235, 0.75) 0%, transparent 60%), radial-gradient(circle at 50% 50%, rgba(29, 78, 216, 0.85) 0%, transparent 75%), linear-gradient(145deg, #0c2a55 0%, #061730 50%, #020a17 100%)",
        "top_bar": "linear-gradient(90deg, #0284c7, #38bdf8, #e0f2fe, #0284c7)",'''

orig_u = '''        "neon": "#3b82f6",
        "neon_sub": "#60a5fa",
        "neon_pale": "#bfdbfe",
        "border": "#2563eb",
        "bg_gradient": "linear-gradient(135deg, #0b203d 0%, #06152a 50%, #030c18 100%)",
        "top_bar": "linear-gradient(90deg, #1d4ed8, #3b82f6, #93c5fd, #1d4ed8)",'''

if old_h in content:
    content = content.replace(old_h, orig_h)
    print("Hepamax restored to original Orange.")
else:
    print("WARNING: old_h not found!")

if old_u in content:
    content = content.replace(old_u, orig_u)
    print("Urinary restored to original Blue.")
else:
    print("WARNING: old_u not found!")

with open('scripts/generate_all_30ml_labels.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Saved scripts/generate_all_30ml_labels.py")

