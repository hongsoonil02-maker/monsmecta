with open('scripts/generate_all_30ml_labels.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Hepamax 수채화 레드 적용
old_h = '''        "neon": "#fb923c",
        "neon_sub": "#fdba74",
        "neon_pale": "#ffedd5",
        "border": "#f97316",
        "bg_gradient": "linear-gradient(135deg, #2a1408 0%, #1a0c05 50%, #100703 100%)",
        "top_bar": "linear-gradient(90deg, #f97316, #fb923c, #fed7aa, #f97316)",'''

new_h = '''        "neon": "#fb7185",
        "neon_sub": "#f43f5e",
        "neon_pale": "#ffe4e6",
        "border": "#f43f5e",
        "bg_gradient": "radial-gradient(circle at 25% 20%, rgba(251, 113, 133, 0.7) 0%, transparent 50%), radial-gradient(circle at 80% 75%, rgba(225, 29, 72, 0.75) 0%, transparent 60%), radial-gradient(circle at 50% 50%, rgba(190, 18, 60, 0.85) 0%, transparent 75%), linear-gradient(145deg, #4c0519 0%, #29030d 50%, #150106 100%)",
        "top_bar": "linear-gradient(90deg, #e11d48, #fb7185, #ffe4e6, #e11d48)",'''

# Urinary (Renal Detox) 수채화 블루 적용
old_u = '''        "neon": "#38bdf8",
        "neon_sub": "#7dd3fc",
        "neon_pale": "#e0f2fe",
        "border": "#0284c7",
        "bg_gradient": "linear-gradient(135deg, #0b2642 0%, #06192d 50%, #03101e 100%)",
        "top_bar": "linear-gradient(90deg, #0284c7, #38bdf8, #bae6fd, #0284c7)",'''

new_u = '''        "neon": "#38bdf8",
        "neon_sub": "#60a5fa",
        "neon_pale": "#e0f2fe",
        "border": "#0ea5e9",
        "bg_gradient": "radial-gradient(circle at 25% 20%, rgba(56, 189, 248, 0.7) 0%, transparent 50%), radial-gradient(circle at 80% 75%, rgba(37, 99, 235, 0.75) 0%, transparent 60%), radial-gradient(circle at 50% 50%, rgba(29, 78, 216, 0.85) 0%, transparent 75%), linear-gradient(145deg, #0c2a55 0%, #061730 50%, #020a17 100%)",
        "top_bar": "linear-gradient(90deg, #0284c7, #38bdf8, #e0f2fe, #0284c7)",'''

if old_h in content:
    content = content.replace(old_h, new_h)
    print("Hepamax updated to Watercolor Red.")
else:
    print("WARNING: old_h not found!")

if old_u in content:
    content = content.replace(old_u, new_u)
    print("Urinary updated to Watercolor Blue.")
else:
    print("WARNING: old_u not found!")

with open('scripts/generate_all_30ml_labels.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Saved scripts/generate_all_30ml_labels.py")

