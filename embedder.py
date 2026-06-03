import os
from openai import OpenAI
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

def get_api_key():
    try:
        return st.secrets["YOUR_JINA_KEY"]
    except (KeyError, FileNotFoundError):
        key = os.getenv("YOUR_JINA_KEY")
        if not key:
            st.error("OpenAI API key not found. Add it to .streamlit/secrets.toml")
            st.stop()
        return key

client = OpenAI(
    api_key = get_api_key(),
    base_url = "https://api.jina.ai/v1"
)

def get_embedding(text : str) -> list[float]:
    res = client.embeddings.create(
        model = "jina-embeddings-v3",
        input= text
    )
    return res.data[0].embedding

def embed_chunks(chunks : list[dict], progress_callback = None) -> list[dict]:

    for i, chunk in enumerate(chunks):
        chunk["embedding"] = get_embedding(chunk["text"])
        if progress_callback : 
            progress_callback(i+1, len(chunks))

    return chunks