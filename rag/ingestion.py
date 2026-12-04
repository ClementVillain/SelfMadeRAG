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

if __name__ == "__main__":
    first_pdf = next(Path("data").glob("*.pdf"))   # first PDF found
    pages = extract_page(first_pdf)
    print(len(pages))
    print(pages[0])