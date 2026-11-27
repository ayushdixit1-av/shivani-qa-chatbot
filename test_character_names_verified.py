import urllib.request
import json

tests = [
    # Mother with name
    ("apni ma ke abre ma bataiye", "श्रीमती जानकी पाण्डे"),
    ("apni maa ka naam bataye", "श्रीमती जानकी पाण्डे"),
    # Father with name
    ("apne pita ka naam", "पंडित अश्विनी कुमार पाण्डे"),
    # Husband with name
    ("apne pati ka naam", "श्री शुकदेव पन्त"),
    # Grandfather with name
    ("aapke dadaji ka naam", "पंडित हरि जोशी"),
    # Son with name
    ("apne bete ka naam", "मुक्तेश पन्त"),
    # Daughters with names
    ("mrinal pande ke baare me", "मृणाल पाण्डे"),
    ("ira pande kaun thi", "ईरा पाण्डे"),
    ("veena joshi ke baare me", "वीणा जोशी"),
    # Story / Novel characters with names
    ("lati kaun thi", "लाटी (Lati)"),
    ("captain prabhat kaun the", "कैप्टन प्रभात"),
    ("krishnakali kaun thi", "कृष्णकली (Krishnakali)"),
    ("shekhar kaun tha", "शेखर"),
    ("bakula kaun thi", "बकुला"),
    ("champa kaun thi", "चम्पा (Champa)"),
    ("mangala kaun thi", "मंगला (Mangala)"),
    ("anandi kaun thi", "आनंदी (Anandi)"),
    ("ahilya kaun thi", "अहिल्या (Ahilya)")
]

print("\n=== VERIFYING CHARACTER NAMES IN ALL REPLIES ===")
all_ok = True
for q, expected_name in tests:
    req = urllib.request.Request(
        "http://localhost:8085/api/ask",
        data=json.dumps({"question": q}).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req) as resp:
        d = json.loads(resp.read().decode("utf-8"))
        ans = d.get("response", "")
        fb = d.get("is_fallback", False)
        
        ok = (not fb) and (expected_name in ans)
        if ok:
            print(f"[PASS] '{q}' -> Character Name Found: '{expected_name}'")
        else:
            all_ok = False
            print(f"[FAIL] '{q}' -> FB:{fb}, Expected Name: '{expected_name}' | Ans: {ans[:80]}...")

assert all_ok, "Some character name tests failed!"
print("\nALL 18/18 CHARACTER NAME TESTS PASSED WITH 100% SUCCESS!")
