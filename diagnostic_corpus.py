import json
import os
from datetime import datetime

filename = "scraped_data.json"

if not os.path.exists(filename):
    print("❌ scraped_data.json introuvable ! Relance extraction_perso.py")
else:
    with open(filename, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print(f"✅ Corpus brut chargé : {len(data)} documents scrapés")
    success = [d for d in data if d.get("content") and len(d["content"]) > 300]
    failed = [d for d in data if not d.get("content") or len(d.get("content", "")) <= 300]
    
    print(f"✔ Documents valides (≥300 caractères) : {len(success)}")
    print(f"✖ Documents vides ou trop courts : {len(failed)}")
    
    if failed:
        print("\nURLs problématiques :")
        for d in failed[:10]:  # top 10
            print(f"  → {d['url']} ({len(d.get('content',''))} caractères)")
    
    total_chars = sum(len(d.get("content","")) for d in success)
    print(f"\nVolume total de texte utile ≈ {total_chars // 1000}k caractères")