import fitz

def extract_text(file_bytes: bytes) -> list[dict]:

    doc = fitz.open(stream=file_bytes, filetype="pdf")
    pages = []

    for page_num in range(len(doc)):
        page = doc[page_num]
        raw_text = page.get_text()

        cleaned_data = " ".join(raw_text.split())
        if cleaned_data:
            pages.append({
                "page" : page_num + 1,
                "text" : cleaned_data
            })
    
    doc.close()
    return pages

def get_full_text(pages : list[dict]) -> str:
    return " ".join(p["text"] for p in pages)