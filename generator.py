import os
from openai import OpenAI
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

def get_api_key():
    try:
        return st.secrets["OPENAI_API_KEY"]
    except (KeyError, FileNotFoundError):
        key = os.getenv("OPENAI_API_KEY")
        if not key:
            st.error("OpenAI API key not found. Add it to .streamlit/secrets.toml")
            st.stop()
        return key

client = OpenAI(
     api_key = get_api_key(),
    base_url = "https://api.groq.com/openai/v1"
)

def gen_answer(question : str, chunks : list[dict]) -> dict:

    if not chunks:
        return {"answer" : "No relevent contnent found.", "sources" : []}
    
    context_parts = []
    for chunk in chunks:
        context_parts.append(f"[page {chunk['page']}] : {chunk['text']}")

    context = "\n\n".join(context_parts)

    pages = sorted(set(c["page"] for c in chunks))

    system_prompt = """You are a helpful assistant that answers questions
strictly based on the provided document context.

Rules:
- Only use information from the context provided
- Cite page numbers when referencing specific information
- If the answer is not in the context, say exactly: "I couldn't find that in this document."
- Be concise and clear"""

    user_message = f"""Context from document:{context}
    Question: {question}"""

    res = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role" : "system" , "content" : system_prompt},
            {"role" : "user" , "content" : user_message}
        ],temperature=0
    )

    return{
        "answer": res.choices[0].message.content,
        "sources": pages,
        "chunks": chunks  
    }