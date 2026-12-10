from rag.ingestion import extract_corpus

def chunk_pages(pages: list[dict], chunk_size: int, overlap: int) -> list[dict]:
    if chunk_size <= overlap :
        raise ValueError("Chunk size must be strictly superior to overlap")
    if overlap < 0 :
        raise ValueError("overlap should be null or positive")
    chunked_page =[]
    step = chunk_size - overlap
    for page in pages:
        text = page["text"]
        for start in range(0, len(text), step) :
            chunked_text = text[start:start+chunk_size]
            if start != 0 and len(chunked_text) <= overlap:
                break
            chunked_page.append({"source": page["source"], "page": page["page"], "text":chunked_text})
    return(chunked_page)

if __name__ == "__main__":
    pages = extract_corpus("data")
    chunked_pages = chunk_pages(pages, 500, 20)
    print(chunked_pages)