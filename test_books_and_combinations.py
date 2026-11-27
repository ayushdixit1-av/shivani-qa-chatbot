import urllib.request
import json

tests = [
    # 1. Master combined rachanayein / creations
    ("tell me about all your rachanayein and creations", ["40 से अधिक", "प्रमुख कालजयी उपन्यास", "कृष्णकली"]),
    ("combine rachanayeis", ["40 से अधिक", "प्रमुख कालजयी उपन्यास"]),
    
    # 2. Individual deep dives on books alone
    ("tell me deeply about krishnakali", ["कृष्णकली", "धर्मयुग", "शेखर", "बकुला"]),
    ("tell me deeply about chaudah phere", ["चौदह फेरे", "सात फेरे", "आनंदी", "अहिल्या"]),
    ("tell me deeply about lati", ["लाटी", "कैप्टन प्रभात", "नेपाली कन्या"]),
    ("tell me deeply about aparadhini", ["अपराधिनी", "चम्पा", "मंगला", "रामकली"]),
    ("tell me deeply about bhairavi", ["भैरवी", "तांत्रिक", "Bhairavi: The Runaway"]),
    ("tell me deeply about amader shantiniketan", ["आमादेर शान्तिनिकेतन", "रवीन्द्रनाथ ठाकुर", "अमीले"]),
    ("tell me deeply about poothonvali", ["पूंतोंवाली", "वृद्धावस्था", "संयुक्त परिवार"]),
    ("tell me deeply about kainja", ["कैंजा", "सबसे छोटी संतान", "पहाड़ी खेती"]),
    ("tell me deeply about charaiveti", ["चरैवेति", "सोवियत संघ (रूस)", "मास्को"]),
    ("tell me deeply about vishkanya", ["विषकन्या", "राजमहलों", "राजनीतिक"]),
    ("tell me deeply about kalindi", ["कालिंदी", "राजमहलों", "त्याग"]),

    # 3. Combinations of books
    ("tell me about krishnakali and chaudah phere", ["तुलनात्मक संयोजन", "कृष्णकली", "चौदह फेरे", "तुलनात्मक मर्म"]),
    ("tell me about lati and aparadhini", ["तुलनात्मक संयोजन", "लाटी", "अपराधिनी", "तुलनात्मक मर्म"]),
    ("tell me about poothonvali and kainja", ["तुलनात्मक संयोजन", "पूंतोंवाली", "कैंजा", "तुलनात्मक मर्म"]),
    ("tell me about vishkanya and kalindi", ["तुलनात्मक संयोजन", "विषकन्या", "कालिंदी", "तुलनात्मक मर्म"])
]

print("\n=== TESTING BOOKS: COMBINED, INDIVIDUAL DEEP, & COMBINATIONS ===")
all_ok = True
for q, expected_keywords in tests:
    req = urllib.request.Request(
        "http://localhost:8085/api/ask",
        data=json.dumps({"question": q}).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req) as resp:
        d = json.loads(resp.read().decode("utf-8"))
        ans = d.get("response", "")
        fb = d.get("is_fallback", False)
        
        missing = [kw for kw in expected_keywords if kw not in ans]
        ok = (not fb) and (len(missing) == 0)
        if ok:
            print(f"[PASS] '{q}' -> All {len(expected_keywords)} keywords verified!")
        else:
            all_ok = False
            print(f"[FAIL] '{q}' -> FB:{fb}, Missing: {missing} | Ans: {ans[:80]}...")

assert all_ok, "Some book tests failed!"
print("\nALL 17/17 COMBINED, DEEP INDIVIDUAL, & COMBINATION TESTS PASSED WITH 100% SUCCESS!")
