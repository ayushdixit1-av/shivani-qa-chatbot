import urllib.request
import json

tests = [
    "आपकी पहली कहानी कब और कहाँ छपी थी?",
    "आपने अपना उपनाम शिवानी क्यों रखा?",
    "आलोचक आपके साहित्य को पॉपुलर फिक्शन कहते थे, आपकी क्या राय है?",
    "नारीवाद और स्त्री सशक्तीकरण पर आपकी क्या दृष्टि थी?",
    "आपकी सबसे पसंदीदा रचना कौन सी है?",
    "पाठकों की चिट्ठियों के क्या अनुभव रहे?",
    "नये और युवा लेखकों को आप क्या सीख देंगी?",
    "रात में टेबल लैंप पर लिखने की अपनी आदत के बारे में बताएं",
    "चौदह फेरे में आनंदी और अहिल्या के पात्र",
    "स्मार्टफोन और व्हाट्सएप पर आपकी राय क्या है?"
]

passed = 0
for q in tests:
    req = urllib.request.Request(
        'http://localhost:8085/api/ask',
        data=json.dumps({'question': q}).encode('utf-8'),
        headers={'Content-Type': 'application/json'}
    )
    with urllib.request.urlopen(req) as resp:
        d = json.loads(resp.read().decode('utf-8'))
        is_fb = d.get('is_fallback', False)
        exp_fb = (q == "स्मार्टफोन और व्हाट्सएप पर आपकी राय क्या है?")
        ok = (is_fb == exp_fb)
        if ok:
            passed += 1
            print(f"[PASS] Q: '{q[:35]}...' -> FB:{is_fb}")
        else:
            print(f"[FAIL] Q: '{q[:35]}...' -> Exp FB:{exp_fb}, got {is_fb}")

print(f"\nFinal Result: {passed}/{len(tests)} Passed ({(passed/len(tests))*100:.1f}%)")
