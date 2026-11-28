import requests
import os

url = "https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R1689"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

print(f"Downloading from {url}...")
try:
    response = requests.get(url, headers=headers, timeout=30)
    response.raise_for_status()
    
    with open("eu_ai_act.html", "w", encoding="utf-8") as f:
        f.write(response.text)
    
    print(f"Success! Saved to eu_ai_act.html (Size: {len(response.text)} bytes)")
except Exception as e:
    print(f"Failed: {e}")
