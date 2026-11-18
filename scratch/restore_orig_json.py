import json

with open('public/assets/labels/all_11_products_data.json', 'r', encoding='utf-8') as f:
    products = json.load(f)

# 02 헤파맥스 (index 1) - 원래 딥 오렌지
products[1]['colors'] = {
    'deep': '#381e05',
    'deep_2': '#542d07',
    'deep_3': '#241202',
    'emerald': '#d97706',
    'mint': '#fed7aa',
    'lime': '#fbbf24',
    'cream': '#fff6e3',
    'peach': '#ffc9a3',
    'coral': '#e8553b',
    'ink': '#2e1502'
}

# 03 레날 디톡스 (index 2) - 원래 딥 블루
products[2]['colors'] = {
    'deep': '#0b203d',
    'deep_2': '#1e1645',
    'deep_3': '#06152a',
    'emerald': '#2563eb',
    'mint': '#bfdbfe',
    'lime': '#60a5fa',
    'cream': '#eff6ff',
    'peach': '#dbeafe',
    'coral': '#3b82f6',
    'ink': '#030a17'
}

with open('public/assets/labels/all_11_products_data.json', 'w', encoding='utf-8') as f:
    json.dump(products, f, ensure_ascii=False, indent=2)

print("all_11_products_data.json restored to original Orange and Blue colors.")

