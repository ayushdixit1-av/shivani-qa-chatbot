import urllib.request
import json

short_queries = [
    "apna nam batayiye",
    "aap kaun ho",
    "namaste",
    "who are you",
    "janm kab hua",
    "pati ka naam kya tha",
    "bachhe kitne the"
]

for q in short_queries:
    req = urllib.request.Request(
        'http://localhost:8085/api/ask',
        data=json.dumps({'question': q}).encode('utf-8'),
        headers={'Content-Type': 'application/json'}
    )
    with urllib.request.urlopen(req) as resp:
        d = json.loads(resp.read().decode('utf-8'))
        print(f"Query: '{q}'")
        print(f"Reply: {d['response'][:85]}...")
        print(f"Fallback: {d['is_fallback']}\n")
