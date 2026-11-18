import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

log_path = r'C:\Users\master\.gemini\antigravity\brain\b503ae54-9087-4bc8-b92e-b96bde473f4a\.system_generated\logs\transcript_full.jsonl'
with open(log_path, 'r', encoding='utf-8', errors='ignore') as f:
    lines = f.readlines()

print('Total lines in transcript_full:', len(lines))
for i in range(len(lines)-1, max(-1, len(lines)-10), -1):
    d = json.loads(lines[i])
    c = d.get('content', '')
    print(f"Line {i}: source={d.get('source')} type={d.get('type')} content_len={len(c)}")
    if d.get('type') == 'USER_INPUT':
        print("  User snippet:", repr(c[:100]))
