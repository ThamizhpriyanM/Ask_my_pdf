def chunk_text(pages: list[dict], chunk_size = 500, overlap = 50) -> list[dict]:
    chunks =[]
    chunk_id = 0

    for page_dict in pages:
        page_num = page_dict["page"]
        text = page_dict["text"]
        start = 0

        while start < len(text):
            end = min(start + chunk_size, len(text))
            chunk_text = text[start:end]

            if chunk_text.strip():
                chunks.append({
                    "id": f"chunk_{chunk_id}",
                    "text": chunk_text,
                    "page": page_num,   
                })
                chunk_id += 1
            
            start += chunk_size - overlap 

            if start >= len(text):
                break
            
    return chunks