import pymupdf

from rag.ingestion import extract_page


def test_extract_page_returns_text_page_number_and_source(tmp_path):
    # Arrange: build a tiny 2-page PDF whose content we know in advance
    pdf_path = tmp_path / "sample.pdf"
    doc = pymupdf.open()
    doc.new_page().insert_text((72, 72), "Hello first page")
    doc.new_page().insert_text((72, 72), "Hello second page")
    doc.save(pdf_path)
    doc.close()

    # Act
    pages = extract_page(pdf_path)

    # Assert
    # Assert is an instruction that check if the condition that comes right after it is true or not 
    assert len(pages) == 2
    assert pages[0]["page"] == 1  # pages are numbered from 1, not 0
    assert pages[1]["page"] == 2
    assert pages[0]["source"] == "sample.pdf"  # file name only, no folder
    assert "first page" in pages[0]["text"]
    assert "second page" in pages[1]["text"]
