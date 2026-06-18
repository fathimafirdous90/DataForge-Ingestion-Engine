import requests
import json
URL = "http://127.0.0.1:5000/api/ingest" 
mock_data = {
    "title":"breaking Tech Trend 2026",
    "category":"Technology",
    "source":"Indian Pulse Blog",
    "author":"Firdose",
    "views_count":3500
}
print("=== STARTING AUTOMATED DATA INGESTION TEST===")
print(f"sending data played to server: {mock_data}\n")
try:
    response = requests.post(URL, json=mock_data)
    
    # 4. Response status aur response body check karna (SDET Assertion)
    print(f"Server Response Code: {response.status_code}")
    print("Server Response JSON Data:")
    print(json.dumps(response.json(), indent=4))
    
    if response.status_code == 200:
        print("\n [PASS] Data Ingestion Pipeline Automation Successful!")
    else:
        print("\n [FAIL] Server rejected the data.")

except Exception as e:
    print(f"\n [ERROR] Could not connect to server. Reason: {e}")

print("=== TEST COMPLETED ===")