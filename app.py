import streamlit as st
from extractor import extract_text, get_full_text
from chunker import chunk_text
from embedder import embed_chunks, get_embedding
from retriever import build_vector_store, retrieve_chunks
from embedder import get_embedding
from generator import gen_answer

st.set_page_config(
    page_title="AskMyPDF",
    layout="wide",
    initial_sidebar_state="expanded"
)

with st.sidebar:
    st.title("Ask_My_PDF")
    st.caption("Chat with any PDF — powered by RAG")
    st.divider()

    if "pages" in st.session_state:
        st.metric("Pages", len(st.session_state.pages))
    if "chunks" in st.session_state:
        st.metric("Chunks", len(st.session_state.chunks))
    if "messages" in st.session_state:
        st.metric("Questions asked", len([m for m in st.session_state.messages if m["role"]=="user"]))

    st.divider()
    st.caption("Built with Streamlit + OpenAI")

st.title("Ask_my_pdf")
st.caption("Upload the PDF file and ask quetion about it.")

file_upload = st.file_uploader(
    "Upload your pdf",
    type=["pdf"],
    help = "Max 10mb, Text based PDFs is good"
)

if file_upload and "vector_store" not in st.session_state:
    steps = st.columns(4)
    steps[0].info("Extracting text...")
    steps[1].warning("Chunking...")
    steps[2].warning("Embedding...")
    steps[3].warning("Indexing...")


    file_bytes = file_upload.read()
    pages = extract_text(file_bytes)
    st.session_state.pages = pages
    steps[0].success(f"{len(pages)} pages")


    chunks = chunk_text(pages)
    st.session_state.chunks_raw = chunks
    steps[1].success(f"{len(chunks)} chunks")

    progress = st.progress(0, "Embedding chunks...")
    def cb(cur, tot): progress.progress(cur/tot, f"Embedding {cur}/{tot}...")
    
    try:
        embedded = embed_chunks(chunks, progress_callback=cb)
    except Exception as e:
        if "api_key" in str(e).lower():
            st.error("OpenAI API key is invalid or missing. Check your secrets.")
        elif "rate_limit" in str(e).lower():
            st.error("OpenAI rate limit hit. Wait 60 seconds and try again.")
        else:
            st.error(f"Embedding failed: {e}")
        st.stop()

    st.session_state.chunks = embedded
    progress.empty()
    steps[2].success("Embedded")

    st.session_state.vector_store = build_vector_store(embedded)
    steps[3].success("Ready")



if file_upload is not None:
    if "pages" not in st.session_state or "full_text" not in st.session_state:
        with st.spinner("Reading yout pdf.."):
            if "file_bytes" not in st.session_state:
                st.session_state.file_bytes = file_upload.getvalue()
            pages = extract_text(st.session_state.file_bytes)
            st.session_state.pages = pages
            st.session_state.full_text = get_full_text(pages)

if "pages" in st.session_state:
    st.success(f"Loaded {len(st.session_state.pages)} pages")
    with st.expander("preview extracted text"):
        st.write(st.session_state.full_text[:500] + "...")

if "pages" in st.session_state:
    if st.button("Clear and upload new pdf"):
        for key in list (st.session_state.keys()):
            del st.session_state[key]
        st.rerun()

if "pages" in st.session_state and "chunks" not in st.session_state:
    st.subheader("Processing started....")

    with st.spinner("Doc splitting into chunks.."):
        full_text = get_full_text(st.session_state.pages)
        chunks = chunk_text(st.session_state.pages)
        st.session_state.chunks_raw = chunks

    st.write(f"Created {len(chunks)} chunks")

    st.write("Creating embeddingd.It may take some time.")
    progress_bar = st.progress(0)
    status = st.empty()

    def update_progress(current, total):
        progress_bar.progress(current/total)
        status.write(f"Embedding chunk {current}/{total}..")

    embedded = embed_chunks(chunks, progress_callback=update_progress)
    st.session_state.chunks = embedded
    status.empty()
    st.success(f"Ready! {len(embedded)} chunks embedded")  


if "chunks" in st.session_state and "vector_store" not in st.session_state:
    with st.spinner("Building search index..."):
        st.session_state.vector_store = build_vector_store(
            st.session_state.chunks
        )
        st.success("Search index ready.")

if "vector_store" in st.session_state:
    st.divider()
    st.subheader("Ask question about the Pdf")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg.get("sources"):
                st.caption(f"sources : pages{','.join(str(p) for p in msg['sources'])}")

    if question := st.chat_input("Ask something about the PDF."):
        with st.chat_message("user"):
            st.markdown(question)
        st.session_state.messages.append({
            "role" : "user",
            "content" : question
        })

        with st.chat_message("Assistant."):
            with st.spinner("Thinking"):
                q_vec = get_embedding(question)
                relevant_chunks = retrieve_chunks(q_vec,st.session_state.vector_store)
                result = gen_answer(question, relevant_chunks)


            st.markdown(result["answer"])
            if result["sources"]:
                st.caption(f"sources: pages{'.'.join(str(p) for p in result['sources'])}")

            with st.expander("View source chunks"):
                for i, chunk in enumerate(result["chunks"]):
                    st.write(f"page {chunk['page']} : {chunk['text'][:250]}...")
            
        
        st.session_state.messages.append(
            {
            "role": "assistant",
            "content": result["answer"],
            "sources": result["sources"]
            }
        )