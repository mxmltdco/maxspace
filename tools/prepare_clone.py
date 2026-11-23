import urllib.request
import os
import json

# 1. Download favicon
try:
    req = urllib.request.Request("https://base44.com/logo_v2.svg", headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as resp:
        svg_data = resp.read()
        with open("favicon.svg", "wb") as f:
            f.write(svg_data)
        print("Downloaded favicon.svg successfully")
except Exception as e:
    print("Favicon download error:", e)

# 2. Create manifest.json
manifest = {
    "name": "MAXSPACE | Creative Technology Studio",
    "short_name": "MAXSPACE",
    "description": "Creative technology for services and products through innovation and development.",
    "start_url": "/",
    "display": "standalone",
    "background_color": "#0a0a0a",
    "theme_color": "#0a0a0a",
    "icons": [
        {
            "src": "/favicon.svg",
            "sizes": "any",
            "type": "image/svg+xml"
        }
    ]
}
with open("manifest.json", "w", encoding="utf-8") as f:
    json.dump(manifest, f, indent=2)
print("Created manifest.json")

# 3. Create index.html
with open("index_source.html", "r", encoding="utf-8") as f:
    html = f.read()

# Update favicon link to local
html = html.replace('https://base44.com/logo_v2.svg', '/favicon.svg')

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)
print("Created index.html")

# 4. Create vercel.json for deployment
vercel_config = {
    "rewrites": [
        { "source": "/(.*)", "destination": "/index.html" }
    ]
}
with open("vercel.json", "w", encoding="utf-8") as f:
    json.dump(vercel_config, f, indent=2)
print("Created vercel.json")

# 5. Create _redirects for Netlify / Cloudflare Pages
with open("_redirects", "w", encoding="utf-8") as f:
    f.write("/* /index.html 200\n")
print("Created _redirects")
