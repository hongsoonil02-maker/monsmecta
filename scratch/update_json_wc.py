import json

with open('public/assets/labels/all_11_products_data.json', 'r', encoding='utf-8') as f:
    products = json.load(f)

# 02 헤파맥스 (index 1) - 수채화 레드
products[1]['colors'] = {
    'deep': '#4c0519',
    'deep_2': '#6b0724',
    'deep_3': '#29030d',
    'emerald': '#e11d48',
    'mint': '#fecdd3',
    'lime': '#fb7185',
    'cream': '#fff1f2',
    'peach': '#ffe4e6',
    'coral': '#f43f5e',
    'ink': '#150106'
}

# 03 레날 디톡스 (index 2) - 수채화 블루
products[2]['colors'] = {
    'deep': '#0c2a55',
    'deep_2': '#123e7e',
    'deep_3': '#061730',
    'emerald': '#0284c7',
    'mint': '#bae6fd',
    'lime': '#38bdf8',
    'cream': '#f0f9ff',
    'peach': '#e0f2fe',
    'coral': '#0ea5e9',
    'ink': '#020a17'
}

with open('public/assets/labels/all_11_products_data.json', 'w', encoding='utf-8') as f:
    json.dump(products, f, ensure_ascii=False, indent=2)

print("all_11_products_data.json updated successfully with watercolor colors.")

