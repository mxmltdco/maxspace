import re

with open('index.html', 'r', encoding='utf-8', errors='ignore') as f:
    lines = f.readlines()

targets = ['"loader"', '"services"', '"cookies"', '"projects"', '"privacy"', '/img/icons/globe']
for i, line in enumerate(lines):
    for t in targets:
        if t in line:
            print(f"Line {i+1}: {line.strip()[:140]}")
