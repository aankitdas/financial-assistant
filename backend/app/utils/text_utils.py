from typing import List


def clean_text(text: str) -> str:
    return " ".join(text.replace("\r", " ").split())


def chunk_text(text: str, max_chars: int, overlap: int) -> List[str]:
    normalized = clean_text(text)
    if not normalized:
        return []

    chunks: List[str] = []
    start = 0
    while start < len(normalized):
        end = min(start + max_chars, len(normalized))
        chunk = normalized[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end == len(normalized):
            break
        start = max(0, end - overlap)
    return chunks
