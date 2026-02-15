def chunk_text(text: str, chunk_size: int, overlap: int) -> list:
    chunks = []
    step = chunk_size - overlap

    for i in range(0, len(text), step):
        chunk = text[i:i + chunk_size]
        if len(chunk) > 0:
            chunks.append(chunk)

    return chunks
