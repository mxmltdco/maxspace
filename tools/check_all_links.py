import re
import os

with open('index.html', 'r', encoding='utf-8', errors='ignore') as f:
    html = f.read()

hrefs = re.findall(r'<a[^>]+href=["\']([^"\']+)["\']', html, re.I)
print(f"Total <a> tags: {len(hrefs)}")
unique_hrefs = sorted(set(hrefs))
for h in unique_hrefs:
    status = ""
    if h == "/" or h == "":
        status = "HOME"
    elif h.startswith('#'):
        elem_id = h.lstrip('#')
        found = f'id="{elem_id}"' in html or f"id='{elem_id}'" in html
        status = "ID FOUND" if found else "BROKEN ANCHOR ID"
    elif h.startswith(('http://', 'https://', 'mailto:', 'tel:', 'javascript:')):
        status = "EXTERNAL"
    else:
        clean = h.split('?')[0].split('#')[0].strip('/')
        exists = os.path.exists(clean) if clean else True
        status = "FILE EXISTS" if exists else "BROKEN FILE LINK"
    print(f"  [{status}] {h}")
