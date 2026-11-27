import urllib.request
import json

tests = [
    "tell me about all your creations and books",
    "tell me about your characters",
    "tell me about your life experiences",
    "लाटी कहानी और कैप्टन प्रभात के बारे में बताइए",
    "उपन्यास भैरवी की क्या कहानी थी?",
    "चौदह फेरे में आनंदी और अहिल्या के पात्र",
    "अपराधिनी में चम्पा और मंगला के अनुभव",
    "आमादेर शान्तिनिकेतन में रवीन्द्रनाथ जी",
    "उपन्यास पूंतोंवाली की कहानी",
    "स्मार्टफोन और इंटरनेट पर आपकी राय"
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
        # 10th should be fallback, others should NOT be fallback
        exp_fb = (q == "स्मार्टफोन और इंटरनेट पर आपकी राय")
        ok = (is_fb == exp_fb)
        if ok:
            passed += 1
            print(f"[PASS] Q: '{q[:40]}...' -> FB:{is_fb}")
        else:
            print(f"[FAIL] Q: '{q[:40]}...' -> Exp FB:{exp_fb}, got {is_fb}")

print(f"\nFinal Result: {passed}/{len(tests)} Passed ({(passed/len(tests))*100:.1f}%)")
