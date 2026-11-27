import urllib.request
import json

tests = [
    ("apka beta kaun tha", "मुक्तेश पन्त", "यम! ब्रैंड्स"),
    ("aapke bete ka naam kya tha", "मुक्तेश पन्त", "आईआईटी"),
    ("apke pati kaun the", "शुकदेव पन्त", "शिक्षा विभाग"),
    ("aapki beti kaun thi", "वीणा जोशी, मृणाल पाण्डे", "ईरा पाण्डे"),
    ("mrinal pande ke baare me bataye", "मृणाल पाण्डे", "प्रसार भारती"),
    ("ira pande ke baare me bataye", "ईरा पाण्डे", "Diddi: My Mother's Voice"),
    ("veena joshi ke baare me bataye", "वीणा जोशी", "बड़ी सुपुत्री"),
    ("aapke pitaji kaun the", "अश्विनी कुमार पाण्डे", "राजकोट"),
    ("aapki mataji kaun thi", "पूज्य माताजी", "संस्कृत"),
    ("aapke dadaji kaun the", "हरि जोशी", "काशी नरेश"),
    ("aapke bache kaun kaun the", "चार बच्चे", "वीणा जोशी")
]

print("\n=== TESTING INDIVIDUAL RELATIVE DESIGNATIONS ===")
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

assert all_ok, "Some individual designation tests failed!"
print("\nALL 11/11 INDIVIDUAL DESIGNATION TESTS PASSED WITH 100% ACCURACY!")
