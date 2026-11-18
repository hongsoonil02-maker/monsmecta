with open('scripts/build_all_100ml_tight_labels.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('/* --- 100ml SPECIFIC TIGHT LAYOUT --- */')
if pos == -1:
    pos = text.find('.label-sheet')
    pos = text.find('.label-sheet', pos + 30)

print(text[pos:pos+2500])
