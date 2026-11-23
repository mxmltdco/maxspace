import urllib.request
import re
import os
import json

base = 'https://maxspace-mu.vercel.app'
os.makedirs('assets', exist_ok=True)

# 1. Download JS and CSS
for asset in ['/assets/index-DH7Y4IIF.js', '/assets/index-CtoshJyd.css']:
    filename = asset.lstrip('/')
    req = urllib.request.Request(base + asset, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req) as resp:
            data = resp.read()
            with open(filename, 'wb') as f:
                f.write(data)
            print(f'Downloaded {filename}: {len(data)} bytes')
    except Exception as e:
        print(f'Error downloading {asset}: {e}')

# 2. Analyze JS
if os.path.exists('assets/index-DH7Y4IIF.js'):
    with open('assets/index-DH7Y4IIF.js', 'r', encoding='utf-8', errors='ignore') as f:
        js = f.read()

    # Find media / assets
    pattern = r'["\'`]([^"\'`\s]+\.(?:png|jpg|jpeg|svg|webp|gif|mp4|webm|woff2|woff|ttf|json|glb|gltf))["\'`]'
    matches = set(re.findall(pattern, js, re.IGNORECASE))
    print(f'\nFound {len(matches)} asset references in JS:')
    for m in sorted(matches):
        print('  JS asset:', m)

    # Find external URLs / API endpoints / routes
    url_pattern = r'["\'`](https?://[^"\'`\s]+)["\'`]'
    urls = set(re.findall(url_pattern, js))
    print(f'\nFound {len(urls)} URLs in JS:')
    for u in sorted(urls):
        print('  URL:', u)

# 3. Analyze CSS
if os.path.exists('assets/index-CtoshJyd.css'):
    with open('assets/index-CtoshJyd.css', 'r', encoding='utf-8', errors='ignore') as f:
        css = f.read()
    css_urls = set(re.findall(r'url\s*\(\s*[\'"]?([^\'")]+)[\'"]?\s*\)', css))
    print(f'\nFound {len(css_urls)} URLs in CSS:')
    for u in sorted(css_urls):
        print('  CSS URL:', u)

# 4. Check system for node/npm
print('\nChecking system tools:')
for tool in ['node', 'npm', 'npx', 'yarn', 'pnpm', 'bun']:
    result = os.popen(f'where.exe {tool} 2>nul').read().strip()
    if result:
        print(f'  {tool}: {result}')
    else:
        print(f'  {tool}: not found')
