with open('src/App.jsx', 'r', encoding='utf-8') as f:
    lines = f.readlines()

in_return = False
for i, l in enumerate(lines):
    if 'return (' in l or 'return(' in l:
        in_return = True
    if in_return:
        print(f"{i+1}: {l}", end="")

