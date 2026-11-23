import urllib.request
import json
import os
import re

# Check node/npm/other runtimes in PATH or common dirs
paths = os.environ.get('PATH', '').split(os.pathsep)
print('Looking for runtimes in common locations:')
for p in paths:
    for name in ['node.exe', 'npm.cmd', 'bun.exe', 'deno.exe']:
        full = os.path.join(p, name)
        if os.path.exists(full):
            print(f'Found: {full}')

prefixes = [
    r'C:\Program Files\nodejs',
    r'C:\Program Files (x86)\nodejs',
    os.path.expanduser('~\\AppData\\Roaming\\npm'),
    os.path.expanduser('~\\AppData\\Local\\Programs'),
    os.path.expanduser('~\\.nvm'),
    os.path.expanduser('~\\.fnm'),
    os.path.expanduser('~\\.bun'),
]
for prefix in prefixes:
    if os.path.exists(prefix):
        print(f'Exists prefix: {prefix}')
        for root, dirs, files in os.walk(prefix):
            for f in files:
                if f in ['node.exe', 'npm.cmd', 'bun.exe', 'deno.exe']:
                    print(f'  Found binary: {os.path.join(root, f)}')

# Fetch target site
url = 'https://maxspace-mu.vercel.app/'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'})
try:
    with urllib.request.urlopen(req) as resp:
        content = resp.read().decode('utf-8', errors='replace')
        print(f'HTTP Status: {resp.status}')
        print(f'Content Length: {len(content)}')
        with open('index_source.html', 'w', encoding='utf-8') as f:
            f.write(content)
        title = re.search(r'<title>(.*?)</title>', content, re.I)
        print('Title:', title.group(1) if title else 'None')
        scripts = re.findall(r'<script[^>]*src=[\'"]([^\'"]+)[\'"]', content, re.I)
        print('Scripts count:', len(scripts))
        for s in scripts:
            print('  script:', s)
        links = re.findall(r'<link[^>]*href=[\'"]([^\'"]+)[\'"]', content, re.I)
        print('Links count:', len(links))
        for l in links:
            print('  link:', l)
except Exception as e:
    print('Fetch error:', e)
