import os
import re

changes = []

# 1. Fix index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

orig_html = html

# Fix leading slash on globe icon
html = html.replace('src="/img/icons/globe-svgrepo-com.svg"', 'src="img/icons/globe-svgrepo-com.svg"')

# Fix video poster and ogv source
html = html.replace('poster="video/1920x1080_video3.mp4"', '')
html = html.replace('src="video/1920x1080_video.ogv"', 'src="video/1920x1080_video3.ogv"')

# Fix mailto in contact section
html = html.replace('href="mailto:example@example.com?subject=Message%20from%20your%20site"', 'href="mailto:info@maxspace.pro?subject=Message%20from%20your%20site"')

# Fix footer policy links
html = html.replace('href="privacy"', 'href="privacy.html"')
html = html.replace('href="cookies"', 'href="cookies.html"')

# Fix creative commons protocol
html = html.replace('href="//creativecommons.org/', 'href="https://creativecommons.org/')

# Fix script order for cookie notice (plugin first, then config)
old_scripts = """    	<script src="js/cookie-banner.js"></script>
	<script src="js/cookie-notice.min.js"></script>"""
new_scripts = """    <script src="js/cookie-notice.min.js"></script>
    <script src="js/cookie-banner.js"></script>"""
html = html.replace(old_scripts, new_scripts)

# Safely wrap countUp call
old_countup = """    <script>
      const statsCounter1 = new countUp.CountUp("stats-counter-1", 386, optionsPlus);
      const statsCounter2 = new countUp.CountUp("stats-counter-2", 88, optionsPercent);
      const statsCounter3 = new countUp.CountUp("stats-counter-3", 25, optionsPlus);
      const statsCounter4 = new countUp.CountUp("stats-counter-4", 568, optionsPlus);
      statsCounter1.start();
      statsCounter2.start();
      statsCounter3.start();
      statsCounter4.start();
    </script>"""

new_countup = """    <script>
      if (typeof countUp !== 'undefined' && countUp.CountUp) {
        const statsCounter1 = new countUp.CountUp("stats-counter-1", 386, typeof optionsPlus !== 'undefined' ? optionsPlus : {});
        const statsCounter2 = new countUp.CountUp("stats-counter-2", 88, typeof optionsPercent !== 'undefined' ? optionsPercent : {});
        const statsCounter3 = new countUp.CountUp("stats-counter-3", 25, typeof optionsPlus !== 'undefined' ? optionsPlus : {});
        const statsCounter4 = new countUp.CountUp("stats-counter-4", 568, typeof optionsPlus !== 'undefined' ? optionsPlus : {});
        statsCounter1.start();
        statsCounter2.start();
        statsCounter3.start();
        statsCounter4.start();
      }
    </script>"""
html = html.replace(old_countup, new_countup)

if html != orig_html:
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    changes.append("Fixed index.html: paths, video sources, mailto, footer links, script order, and countUp safeguards.")

# 2. Fix css/main.css
with open('css/main.css', 'r', encoding='utf-8') as f:
    css = f.read()

orig_css = css
css = css.replace("url('/fonts/", "url('../fonts/")
css = css.replace('url(/img/', 'url(../img/')
css = css.replace("url('/img/", "url('../img/")
css = css.replace('url("/img/', 'url("../img/')

if css != orig_css:
    with open('css/main.css', 'w', encoding='utf-8') as f:
        f.write(css)
    changes.append("Fixed css/main.css: replaced leading slashes on fonts and background images with relative paths ('../fonts/', '../img/').")

# 3. Fix css/loaders/loader.css
with open('css/loaders/loader.css', 'r', encoding='utf-8') as f:
    loader_css = f.read()

orig_loader_css = loader_css
loader_css = loader_css.replace('url(../img/demo/screens/', 'url(../../img/demo/screens/')

if loader_css != orig_loader_css:
    with open('css/loaders/loader.css', 'w', encoding='utf-8') as f:
        f.write(loader_css)
    changes.append("Fixed css/loaders/loader.css: corrected relative paths to screens demo images ('../../img/demo/screens/').")

# 4. Fix privacy.html
with open('privacy.html', 'r', encoding='utf-8') as f:
    priv = f.read()

orig_priv = priv
priv = priv.replace('href="../img/', 'href="img/')
priv = priv.replace('href="../css/', 'href="css/')

if priv != orig_priv:
    with open('privacy.html', 'w', encoding='utf-8') as f:
        f.write(priv)
    changes.append("Fixed privacy.html: removed invalid '../' prefixes for favicons and stylesheets in root.")

# 5. Fix img/favicon/site.webmanifest
with open('img/favicon/site.webmanifest', 'r', encoding='utf-8') as f:
    manifest = f.read()

orig_manifest = manifest
manifest = manifest.replace('"name":""', '"name":"MAXSPACE"').replace('"short_name":""', '"short_name":"MAXSPACE"')
manifest = manifest.replace('"/android-chrome-', '"android-chrome-')

if manifest != orig_manifest:
    with open('img/favicon/site.webmanifest', 'w', encoding='utf-8') as f:
        f.write(manifest)
    changes.append("Fixed img/favicon/site.webmanifest: added app name and fixed icon relative paths.")

# 6. Fix js/app.js safeguards
with open('js/app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()

orig_app_js = app_js
# Protect loadingItems
app_js = app_js.replace(
    "const loadingWrap = document.querySelector('.loading-wrap');\nconst loadingItems = loadingWrap.querySelectorAll('.loading__item');",
    "const loadingWrap = document.querySelector('.loading-wrap');\nconst loadingItems = loadingWrap ? loadingWrap.querySelectorAll('.loading__item') : [];"
)
# Protect hideLoader classList add
app_js = app_js.replace(
    'document.getElementById("loader").classList.add("loaded");',
    'const loaderEl = document.getElementById("loader"); if (loaderEl) loaderEl.classList.add("loaded");'
)

if app_js != orig_app_js:
    with open('js/app.js', 'w', encoding='utf-8') as f:
        f.write(app_js)
    changes.append("Fixed js/app.js: added null checks for loadingWrap and loader elements.")

# 7. Fix mailto in all other HTML files
html_files = [f for f in os.listdir('.') if f.endswith('.html') and f != 'index.html']
fixed_mailto_count = 0
for hf in html_files:
    with open(hf, 'r', encoding='utf-8') as f:
        hcontent = f.read()
    if 'mailto:example@example.com' in hcontent:
        hcontent = hcontent.replace('mailto:example@example.com?subject=Message%20from%20your%20site', 'mailto:info@maxspace.pro?subject=Message%20from%20your%20site')
        with open(hf, 'w', encoding='utf-8') as f:
            f.write(hcontent)
        fixed_mailto_count += 1

if fixed_mailto_count > 0:
    changes.append(f"Fixed template placeholder email in {fixed_mailto_count} other HTML files to info@maxspace.pro.")

print(f"Applied {len(changes)} fixes:")
for c in changes:
    print(f"  + {c}")
