# app.py → VERSION 100% FONCTIONNELLE SUR STREAMLIT CLOUD (novembre 2025)
import streamlit as st
import os
import zipfile

# === 1. DÉZIPPAGE DE L'INDEX AVANT TOUT AFFICHAGE (pas de st avant ça) ===
if not os.path.exists("index_diabete") and os.path.exists("index_diabete.zip"):
    with zipfile.ZipFile("index_diabete.zip", 'r') as zip_ref:
        zip_ref.extractall(".")
    # Ne rien afficher ici, Streamlit Cloud déteste st avant set_page_config

# === 2. MAINTENANT on peut faire du Streamlit ===
st.set_page_config(page_title="Info Diabète", page_icon="ℹ️", layout="centered")

from llama_index.core import load_index_from_storage, StorageContext
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.groq import Groq
from dotenv import load_dotenv

load_dotenv()

st.title("ℹ️ Information Diabète – Sources officielles françaises")
st.caption("Santé publique France • HAS • Ameli • Fédération Française des Diabétiques")

@st.cache_resource
def get_chat_engine():
    embed_model = HuggingFaceEmbedding(model_name="Alibaba-NLP/gte-multilingual-base", trust_remote_code=True)
    storage_context = StorageContext.from_defaults(persist_dir="index_diabete")
    index = load_index_from_storage(storage_context, embed_model=embed_model)
    llm = Groq(model="llama-3.3-70b-versatile", temperature=0.1)
    return index.as_chat_engine(chat_mode="condense_plus_context", llm=llm, similarity_top_k=6)

chat_engine = get_chat_engine()

# Disclaimer
st.warning("⚠️ Ce chatbot ne remplace pas un médecin. Consultez toujours un professionnel de santé.")

# Chat
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Posez votre question sur le diabète..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        with st.spinner("Réflexion..."):
            response = chat_engine.chat(prompt)
        st.markdown(response.response)
    st.session_state.messages.append({"role": "assistant", "content": response.response})