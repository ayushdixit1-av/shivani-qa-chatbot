import server

engine = server.ShivaniLocalChatbot()

test_cases = [
    # Single-word queries for each book alone (exact & typo variants)
    ("apradhini", "अपराधिनी"),
    ("aparadhini", "अपराधिनी"),
    ("apradhni", "अपराधिनी"),
    ("apradhani", "अपराधिनी"),
    ("अपराधिनी", "अपराधिनी"),
    ("krishnakali", "कृष्णकली"),
    ("krishnkali", "कृष्णकली"),
    ("कृष्णकली", "कृष्णकली"),
    ("chaudah phere", "चौदह फेरे"),
    ("choudah phere", "चौदह फेरे"),
    ("chaudah", "चौदह फेरे"),
    ("चौदह फेरे", "चौदह फेरे"),
    ("lati", "लाटी"),
    ("laati", "लाटी"),
    ("लाटी", "लाटी"),
    ("bhairavi", "भैरवी"),
    ("bhairvi", "भैरवी"),
    ("भैरवी", "भैरवी"),
    ("amader shantiniketan", "आमादेर शान्तिनिकेतन"),
    ("amader", "आमादेर शान्तिनिकेतन"),
    ("poothonvali", "पूंतोंवाली"),
    ("poonthonvali", "पूंतोंवाली"),
    ("kainja", "कैंजा"),
    ("kalindi", "कालिंदी"),
    ("vishkanya", "विषकन्या"),
    ("charaiveti", "चरैवेति"),
    ("yatrik", "यात्रिक"),
    ("smriti kalash", "स्मृति कलश"),
    ("sunahu taat", "सुनहु तात"),
    ("surangama", "सुरंगमा"),
    ("manik novel", "माणिक"),
    ("rati vilap", "रति विलाप"),
    ("shamshan champa", "शमशान चम्पा"),
    ("kariye chhima", "करिये छिमा"),
    ("atithi", "अतिथि"),
    ("mayapuri", "मायापुरी"),

    # Character queries for books
    ("apradhini ke patra kaun the?", "चम्पा"),
    ("krishnakali ke character bataye", "शेखर"),
    ("chaudah phere ki ahilya ke bare me", "अहिल्या"),
    ("lati kahani me prabhat kon tha?", "प्रभात"),

    # Multi-book combination queries
    ("apradhini aur lati dono me kya antar hai?", ["अपराधिनी", "लाटी"]),
    ("krishnakali aur choudah phere me mahilaon ki sthiti", ["कृष्णकली", "चौदह फेरे"]),
    ("bhairavi aur vishkanya dono kitabein", ["भैरवी", "विषकन्या"])
]

all_passed = True
print("=== TESTING ALL BOOK TYPOS, VARIANTS & COMBINATIONS ===")
for q, expected in test_cases:
    res = engine.answer(q)
    fallback = res.get("is_fallback", False)
    ans = res.get("response", "")

    if fallback:
        print(f"[FAIL] Query '{q}' unexpectedly fell back!")
        all_passed = False
        continue

    if isinstance(expected, list):
        if all(exp in ans for exp in expected):
            print(f"[PASS] Combo Query '{q}' matched all: {expected}")
        else:
            print(f"[FAIL] Combo Query '{q}' missed one of {expected}")
            all_passed = False
    else:
        if expected in ans:
            print(f"[PASS] Query '{q}' correctly matched '{expected}'")
        else:
            print(f"[FAIL] Query '{q}' expected '{expected}' in answer")
            all_passed = False

print("\nFinal Result:", "ALL TESTS PASSED SUCCESSFULLY! 🚀" if all_passed else "SOME TESTS FAILED! ❌")
assert all_passed
