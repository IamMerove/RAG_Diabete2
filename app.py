# app.py → Chatbot Diabète – Streamlit (déploiement Cloud ou local)
import streamlit as st
from llama_index.core import load_index_from_storage, StorageContext
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.groq import Groq
from dotenv import load_dotenv
import os
import subprocess

if not os.path.exists("index_diabete"):
    st.info("Première exécution : création de l'index (2 minutes)...")
    subprocess.run(["python", "build_index.py"])
    st.success("Index créé !")

load_dotenv()  # Charge ta clé GROQ_API_KEY depuis .env (ou Streamlit secrets)

st.set_page_config(page_title="Info Diabète", page_icon="ℹ️", layout="centered")
st.title("ℹ️ Information Diabète – Sources officielles françaises")
st.caption("Santé publique France • HAS • Ameli • Fédération Française des Diabétiques")

# Chargement de l'index
@st.cache_resource
def get_chat_engine():
    embed_model = HuggingFaceEmbedding(
        model_name="Alibaba-NLP/gte-multilingual-base",
        trust_remote_code=True
    )
    storage_context = StorageContext.from_defaults(persist_dir="index_diabete")
    index = load_index_from_storage(storage_context, embed_model=embed_model)
    
    # Modèle Groq à jour (novembre 2025)
    llm = Groq(model="llama-3.3-70b-versatile", temperature=0.1)
    
    return index.as_chat_engine(
        chat_mode="condense_plus_context",
        llm=llm,
        similarity_top_k=6,
        system_prompt="Tu es un assistant santé publique spécialisé dans le diabète. "
                      "Tu réponds uniquement avec les informations des sources officielles françaises. "
                      "Tu es clair, bienveillant et pédagogique. "
                      "Tu termines toujours par le disclaimer sanitaire."
    )

chat_engine = get_chat_engine()

# DISCLAIMER FIXE
st.warning("""
⚠️ **Important** : Ce chatbot fournit uniquement des informations générales issues de sources officielles françaises.  
Il ne constitue pas un dispositif médical et ne remplace en aucun cas une consultation avec un professionnel de santé.  
En cas de symptôme ou de question sur votre traitement, consultez votre médecin ou appelez le 15.
""")

# Historique du chat
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Zone de saisie
if prompt := st.chat_input("Posez votre question sur le diabète..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Réflexion en cours..."):
            response = chat_engine.chat(prompt)
        st.markdown(response.response)

        # Affichage des sources
        if hasattr(response, "source_nodes") and response.source_nodes:
            with st.expander("📚 Sources utilisées"):
                for node in response.source_nodes[:5]:
                    meta = node.node.metadata
                    source = meta.get("source", "Source officielle")
                    url = meta.get("url", "")
                    if url:
                        st.caption(f"• **{source}** – [{url.split('/')[-1][:50]}...]({url})")
                    else:
                        st.caption(f"• **{source}**")

    st.session_state.messages.append({"role": "assistant", "content": response.response})