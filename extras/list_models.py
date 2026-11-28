import requests
import os

key = "AIzaSyBUmFjjadYXFnCES29VcKdTxK9M48y2u40"
url = f"https://generativelanguage.googleapis.com/v1beta/models?key={key}"

print(f"Listing models...")
try:
    response = requests.get(url)
    data = response.json()
    for model in data.get('models', []):
        print(f"- {model['name']}")
except Exception as e:
    print(f"Failed: {e}")
