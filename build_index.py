# build_index.py → VERSION 100% FONCTIONNELLE (dernière !)
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.core.node_parser import SentenceSplitter
import os

print("Création de l'index RAG (30-60 secondes max)")

# Modèle embedding multilingual + français excellent + trust_remote_code obligatoire
embed_model = HuggingFaceEmbedding(
    model_name="Alibaba-NLP/gte-multilingual-base",
    trust_remote_code=True,      # ← Ligne magique qui débloque tout
    cache_folder="embed_cache"
)

# Chargement du corpus
documents = SimpleDirectoryReader("corpus", input_files=["corpus/documents_clean.jsonl"]).load_data()
print(f"   → {len(documents)} documents chargés")

# Chunking
splitter = SentenceSplitter(chunk_size=512, chunk_overlap=100)
nodes = splitter.get_nodes_from_documents(documents)
print(f"   → {len(nodes)} chunks créés")

# Indexation + sauvegarde
index = VectorStoreIndex(nodes, embed_model=embed_model)
index.storage_context.persist(persist_dir="index_diabete")

print("")
print("INDEX CRÉÉ AVEC SUCCÈS !")
print("Dossier 'index_diabete' généré")
print("Tu peux maintenant lancer : streamlit run app.py")