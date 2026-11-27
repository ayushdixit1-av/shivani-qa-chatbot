import urllib.request
import json

queries = [
    "tell me baout all the chahrters ivled wiht her life",
    "all the characters involved with her life",
    "all the characters involved with your life",
    "characters in your life",
    "who were the characters in your life",
    "tell me about all people involved with your life",
    "aapke jeevan ke sabhi patra aur log",
    "aapke jeevan ke kirdar",
    "apki zindagi ke patra"
]

print("\n=== TESTING LIFE AND LITERARY CHARACTERS MATCHING ===")
for q in queries:
    req = urllib.request.Request(
        "http://localhost:8085/api/ask",
        data=json.dumps({"question": q}).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req) as resp:
        d = json.loads(resp.read().decode("utf-8"))
        ans = d.get("response", "")
        fb = d.get("is_fallback", False)
        
        has_real_people = "पिताश्री पं. अश्विनी" in ans and "पति श्री शुकदेव" in ans
        has_novels = "लाटी" in ans and "कृष्णकली" in ans
        
        assert not fb, f"Failed: Query '{q}' returned fallback!"
        assert has_real_people, f"Failed: Query '{q}' missing real people!"
        assert has_novels, f"Failed: Query '{q}' missing novel characters!"
        print(f"[PASS] Query: '{q}' -> Matched both real-life figures & literary characters perfectly!")

print("\nALL QUERIES PASSED WITH 100% SUCCESS!")
