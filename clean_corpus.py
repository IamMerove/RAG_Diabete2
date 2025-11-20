# clean_corpus.py
import json
import re
import os
from datetime import datetime

# Métadonnées manuelles par domaine (pour enrichir le RAG et le filtrage)
SOURCE_METADATA = {
    "santepubliquefrance.fr": {"source": "Santé publique France", "fiabilite": "Très élevée", "type": "Données épidémiologiques officielles"},
    "has-sante.fr":           {"source": "Haute Autorité de Santé", "fiabilite": "Très élevée", "type": "Recommandations de bonnes pratiques"},
    "ameli.fr":               {"source": "Assurance Maladie", "fiabilite": "Très élevée", "type": "Données médico-administratives"},
    "inserm.fr":              {"source": "INSERM", "fiabilite": "Très élevée", "type": "Recherche scientifique"},
    "federationdesdiabetiques.org": {"source": "Fédération Française des Diabétiques", "fiabilite": "Élevée", "type": "Association patients"},
    "sfdiabete.org":          {"source": "Société Francophone du Diabète", "fiabilite": "Très élevée", "type": "Société savante"},
    "who.int":                {"source": "OMS", "fiabilite": "Très élevée", "type": "Données internationales"},
    "idf.org":                {"source": "Fédération Internationale du Diabète", "fiabilite": "Élevée", "type": "Données mondiales"},
}

def clean_text(text):
    """Nettoyage agressif mais sûr pour le médical"""
    # Supprime les multiples espaces/tabulations/sauts de ligne
    text = re.sub(r'\s+', ' ', text)
    # Supprime les mentions répétitives de copyright, menu, etc.
    garbage_patterns = [
        r"Déclaration publique d'intérêts", r"© Haute Autorité de santé", r"Imprimer cette page",
        r"Partager sur Twitter", r"Partager sur Facebook", r"Retour à l'accueil", r"Mentions légales",
        r"Accessibilité :", r"Plan du site", r"Haut de page"
    ]
    for pattern in garbage_patterns:
        text = re.sub(pattern, "", text, flags=re.IGNORECASE)
    return text.strip()

# Chargement et nettoyage
with open("scraped_data.json", "r", encoding="utf-8") as f:
    raw_data = json.load(f)

clean_docs = []
for item in raw_data:
    content = item.get("content", "")
    if len(content.strip()) <= 300:
        continue  # on vire le seul document pourri
    
    cleaned_content = clean_text(content)
    
    # Extraction du domaine pour métadonnées automatiques
    url = item["url"]
    domain = url.split("/")[2] if "/" in url else url
    
    meta = SOURCE_METADATA.get(domain, {"source": domain, "fiabilite": "Élevée", "type": "Institutionnelle"})
    
    doc = {
        "id": len(clean_docs),
        "url": url,
        "content": cleaned_content,
        "source": meta["source"],
        "fiabilite": meta["fiabilite"],
        "type_source": meta["type"],
        "scraped_at": item["timestamp"],
        "cleaned_at": datetime.now().isoformat()
    }
    clean_docs.append(doc)

# Sauvegarde propre
os.makedirs("corpus", exist_ok=True)
with open("corpus/documents_clean.json", "w", encoding="utf-8") as f:
    json.dump(clean_docs, f, ensure_ascii=False, indent=2)

with open("corpus/documents_clean.jsonl", "w", encoding="utf-8") as f:
    for doc in clean_docs:
        f.write(json.dumps(doc, ensure_ascii=False) + "\n")

print(f"Nettoyage terminé ! {len(clean_docs)} documents propres sauvegardés dans /corpus")
print("   → documents_clean.json  (lisible)")
print("   → documents_clean.jsonl (prêt pour LlamaIndex/LangChain)")