from app.utils.text_utils import chunk_text


def test_chunking_overlap():
    text = "A" * 1200
    chunks = chunk_text(text, max_chars=500, overlap=100)
    assert len(chunks) >= 3
    assert len(chunks[0]) <= 500
