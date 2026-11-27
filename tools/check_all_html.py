import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]
print(f"Auditing {len(html_files)} HTML files...")

for hf in html_files:
    with open(hf, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    # 1. Missing links
    css_links = re.findall(r'<link[^>]+href=["\']([^"\']+)["\']', content, re.I)
    for l in css_links:
        if l.startswith(('http://', 'https://', '//', 'data:')):
            continue
        clean = l.split('?')[0].split('#')[0].strip('/')
        if clean and not os.path.exists(clean):
            print(f"[{hf}] Missing link/css: {l}")

    # 2. Missing scripts
    scripts = re.findall(r'<script[^>]+src=["\']([^"\']+)["\']', content, re.I)
    for s in scripts:
        if s.startswith(('http://', 'https://', '//', 'data:')):
            continue
        clean = s.split('?')[0].split('#')[0].strip('/')
        if clean and not os.path.exists(clean):
            print(f"[{hf}] Missing script: {s}")

    # 3. Missing local images
    imgs = re.findall(r'<(?:img|source)[^>]+src=["\']([^"\']+)["\']', content, re.I)
    for im in set(imgs):
        if im.startswith(('http://', 'https://', '//', 'data:')):
            continue
        clean = im.split('?')[0].split('#')[0].strip('/')
        if clean and not os.path.exists(clean):
            print(f"[{hf}] Missing img: {im}")
