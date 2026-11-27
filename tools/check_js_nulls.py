import re

with open('js/app.js', 'r', encoding='utf-8', errors='ignore') as f:
    lines = f.readlines()

print(f"js/app.js has {len(lines)} lines")

for i, line in enumerate(lines):
    # Check for direct calls on querySelector like querySelector(...).something
    m = re.search(r'document\.(?:querySelector|getElementById)\([^)]+\)\.[a-zA-Z]', line)
    if m:
        print(f"Line {i+1}: {line.strip()[:100]}")
