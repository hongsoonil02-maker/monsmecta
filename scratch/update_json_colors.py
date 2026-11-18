import json

with open('public/assets/labels/all_11_products_data.json', 'r', encoding='utf-8') as f:
    products = json.load(f)

# 02 헤파맥스 (index 1)
products[1]['colors'] = {
    'deep': '#2a1408',
    'deep_2': '#42200c',
    'deep_3': '#1a0c05',
    'emerald': '#f97316',
    'mint': '#ffedd5',
    'lime': '#fb923c',
    'cream': '#fffaf5',
    'peach': '#fed7aa',
    'coral': '#ea580c',
    'ink': '#100703'
}

# 03 레날 디톡스 (index 2)
products[2]['colors'] = {
    'deep': '#0b2642',
    'deep_2': '#0f3861',
    'deep_3': '#06192d',
    'emerald': '#0284c7',
    'mint': '#e0f2fe',
    'lime': '#38bdf8',
    'cream': '#f0f9ff',
    'peach': '#bae6fd',
    'coral': '#0369a1',
    'ink': '#03101e'
}

with open('public/assets/labels/all_11_products_data.json', 'w', encoding='utf-8') as f:
    json.dump(products, f, ensure_ascii=False, indent=2)

print("all_11_products_data.json updated successfully.")

