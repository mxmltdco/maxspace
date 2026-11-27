import os
import re
from urllib.parse import unquote

def audit():
    if not os.path.exists("index.html"):
        print("index.html not found!")
        return

    with open("index.html", "r", encoding="utf-8", errors="ignore") as f:
        html = f.read()

    print(f"index.html read: {len(html)} bytes, {len(html.splitlines())} lines")

    # 1. Stylesheets & link tags
    css_links = re.findall(r'<link[^>]+href=["\']([^"\']+)["\']', html, re.I)
    print(f"\n--- Checking {len(css_links)} <link> tags ---")
    for link in css_links:
        if link.startswith(('http://', 'https://', '//', 'data:')):
            continue
        clean_path = link.split('?')[0].split('#')[0]
        exists = os.path.exists(clean_path)
        status = "OK" if exists else "MISSING"
        print(f"  [{status}] Link: {link} -> local: {clean_path}")

    # 2. Scripts
    scripts = re.findall(r'<script[^>]+src=["\']([^"\']+)["\']', html, re.I)
    print(f"\n--- Checking {len(scripts)} <script> tags ---")
    for s in scripts:
        if s.startswith(('http://', 'https://', '//', 'data:')):
            continue
        clean_path = s.split('?')[0].split('#')[0]
        exists = os.path.exists(clean_path)
        status = "OK" if exists else "MISSING"
        print(f"  [{status}] Script: {s} -> local: {clean_path}")

    # 3. Media
    media = re.findall(r'<(?:img|source)[^>]+src=["\']([^"\']+)["\']', html, re.I)
    data_srcs = re.findall(r'data-src=["\']([^"\']+)["\']', html, re.I)
    bg_images = re.findall(r'url\(["\']?([^"\'\)]+)["\']?\)', html, re.I)
    all_media = set(media + data_srcs + bg_images)
    missing_media = []
    found_media = 0
    for m in all_media:
        if m.startswith(('http://', 'https://', '//', 'data:', '#')):
            continue
        clean_path = unquote(m.split('?')[0].split('#')[0])
        if os.path.exists(clean_path):
            found_media += 1
        else:
            missing_media.append((m, clean_path))

    print(f"\n--- Media & Asset Check ---")
    print(f"  Found media/assets: {found_media}")
    print(f"  Missing media/assets: {len(missing_media)}")
    for raw, path in missing_media:
        print(f"    [MISSING] {raw} (looked at: {path})")

    # 4. Check all anchor links
    anchors = re.findall(r'<a[^>]+href=["\']([^"\']+)["\']', html, re.I)
    print(f"\n--- Checking {len(anchors)} <a> tags ---")
    missing_pages = set()
    for a in set(anchors):
        if a.startswith(('http://', 'https://', '//', 'mailto:', 'tel:', '#', 'javascript:')):
            continue
        clean_path = unquote(a.split('?')[0].split('#')[0])
        if clean_path and not os.path.exists(clean_path):
            missing_pages.add(a)
    print(f"  Missing internal page links ({len(missing_pages)}):")
    for mp in missing_pages:
        print(f"    [BROKEN LINK] {mp}")

if __name__ == "__main__":
    audit()
