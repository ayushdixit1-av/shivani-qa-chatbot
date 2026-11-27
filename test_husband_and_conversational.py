import urllib.request
import json

def ask(query):
    req = urllib.request.Request(
        "http://localhost:8085/api/ask",
        data=json.dumps({"question": query}).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode("utf-8"))

def test_conversational():
    queries = [
        "apke pati kon the",
        "pati ka naam kya tha",
        "aapke pitaji kaun the",
        "aapke bache kaun hain",
        "tagore ji aapko kya bulate the",
        "satyajit ray ke baare me bataye"
    ]

    print("\n=== CONVERSATIONAL REALISM VERIFICATION ===")
    for q in queries:
        res = ask(q)
        ans = res.get("response", "")
        print(f"\n[QUERY]: {q}")
        print(f"[REPLY]:\n{ans}\n{'-'*60}")
        
    # Check specific query user asked
    res_husband = ask("apke pati kon the")
    reply = res_husband.get("response", "")
    assert "शुकदेव पन्त" in reply
    assert "शिक्षा विभाग" in reply
    assert "पिताश्री अश्विनी" not in reply, "Should not dump father's name when asked about husband!"
    print("\nSUCCESS: 'apke pati kon the' returned dedicated warm narrative about Shukdeo Pant!")

if __name__ == "__main__":
    test_conversational()
