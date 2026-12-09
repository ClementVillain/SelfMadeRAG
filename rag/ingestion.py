import pymupdf
from pathlib import Path 



def extract_page(pdf_path: Path) -> list[dict]:
    doc = pymupdf.open(pdf_path)
    Pages = []
    for page, text in enumerate(doc, start=1):
        text = text.get_text()
        Pages.append({"page" : page, "text" : text, "source" : pdf_path.name})
    doc.close()
    return(Pages)

def extract_corpus(folder):
    folder_path = Path(folder)
    Documents_ingested = []
    for file in sorted(folder_path.glob("*.pdf")):
        Documents_ingested.extend(extract_page(file))
    return(Documents_ingested)

if __name__ == "__main__":
    pages = extract_corpus("data")
    print(pages)
 