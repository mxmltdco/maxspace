import os
import re

css_files = [
    'css/loaders/loader.css',
    'css/plugins.css',
    'css/main.css',
    'css/cookie-notice.min.css'
]

for cf in css_files:
    if not os.path.exists(cf):
        print(f"CSS MISSING: {cf}")
        continue
    with open(cf, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    urls = re.findall(r'url\s*\(\s*["\']?([^"\'\)\s]+)["\']?\s*\)', content)
    missing = []
    found = 0
    css_dir = os.path.dirname(cf)
    for u in set(urls):
        if u.startswith(('data:', 'http://', 'https://', '//', '#')):
            continue
        clean = u.split('?')[0].split('#')[0]
        # Resolve relative to CSS directory
        rel_path = os.path.normpath(os.path.join(css_dir, clean))
        if os.path.exists(rel_path):
            found += 1
        else:
            missing.append((u, rel_path))
    print(f"{cf}: Found {found} assets, Missing {len(missing)}")
    for raw, resolved in missing:
        print(f"  [MISSING in {cf}] {raw} -> resolved: {resolved}")
