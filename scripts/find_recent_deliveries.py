import os, datetime

targets = []
for root, dirs, files in os.walk(r'C:\Users\master'):
    if any(k in root for k in ['AppData', '.git', 'node_modules', '.gemini']): 
        continue
    for f in files:
        if any(w in f for w in ['우체국', '택배', '샘플', '송장', '발송', '등기', '1022', '10.22', '10_22']):
            p = os.path.join(root, f)
            try:
                mtime = datetime.datetime.fromtimestamp(os.path.getmtime(p))
                if mtime.month in [9, 10, 11] and mtime.year == 2026:
                    targets.append((mtime, p))
            except Exception:
                pass

targets.sort(key=lambda x: x[0], reverse=True)
for mt, p in targets[:30]:
    print(mt.strftime("%Y-%m-%d %H:%M"), '|', p)
