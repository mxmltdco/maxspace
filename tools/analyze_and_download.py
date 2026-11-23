import re
import os
import urllib.request
import urllib.parse

def main():
    with open('assets/index-DH7Y4IIF.js', 'r', encoding='utf-8') as f:
        js = f.read()

    # Search for all chunk files
    chunk_pattern = r'[\'"/]([a-zA-Z0-9_\-]+\.js)[\'"]'
    chunks = set(re.findall(chunk_pattern, js))
    print("Potential chunk references in JS:")
    base = 'https://maxspace-mu.vercel.app'
    for c in chunks:
        if c != 'index-DH7Y4IIF.js' and not c.startswith('gtag') and not c.startswith('gtm'):
            url = f"{base}/assets/{c}"
            try:
                req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req) as resp:
                    print(f"  FOUND CHUNK: {c} ({resp.status})")
            except Exception:
                pass

    # Look for React router routes or page definitions
    print("\nLooking for routes:")
    route_matches = re.findall(r'path:\s*["\']([^"\']+)["\']', js)
    print("  Paths:", set(route_matches))

    # Look for page names / components
    page_matches = re.findall(r'["\'](home|about|contact|services|projects|blog|terms|privacy)["\']', js, re.I)
    print("  Page keywords:", set(page_matches))

    # Look for all media URLs in JS and CSS
    all_media = set()
    # In JS:
    media_pattern = r'https?://[^\s"\'`<>]+?\.(?:png|jpg|jpeg|webp|svg|gif|mp4|webm|woff2|woff|ttf)'
    for m in re.findall(media_pattern, js, re.I):
        all_media.add(m)
    
    # In CSS:
    if os.path.exists('assets/index-CtoshJyd.css'):
        with open('assets/index-CtoshJyd.css', 'r', encoding='utf-8') as f:
            css = f.read()
        for m in re.findall(media_pattern, css, re.I):
            all_media.add(m)

    print(f"\nTotal media files found ({len(all_media)}):")
    for m in sorted(all_media):
        print("  ", m)

    # Let's download all media files into local assets directory
    os.makedirs('assets/media', exist_ok=True)
    media_map = {}
    for m in sorted(all_media):
        parsed = urllib.parse.urlparse(m)
        filename = os.path.basename(parsed.path)
        if not filename:
            filename = 'asset_' + str(hash(m))
        local_path = os.path.join('assets/media', filename)
        try:
            req = urllib.request.Request(m, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req) as resp:
                data = resp.read()
                with open(local_path, 'wb') as mf:
                    mf.write(data)
                print(f"Downloaded: {filename} ({len(data)} bytes)")
                media_map[m] = f"/assets/media/{filename}"
        except Exception as e:
            print(f"Failed to download {m}: {e}")

    with open('media_map.json', 'w', encoding='utf-8') as f:
        json.dump(media_map, f, indent=2)

if __name__ == '__main__':
    main()
