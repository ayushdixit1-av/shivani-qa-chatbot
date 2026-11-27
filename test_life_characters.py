import urllib.request
import json

queries = [
    "all the characters involved with your life",
    "tell me about all characters in your life",
    "characters involved with your life",
    "who were the characters in your life",
    "aapke jeevan ke patra",
    "aapke jeevan ke sabhi patra",
    "apki zindagi ke patra",
    "all characters in your life",
    "life characters",
    "all characters involved in her life"
]

for q in queries:
    req = urllib.request.Request(
        "http://localhost:8085/api/ask",
        data=json.dumps({"question": q}).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req) as resp:
        d = json.loads(resp.read().decode("utf-8"))
        fb = d.get("is_fallback", False)
        ans = d.get("response", "")[:80].replace("\n", " ")
        print(f'Q: "{q}" -> Fallback: {fb} | Ans: {ans}')
