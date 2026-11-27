import re

with open('css/plugins.css', 'r', encoding='utf-8', errors='ignore') as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if re.search(r'url\s*\(\s*["\']?/(?:img|fonts)/', line):
        print(f"Line {i+1}: {line.strip()[:100]}")
