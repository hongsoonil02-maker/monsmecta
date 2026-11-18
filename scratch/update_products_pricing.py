import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open('src/data/products.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace prices with supply_price and retail_price
# 1. monsmecta
old_m = "    price: 7000,"
new_m = """    price: 7700,
    supply_price: 7700,
    retail_price: 15000,"""

# 2. hepamax
old_h = "    price: 8000,"
new_h = """    price: 8800,
    supply_price: 8800,
    retail_price: 17000,"""

# 3. urinary (renal detox)
old_u = "    price: 10000,"
new_u = """    price: 11000,
    supply_price: 11000,
    retail_price: 22000,"""

if old_m in content and old_h in content and old_u in content:
    content = content.replace(old_m, new_m)
    content = content.replace(old_h, new_h)
    content = content.replace(old_u, new_u)
    with open('src/data/products.js', 'w', encoding='utf-8') as f:
        f.write(content)
    print("src/data/products.js updated successfully with supply_price & retail_price!")
else:
    print("WARNING: target price strings not found!")

