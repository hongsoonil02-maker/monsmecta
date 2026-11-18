with open('scripts/build_all_100ml_tight_labels.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('#card-white')
while pos != -1:
    print(text[pos:pos+500])
    print("="*40)
    pos = text.find('#card-white', pos + 1)

