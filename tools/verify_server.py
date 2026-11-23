import urllib.request

endpoints = [
    'http://localhost:3000/',
    'http://localhost:3000/services',
    'http://localhost:3000/projects',
    'http://localhost:3000/assets/index-DH7Y4IIF.js',
    'http://localhost:3000/assets/index-CtoshJyd.css',
    'http://localhost:3000/favicon.svg',
    'http://localhost:3000/manifest.json'
]

print("Verifying server responses:")
all_ok = True
for ep in endpoints:
    try:
        with urllib.request.urlopen(ep) as resp:
            ct = resp.headers.get('Content-Type')
            sz = len(resp.read())
            print(f"  OK {resp.status} [{ct}] - {ep} ({sz} bytes)")
    except Exception as e:
        print(f"  FAILED {ep} -> {e}")
        all_ok = False

if all_ok:
    print("\nSUCCESS: All endpoints verified!")
else:
    print("\nWARNING: Some endpoints failed.")
