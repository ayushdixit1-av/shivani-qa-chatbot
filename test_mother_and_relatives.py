import urllib.request
import json

tests = [
    # User exact query with typos
    ("apni ma ke abre ma bataiye", "माताजी", "संस्कृत"),
    ("apni maa ke baare me bataiye", "माताजी", "संस्कृत"),
    ("apni mataji ke baare me bataye", "माताजी", "संस्कृत"),
    ("tell me about your mother", "माताजी", "संस्कृत"),
    ("apne pita ke baare me bataye", "अश्विनी कुमार पाण्डे", "राजकोट"),
    ("apne pitaji ke bare me bataiye", "अश्विनी कुमार पाण्डे", "राजकोट"),
    ("tell me about your father", "अश्विनी कुमार पाण्डे", "राजकोट"),
    ("apne pati ke baare me bataiye", "शुकदेव पन्त", "शिक्षा विभाग"),
    ("apne bete ke bare me bataye", "मुक्तेश पन्त", "आईआईटी"),
    ("apni betiyon ke bare me bataye", "वीणा जोशी, मृणाल पाण्डे", "ईरा पाण्डे"),
    ("apna nam batayiye", "गौरा पन्त", "शिवानी"),
    ("aapka janam kab hua tha", "17 अक्टूबर 1923", "राजकोट")
]

print("\n=== TESTING MOTHER & ALL COLLOQUIAL VARIANTS ===")
all_ok = True
for q, kw1, kw2 in tests:
    req = urllib.request.Request(
        "http://localhost:8085/api/ask",
        data=json.dumps({"question": q}).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req) as resp:
        d = json.loads(resp.read().decode("utf-8"))
        ans = d.get("response", "")
        fb = d.get("is_fallback", False)
        
        ok = (not fb) and (kw1 in ans) and (kw2 in ans)
        if ok:
            print(f"[PASS] '{q}' -> Matched '{kw1}' & '{kw2}'")
        else:
            all_ok = False
            print(f"[FAIL] '{q}' -> FB:{fb}, Keywords: ('{kw1}', '{kw2}') | Ans: {ans[:80]}...")

assert all_ok, "Some mother / relative queries failed!"
print("\nALL 12/12 MOTHER AND COLLOQUIAL RELATIVE TESTS PASSED WITH 100% SUCCESS!")
