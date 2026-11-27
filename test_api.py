import os
import urllib.request
import json

api_key = os.environ.get('GEMINI_API_KEY')
print("API Key present:", bool(api_key))

# Test gemini-2.5-flash or gemini-1.5-flash
models = ['gemini-2.5-flash', 'gemini-1.5-flash', 'gemini-2.0-flash']

for m in models:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={api_key}"
    data = json.dumps({'contents': [{'parts': [{'text': 'Hello, say test passed'}]}]}).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req) as resp:
            res = json.loads(resp.read().decode('utf-8'))
            print(f"Model {m} SUCCESS:", res['candidates'][0]['content']['parts'][0]['text'].strip())
            break
    except Exception as e:
        print(f"Model {m} failed:", e)
