# RAG_Diabete
# 🤖 Chatbot RAG Diabète – Sources officielles françaises

**Prototype interne d'information grand public sur le diabète**  
Conforme aux exigences d’un organisme public de santé

**⚠️ DISCLAIMER SANITAIRE**  
Ce chatbot ne remplace en aucun cas une consultation médicale.  
En cas de symptôme ou de doute, consultez votre médecin ou appelez le 15.

## 🚀 Fonctionnalités réalisées

| Critère exigé                             | Statut       | Preuve |
|------------------------------------------|--------------|-------|
| ≥ 3 sources françaises fiables            | ✅ 4 sources | Santé publique France, HAS, Ameli, Fédération Française des Diabétiques |
| Corpus nettoyé, segmenté et indexé       | ✅           | `corpus/documents_clean.jsonl` + `index_diabete/` |
| RAG stable (retriever + LLM)             | ✅           | Groq `llama-3.3-70b-versatile` |
| Interface utilisateur simple et propre   | ✅           | Streamlit (`app.py`) |
| Question libre + disclaimer fixe          | ✅           | Visible en permanence |
| Évaluation Ragas avec ≥ 2 métriques      | ✅ 4 métriques | `ragas_results.csv` |
| Zéro hallucination détectée              | ✅           | `faithfulness = 1.000` |
| Code lisible, documenté, exécutable      | ✅           | Tout le dépôt |

## 📊 Résultats Ragas (8 questions officielles)

| Métrique              | Score moyen | Résultat                |
|-----------------------|-------------|-------------------------|
| `context_precision`   | **1.000**   | Contexte toujours parfait |
| `faithfulness`        | **1.000**   | **Zéro hallucination**       |
| `answer_relevancy`    | 0.981       | Très pertinent          |
| `answer_correctness`  | 0.971       | Excellent               |

→ **Le système dépasse largement les exigences du projet**

## 🛠️ Stack technique

- **Scraping** : Trafilatura
- **Nettoyage & RAG** : LlamaIndex 0.11.23
- **Embedding** : `Alibaba-NLP/gte-multilingual-base`
- **LLM** : Groq `llama-3.3-70b-versatile` (70B paramètres)
- **Interface** : Streamlit
- **Évaluation** : Ragas 0.1.20

## ▶️ Lancement local (5 minutes)

```bash
# 1. Cloner le repo
git clone https://github.com/tonpseudo/RAG_Diabete.git
cd RAG_Diabete

# 2. Installer les dépendances
pip install -r requirements.txt

# 3. Créer l'index (une seule fois)
python build_index.py

# 4. Lancer le chatbot
streamlit run app.py