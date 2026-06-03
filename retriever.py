import chromadb

def build_vector_store(chunks : list[dict]) -> chromadb.Collection:

    client = chromadb.EphemeralClient()

    collection = client.get_or_create_collection(
        name="pdf_chunks",
        metadata={"hnsw:space": "cosine"}
    )

    ids = [chunk["id"] for chunk in chunks]
    embeddings = [chunk["embedding"] for chunk in chunks]
    documents = [chunk["text"] for chunk in chunks]
    metadatas = [{"page": chunk["page"]} for chunk in chunks]

    collection.add(
        ids = ids,
        embeddings=embeddings,
        documents=documents,
        metadatas=metadatas
    )

    return collection

def retrieve_chunks(question_embedding : list[float], collection : chromadb.Collection, n_results : int = 3) -> list[dict]:
    res = collection.query(
        query_embeddings=[question_embedding],
        n_results=n_results
    )

    chunks = []

    for text, meta in zip(res["documents"][0], res["metadatas"][0]):
        chunks.append({
            "text": text,
            "page": meta.get("page", "?")
        })

        return chunks
