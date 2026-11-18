import os
import sys

# scratch script to test exact 100ml label with watercolor styling
scripts_dir = r"c:\Users\master\monsmecta_landing\scripts"
sys.path.insert(0, scripts_dir)

from generate_all_30ml_labels import PRODUCTS
from statutory_effects_db import STATUTORY_EFFECTS_BY_ID

# Prepare watercolor test definitions
wc_hepamax = {
    "neon": "#f43f5e",
    "neon_sub": "#fb7185",
    "neon_pale": "#ffe4e6",
    "border": "#e11d48",
    "bg_gradient": "radial-gradient(ellipse at 15% 20%, rgba(244, 63, 94, 0.45) 0%, transparent 55%), radial-gradient(ellipse at 85% 75%, rgba(225, 29, 72, 0.5) 0%, transparent 60%), radial-gradient(circle at 50% 50%, rgba(159, 18, 57, 0.65) 0%, transparent 75%), linear-gradient(135deg, #2b0610 0%, #1a0309 50%, #0d0104 100%)",
    "top_bar": "linear-gradient(90deg, #be123c, #f43f5e, #fecdd3, #be123c)"
}

wc_renal = {
    "neon": "#38bdf8",
    "neon_sub": "#60a5fa",
    "neon_pale": "#e0f2fe",
    "border": "#0284c7",
    "bg_gradient": "radial-gradient(ellipse at 15% 20%, rgba(56, 189, 248, 0.45) 0%, transparent 55%), radial-gradient(ellipse at 85% 75%, rgba(37, 99, 235, 0.55) 0%, transparent 60%), radial-gradient(circle at 50% 50%, rgba(29, 78, 216, 0.65) 0%, transparent 75%), linear-gradient(135deg, #071933 0%, #040e1f 50%, #020712 100%)",
    "top_bar": "linear-gradient(90deg, #1d4ed8, #0ea5e9, #bae6fd, #1d4ed8)"
}

print("Watercolor palettes ready.")

