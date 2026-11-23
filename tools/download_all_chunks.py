import urllib.request
import urllib.parse
import os
import re
import json

BASE_URL = 'https://maxspace-mu.vercel.app'
ASSETS_DIR = 'assets'
MEDIA_DIR = 'assets/media'

os.makedirs(ASSETS_DIR, exist_ok=True)
os.makedirs(MEDIA_DIR, exist_ok=True)

# List of discovered chunks from previous run
initial_chunks = [
    "TranslationsPreview-BtKJmlFG.js",
    "refresh-cw-C6uRHoo1.js",
    "hammer-K8jSp_0R.js",
    "trending-up-DMYbgbJJ.js",
    "users-BLroo_ZE.js",
    "calendar-BHQ4dt9o.js",
    "Platforms-DTz9bQb7.js",
    "file-text-J3AfZgM8.js",
    "star-BDJ4pPQa.js",
    "LanguageSelector-FyMYdDZO.js",
    "Dashboard-CrEOPwuG.js",
    "network-8Omiw9FW.js",
    "input-SuNccQxL.js",
    "pageSEO-DTm-NLXv.js",
    "database-CqWWHiQ4.js",
    "Business-DAjk0GBc.js",
    "ServicesSection-gaY3uGx6.js",
    "Privacy-BiIET-IW.js",
    "PageHero-DIjUr88_.js",
    "index-DhW9GJsn.js",
    "credit-card-DLCzTR2F.js",
    "arrow-right-CboU7GkV.js",
    "map-pin-wV5_1-8s.js",
    "PortfolioAdvisor-mjHd79jA.js",
    "PortfolioAdvisorButton-C32Ko161.js",
    "button-DTKrFkVz.js",
    "SupabaseTableBrowser-CLaa20KV.js",
    "rocket-mf9Mw7XO.js",
    "Cookies-lYve8ObP.js",
    "Start-DZDhZ0fq.js",
    "SupabaseDashboard-BhPz4eKn.js",
    "ContactSection-Cts-PPYe.js",
    "ContentCreatorPlatform-FfwGEMov.js",
    "StatsBar-CNvNSyps.js",
    "SupabaseProjects-y3qXG4p0.js",
    "Contact-DDfgVvvk.js",
    "Process-BOF4AHu2.js",
    "shopping-bag-DO2MVCYR.js",
    "chart-column-JQtGTZf7.js",
    "activity-D71QkqXY.js",
    "briefcase--V0a44xT.js",
    "arrow-left-BgMGieMH.js",
    "circle-alert-C1t4lDdQ.js",
    "languages-tFRR3wHf.js",
    "BusinessDirectoryPlatform-ybZuVl5k.js",
    "useMetaTags-DABWBYUD.js",
    "chevron-left-BeWTNYe0.js",
    "circle-check-big-DuXg-O5Y.js",
    "globe-BxMcHH62.js",
    "download-BDB_sFzX.js",
    "send-CpceDrC5.js",
    "InteriorRenovationPlatform-CzpvY2I8.js",
    "layers-D8m39nfh.js",
    "info-B5ug0G94.js",
    "message-square-C436r0i9.js",
    "BlogPostDetail-BKTulRxy.js",
    "Blog-DYReEHr4.js",
    "CookieBanner-BmvYukts.js",
    "Terms-C0t3jvM2.js",
    "EventsManagementPlatform-BDrKhlo9.js",
    "SectionLabel-vrPXUS4y.js",
    "external-link-B-JK9zrO.js",
    "ProjectDetail-5F5exRp2.js",
    "Services-ByC63uY7.js",
    "Footer-BnG9Ids7.js",
    "BusinessSection-Cr7GRIAp.js",
    "PlatformNavbar-BGq52xxM.js",
    "CorporateIntranetPlatform-Drw1WNEz.js",
    "BlogSection-CnrKqCUb.js",
    "plus--5heM2ct.js",
    "clock-CPqHeR-Q.js",
    "VideoStreamingPlatform-xuBXvL7G.js",
    "chevron-up-C6iYbPRu.js",
    "zap-rCJL-VZF.js",
    "chevron-right-CelCC1yW.js",
    "StudioChat-DuQO4MHm.js",
    "shield-6CNqZsFO.js",
    "circle-check-CBWoKUrn.js",
    "building-2-CcyUIhL7.js",
    "PlatformsSection-BpKIrjw5.js",
    "PerformanceLabProposal-BIUUwmSQ.js",
    "loader-circle-z21WGe6a.js",
    "video-qQP9qYdC.js",
    "MusicStreamingPlatform-C0lBqa9c.js",
    "dollar-sign-CezJNd-E.js",
    "music-D0QVL5TY.js",
    "ProcessSection-CO8lRN-E.js",
    "PortfolioSection-CqweDChL.js",
    "search-2KJ2NQzc.js",
    "CTABanner-CL1Rdw5Y.js",
    "index-Dl-YW0GX.js",
    "sparkles-DNIhHHBA.js",
    "Projects-CdeQV4Ot.js",
    "image-BgVDdPyW.js",
    "smartphone--t0GOVsi.js"
]

to_download = set(initial_chunks)
downloaded = set()
new_media = set()

while to_download:
    chunk = to_download.pop()
    if chunk in downloaded:
        continue
    downloaded.add(chunk)
    
    local_path = os.path.join(ASSETS_DIR, chunk)
    url = f"{BASE_URL}/assets/{chunk}"
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as resp:
            data = resp.read()
            with open(local_path, 'wb') as f:
                f.write(data)
            print(f"Downloaded chunk: {chunk} ({len(data)} bytes)")

            # Check if this file references any more chunks or media
            text = data.decode('utf-8', errors='ignore')
            
            # Additional JS/CSS assets
            found_assets = re.findall(r'["\'/]([a-zA-Z0-9_\-]+\.(?:js|css))["\']', text)
            for fa in found_assets:
                if fa not in downloaded and not fa.startswith('gtag') and not fa.startswith('gtm'):
                    to_download.add(fa)

            # Additional media
            found_media = re.findall(r'https?://[^\s"\'`<>]+?\.(?:png|jpg|jpeg|webp|svg|gif|mp4|webm|woff2|woff|ttf)', text, re.I)
            for fm in found_media:
                new_media.add(fm)

    except Exception as e:
        print(f"Failed to download {chunk}: {e}")

print(f"\nAll chunks downloaded: {len(downloaded)} files.")
print(f"Checking {len(new_media)} media files...")

for m in sorted(new_media):
    parsed = urllib.parse.urlparse(m)
    filename = os.path.basename(parsed.path)
    if not filename:
        continue
    local_path = os.path.join(MEDIA_DIR, filename)
    if os.path.exists(local_path):
        continue
    try:
        req = urllib.request.Request(m, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as resp:
            data = resp.read()
            with open(local_path, 'wb') as f:
                f.write(data)
            print(f"Downloaded media: {filename} ({len(data)} bytes)")
    except Exception as e:
        print(f"Failed media {m}: {e}")

print("\nDone downloading all assets!")
