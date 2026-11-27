import urllib.request
import json

test_queries = [
    ("aapka real name kya hai?", False),
    ("when was she born", False),
    ("where was she born", False),
    ("who were her parents and father", False),
    ("tell me about her husband", False),
    ("unke kitne bachhe the aur unke naam", False),
    ("shantiniketan me rabindranath tagore ke sath", False),
    ("krishnakali novel summary", False),
    ("chaudah phere novel kumaon culture", False),
    ("aparadhini book ke bare me batao", False),
    ("padma shri award kab mila tha", False),
    ("when did she die death date", False),
    ("smartphones in 2024 and social media", True),
    ("gunahon ka devta kisne likha tha", False),
    ("write python script for web scraping", True)
]

passed = 0
for q, exp_fb in test_queries:
    req = urllib.request.Request(
        'http://localhost:8085/api/ask',
        data=json.dumps({'question': q}).encode('utf-8'),
        headers={'Content-Type': 'application/json'}
    )
    with urllib.request.urlopen(req) as resp:
        d = json.loads(resp.read().decode('utf-8'))
        is_fb = d.get('is_fallback', False)
        ok = (is_fb == exp_fb)
        if ok:
            passed += 1
            print(f"[OK] '{q}' -> FB:{is_fb}")
        else:
            print(f"[FAIL] '{q}' -> Exp FB:{exp_fb}, got {is_fb}")

print(f"\nResult: {passed}/{len(test_queries)} Passed ({(passed/len(test_queries))*100:.1f}%)")
