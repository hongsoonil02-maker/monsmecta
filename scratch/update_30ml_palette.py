with open('scripts/generate_all_30ml_labels.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Hepamax 색상 변경
old_hepamax = '''        "neon": "#ea580c",
        "neon_sub": "#fb923c",
        "neon_pale": "#fed7aa",
        "border": "#c2410c",
        "bg_gradient": "linear-gradient(135deg, #3d1406 0%, #230b02 50%, #150601 100%)",
        "top_bar": "linear-gradient(90deg, #c2410c, #ea580c, #fed7aa, #c2410c)",'''

new_hepamax = '''        "neon": "#fb923c",
        "neon_sub": "#fdba74",
        "neon_pale": "#ffedd5",
        "border": "#f97316",
        "bg_gradient": "linear-gradient(135deg, #2a1408 0%, #1a0c05 50%, #100703 100%)",
        "top_bar": "linear-gradient(90deg, #f97316, #fb923c, #fed7aa, #f97316)",'''

# Urinary (Renal Detox) 색상 변경
old_urinary = '''        "neon": "#3b82f6",
        "neon_sub": "#60a5fa",
        "neon_pale": "#bfdbfe",
        "border": "#2563eb",
        "bg_gradient": "linear-gradient(135deg, #0b203d 0%, #06152a 50%, #030c18 100%)",
        "top_bar": "linear-gradient(90deg, #1d4ed8, #3b82f6, #93c5fd, #1d4ed8)",'''

new_urinary = '''        "neon": "#38bdf8",
        "neon_sub": "#7dd3fc",
        "neon_pale": "#e0f2fe",
        "border": "#0284c7",
        "bg_gradient": "linear-gradient(135deg, #0b2642 0%, #06192d 50%, #03101e 100%)",
        "top_bar": "linear-gradient(90deg, #0284c7, #38bdf8, #bae6fd, #0284c7)",'''

if old_hepamax in content:
    content = content.replace(old_hepamax, new_hepamax)
    print("Hepamax colors replaced successfully.")
else:
    print("WARNING: old_hepamax not found!")

if old_urinary in content:
    content = content.replace(old_urinary, new_urinary)
    print("Urinary colors replaced successfully.")
else:
    print("WARNING: old_urinary not found!")

with open('scripts/generate_all_30ml_labels.py', 'w', encoding='utf-8') as f:
    f.write(content)
print("File updated.")

