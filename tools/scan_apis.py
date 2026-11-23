import re
import os
import json

def scan_js():
    js_files = [f for f in os.listdir('assets') if f.endswith('.js')]
    print(f"Scanning {len(js_files)} JS files for API endpoints and configurations...")
    
    api_endpoints = set()
    supabase_keys = set()
    fetch_calls = set()
    env_vars = set()
    
    for fname in js_files:
        path = os.path.join('assets', fname)
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        # Check supabase
        sb = re.findall(r'https://[a-zA-Z0-9_\-]+\.supabase\.co', content)
        for s in sb:
            supabase_keys.add(s)

        # Check supabase anon keys (JWT format)
        jwt = re.findall(r'eyJ[a-zA-Z0-9_\-]{20,}\.[a-zA-Z0-9_\-]{20,}\.[a-zA-Z0-9_\-]+', content)
        for j in jwt:
            supabase_keys.add(j)

        # Check fetch or axios
        fetches = re.findall(r'fetch\([\'"`]([^\'"`]+)[\'"`]', content)
        for fe in fetches:
            fetch_calls.add(fe)

        # Check api endpoints
        apis = re.findall(r'[\'"`](/api/[^\'"`\s]+)[\'"`]', content)
        for a in apis:
            api_endpoints.add(a)

    print("\n--- Supabase / Auth findings ---")
    for s in supabase_keys:
        print(" ", s[:60] + "...")

    print("\n--- Fetch calls ---")
    for fe in fetch_calls:
        print(" ", fe)

    print("\n--- API Endpoints ---")
    for a in api_endpoints:
        print(" ", a)

if __name__ == '__main__':
    scan_js()
