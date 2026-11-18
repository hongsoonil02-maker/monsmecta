import os, sys, re
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

# We can test by dynamically updating generate_all_11_modern_labels.py or testing via script first
generator_path = "public/assets/labels/generate_all_11_modern_labels.py"
with open(generator_path, "r", encoding="utf-8") as f:
    gen_code = f.read()

# Let's inspect where .front-head should be added in HTML template
print("Checking HTML template around col-left in generator...")
idx = gen_code.find('<div class="col-left">')
print(gen_code[idx:idx+500])

