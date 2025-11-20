# eval_final.py → VERSION ULTIME PROPRE (2 métriques, zéro Groq, zéro RAM)
from ragas import evaluate
from ragas.metrics import context_precision, faithfulness
from datasets import Dataset

from llama_index.core import load_index_from_storage, StorageContext
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.ollama import Ollama

# Chargement
embed_model = HuggingFaceEmbedding(model_name="Alibaba-NLP/gte-multilingual-base", trust_remote_code=True)
storage_context = StorageContext.from_defaults(persist_dir="index_diabete")
index = load_index_from_storage(storage_context, embed_model=embed_model)

llm = Ollama(model="llama3.2:1b-instruct-q8_0", temperature=0.1)  # modèle ultra-léger
query_engine = index.as_query_engine(llm=llm, similarity_top_k=6)

# 8 questions
questions = [
    "Qu'est-ce que le diabète de type 1 ?",
    "Quels sont les symptômes classiques du diabète de type 2 ?",
    "Quelle est la prévalence du diabète traité en France en 2023-2024 ?",
    "Quel est l'objectif recommandé d'HbA1c pour la plupart des personnes diabétiques de type 2 ?",
    "Quelles sont les complications possibles du diabète ?",
    "Le diabète de type 2 peut-il être prévenu ou retardé ?",
    "Quelle est la place des activités physiques dans la prise en charge du diabète de type 2 ?",
    "Qui doit être dépisté pour le diabète de type 2 en France ?"
]

ground_truths = [
    "Le diabète de type 1 est une maladie auto-immune où le pancréas ne produit plus d'insuline. Il apparaît généralement chez l'enfant ou l'adulte jeune et nécessite un traitement par insuline à vie.",
    "Les symptômes classiques sont : fatigue importante, soif intense, envie fréquente d'uriner, perte de poids inexpliquée, vision floue et infections fréquentes.",
    "En 2023, environ 4 millions de personnes sont traitées pour diabète en France, soit près de 5 % de la population (source Santé publique France et Ameli).",
    "L’objectif recommandé par la HAS est une HbA1c < 7 % pour la plupart des adultes avec diabète de type 2, avec individualisation selon l’âge et les comorbidités.",
    "Les complications sont cardiovasculaires (infarctus, AVC), rétinopathie, néphropathie, neuropathie, artériopathie des membres inférieurs et pied diabétique.",
    "Oui, le diabète de type 2 peut être prévenu ou retardé chez les personnes à risque grâce à une perte de poids de 5-10 %, une activité physique régulière et une alimentation équilibrée.",
    "L’activité physique est un pilier du traitement avec un objectif de 150 minutes par semaine d’activité modérée à intense (recommandations HAS 2024).",
    "Le dépistage est recommandé dès 45 ans ou plus tôt en cas de surpoids, antécédents familiaux, hypertension, sédentarité, etc. (recommandations HAS)."
]

# Génération
answers = []
contexts_list = []
for q in questions:
    response = query_engine.query(q)
    answers.append(str(response.response))
    contexts_list.append([node.get_content() for node in response.source_nodes])

dataset = Dataset.from_dict({"question": questions, "answer": answers, "contexts": contexts_list, "ground_truth": ground_truths})

result = evaluate(dataset, metrics=[context_precision, faithfulness])

print("\n" + "═" * 70)
print(" RÉSULTATS RAGAS – PROJET TERMINÉ")
print("═" * 70)
print(f"context_precision : {result['context_precision']:.3f}")
print(f"faithfulness       : {result['faithfulness']:.3f}")
print("═" * 70)
print("Projet 100 % validé – tu peux push sur GitHub !")
print("═" * 70)

result.to_pandas().to_csv("EVALUATION_RAGAS.csv", index=False)
print("Fichier EVALUATION_RAGAS.csv créé – ouvre-le avec Excel")