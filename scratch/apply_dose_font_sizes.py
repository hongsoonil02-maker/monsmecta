# -*- coding: utf-8 -*-
import re

# 1. Update public/assets/labels/generate_all_11_modern_labels.py
path_modern = r"public/assets/labels/generate_all_11_modern_labels.py"
with open(path_modern, "r", encoding="utf-8") as f:
    text = f.read()

# size-100
text = re.sub(
    r'body\.size-100 \.dose-t \{\{ font-size: [^;]+; font-weight: 900; display: flex; align-items: baseline; gap: [^;]+; white-space: nowrap; \}\}',
    'body.size-100 .dose-t {{ font-size: 1.260mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.350mm; white-space: nowrap; }}',
    text
)
text = re.sub(
    r'body\.size-100 \.dose-t span:first-child \{\{ font-size: [^;]+; font-weight: 900; \}\}',
    'body.size-100 .dose-t span:first-child {{ font-size: 1.300mm; font-weight: 900; }}',
    text
)
text = re.sub(
    r'body\.size-100 \.dose-opt \{\{ font-size: [^;]+; font-weight: 700; color: #4b5563; \}\}',
    'body.size-100 .dose-opt {{ font-size: 1.020mm; font-weight: 700; color: #4b5563; }}',
    text
)

# size-30
text = re.sub(
    r'body\.size-30 \.dose-t \{\{ font-size: [^;]+; font-weight: 900; display: flex; align-items: baseline; gap: [^;]+; white-space: nowrap; \}\}',
    'body.size-30 .dose-t {{ font-size: 0.900mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.220mm; white-space: nowrap; }}',
    text
)
text = re.sub(
    r'body\.size-30 \.dose-t span:first-child \{\{ font-size: [^;]+; font-weight: 900; \}\}',
    'body.size-30 .dose-t span:first-child {{ font-size: 0.920mm; font-weight: 900; }}',
    text
)
text = re.sub(
    r'body\.size-30 \.dose-opt \{\{ font-size: [^;]+; font-weight: 700; color: #4b5563; \}\}',
    'body.size-30 .dose-opt {{ font-size: 0.760mm; font-weight: 700; color: #4b5563; }}',
    text
)

with open(path_modern, "w", encoding="utf-8") as f:
    f.write(text)
print("Updated generate_all_11_modern_labels.py")

# 2. Update public/assets/labels/01_monsmecta_original_youth.html
path_youth = r"public/assets/labels/01_monsmecta_original_youth.html"
with open(path_youth, "r", encoding="utf-8") as f:
    text = f.read()

# size-100
text = re.sub(
    r'body\.size-100 \.dose-t \{ font-size: [^;]+; font-weight: 900; display: flex; align-items: baseline; gap: [^;]+; white-space: nowrap; \}',
    'body.size-100 .dose-t { font-size: 1.260mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.350mm; white-space: nowrap; }',
    text
)
text = re.sub(
    r'body\.size-100 \.dose-t span:first-child \{ font-size: [^;]+; font-weight: 900; \}',
    'body.size-100 .dose-t span:first-child { font-size: 1.300mm; font-weight: 900; }',
    text
)
text = re.sub(
    r'body\.size-100 \.dose-opt \{ font-size: [^;]+; font-weight: 700; color: #4b5563; \}',
    'body.size-100 .dose-opt { font-size: 1.020mm; font-weight: 700; color: #4b5563; }',
    text
)

# size-30
text = re.sub(
    r'body\.size-30 \.dose-t \{ font-size: [^;]+; font-weight: 900; display: flex; align-items: baseline; gap: [^;]+; white-space: nowrap; \}',
    'body.size-30 .dose-t { font-size: 0.900mm; font-weight: 900; display: flex; align-items: baseline; gap: 0.220mm; white-space: nowrap; }',
    text
)
text = re.sub(
    r'body\.size-30 \.dose-t span:first-child \{ font-size: [^;]+; font-weight: 900; \}',
    'body.size-30 .dose-t span:first-child { font-size: 0.920mm; font-weight: 900; }',
    text
)
text = re.sub(
    r'body\.size-30 \.dose-opt \{ font-size: [^;]+; font-weight: 700; color: #4b5563; \}',
    'body.size-30 .dose-opt { font-size: 0.760mm; font-weight: 700; color: #4b5563; }',
    text
)

with open(path_youth, "w", encoding="utf-8") as f:
    f.write(text)
print("Updated 01_monsmecta_original_youth.html")

