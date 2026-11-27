import urllib.request
import json

def test_health():
    req = urllib.request.Request("http://localhost:8085/api/health")
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        print("HEALTH_RESP:", json.dumps(data, ensure_ascii=False))
        assert data.get("status") == "healthy"
        assert data.get("indexed_questions") == 1000
        print("Health verification PASSED! 1000 questions confirmed indexed.")

if __name__ == "__main__":
    test_health()
