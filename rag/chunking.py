from rag.ingestion import extract_corpus

def chunk_pages(pages: list[dict], chunk_size: int, overlap: int) -> list[dict]:
    chunked_page =[]
    step = chunk_size - overlap
    for page in pages:
        text = page["text"]
        for start in range(0, len(text), step) :
            text_sliced_with_overlap = text[start:start+chunk_size]
            chunked_page.append({"source": page["source"], "page": page["page"], "text":text_sliced_with_overlap})
    return(chunked_page)

if __name__ == "__main__":
    pages = extract_corpus("data")
    # print(type(pages))            # <class 'list'>
    # print(len(pages))             # number of pages in the whole corpus
    # print(pages[0].keys())        # dict_keys(['page', 'text', 'source'])
    # print(pages[0], "page 2", pages[1])   # first 1000 characters of the first page
    chunked_pages = chunk_pages(pages, 500, 20)
    print(chunked_pages)