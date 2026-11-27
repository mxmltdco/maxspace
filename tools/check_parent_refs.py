import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]
print(f"Checking {len(html_files)} root HTML files for ../ references...")

for hf in html_files:
    with open(hf, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    refs = re.findall(r'(?:href|src)=["\'](\.\./[^"\']+)["\']', content)
    if refs:
        print(f"[{hf}] has {len(refs)} references with '../':")
        for r in refs[:5]:
            print(f"   {r}")
