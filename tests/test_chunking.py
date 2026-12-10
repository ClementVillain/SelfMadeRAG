import pytest

from rag.chunking import chunk_pages


def make_page(text: str, page: int = 1, source: str = "a.pdf") -> dict:
    """Build the same dict shape that the ingestion step produces."""
    return {"source": source, "page": page, "text": text}


def texts(chunks: list[dict]) -> list[str]:
    return [chunk["text"] for chunk in chunks]


def test_sliding_window_overlaps_and_drops_redundant_tail():
    # step = 4 - 1 = 3 -> starts at 0, 3, 6, (9 is dropped: "J" is already in the previous chunk)
    chunks = chunk_pages([make_page("ABCDEFGHIJ")], chunk_size=4, overlap=1)
    assert texts(chunks) == ["ABCD", "DEFG", "GHIJ"]


def test_short_page_is_kept_as_a_single_chunk():
    # Regression: without the `start != 0` check, a page shorter than the overlap vanished.
    chunks = chunk_pages([make_page("OK")], chunk_size=10, overlap=3)
    assert texts(chunks) == ["OK"]


def test_empty_page_gives_no_chunk():
    assert chunk_pages([make_page("")], chunk_size=10, overlap=3) == []


def test_each_chunk_keeps_its_own_source_and_page():
    pages = [
        make_page("ABCDEFGH", page=1, source="a.pdf"),
        make_page("STUVWXYZ", page=2, source="b.pdf"),
    ]
    chunks = chunk_pages(pages, chunk_size=4, overlap=0)

    assert [(c["source"], c["page"]) for c in chunks] == [
        ("a.pdf", 1),
        ("a.pdf", 1),
        ("b.pdf", 2),
        ("b.pdf", 2),
    ]
    assert texts(chunks) == ["ABCD", "EFGH", "STUV", "WXYZ"]


@pytest.mark.parametrize("overlap", [4, 5])
def test_overlap_greater_or_equal_to_chunk_size_raises(overlap):
    with pytest.raises(ValueError):
        chunk_pages([make_page("ABCDEFGHIJ")], chunk_size=4, overlap=overlap)


def test_negative_overlap_raises():
    with pytest.raises(ValueError):
        chunk_pages([make_page("ABCDEFGHIJ")], chunk_size=4, overlap=-1)
def test_zero_overlap_is_allowed():
    chunks = chunk_pages([make_page("ABCDEFGHIJ")], chunk_size=4, overlap=0)
    assert texts(chunks) == ["ABCD", "EFGH", "IJ"]   
