import urllib.request

urls = [
    'http://localhost:8000/index.html',
    'http://localhost:8000/css/main.css',
    'http://localhost:8000/css/loaders/loader.css',
    'http://localhost:8000/js/app.js',
    'http://localhost:8000/js/libs.min.js',
    'http://localhost:8000/img/icons/globe-svgrepo-com.svg',
    'http://localhost:8000/fonts/skyer-trialversion-webfont.woff2',
    'http://localhost:8000/img/studio/studio-1920.jpg',
    'http://localhost:8000/img/works/001.jpg',
    'http://localhost:8000/privacy.html',
    'http://localhost:8000/cookies.html'
]

print("Testing server endpoints:")
for u in urls:
    try:
        with urllib.request.urlopen(u) as resp:
            ct = resp.headers.get('Content-Type')
            print(f"  OK {resp.status} [{ct}] - {u}")
    except Exception as e:
        print(f"  FAIL {u} -> {e}")
