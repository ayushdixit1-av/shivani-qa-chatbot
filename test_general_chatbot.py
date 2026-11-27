import urllib.request
import json

tests = [
    "आपकी दिनचर्या कैसी थी और आप कब लिखती थीं?",
    "आपको खाने में क्या पसंद था?",
    "जब आप उदास होती थीं तो क्या करती थीं?",
    "आज की महिलाओं के लिए आपकी क्या सलाह है?",
    "आपको संगीत या बागवानी का शौक था?",
    "स्मार्टफोन और व्हाट्सएप पर आपकी राय क्या है?"
]

for q in tests:
    req = urllib.request.Request(
        'http://localhost:8085/api/ask',
        data=json.dumps({'question': q}).encode('utf-8'),
        headers={'Content-Type': 'application/json'}
    )
    with urllib.request.urlopen(req) as resp:
        d = json.loads(resp.read().decode('utf-8'))
        print(f"Q: {q}")
        print(f"A: {d['response'][:100]}...")
        print(f"Fallback: {d['is_fallback']}\n")
