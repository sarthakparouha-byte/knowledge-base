import requests
import json

url = "http://localhost:5000/api/search"
payload = {"query": "semantic search", "top_k": 5}
headers = {"Content-Type": "application/json"}

try:
    response = requests.post(url, json=payload, headers=headers)
    print(json.dumps(response.json(), indent=2))
except Exception as e:
    print(f"Error: {e}")
