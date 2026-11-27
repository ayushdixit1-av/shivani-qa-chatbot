import urllib.request
import json

tests = [
    "आपका वास्तविक नाम क्या है?",
    "आपका जन्म कब और किस दिन हुआ था?",
    "आपका जन्म स्थान कहाँ है?",
    "आपके माता-पिता और कुल के बारे में बताइए",
    "आपके पति का नाम क्या था?",
    "आपकी कितनी संतानें हैं?",
    "स्मार्टफोन और व्हाट्सएप पर आपकी राय"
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
        print(f"A: {d['response'][:90]}...")
        print(f"Fallback: {d['is_fallback']}\n")
