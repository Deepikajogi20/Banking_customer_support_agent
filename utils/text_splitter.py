
def split_text(text, chunk_size=700, chunk_overlap=100):
    """Split text into overlapping chunks."""
    if not text or not text.strip():
        return []

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError(
            "chunk_overlap must be non-negative and smaller than chunk_size."
        )

    text = " ".join(text.split())
    chunks = []
    start = 0

    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end == len(text):
            break

        start = end - chunk_overlap

    return chunks


def split_documents(documents, chunk_size=700, chunk_overlap=100):
    """Split loaded documents and preserve their source filenames."""
    all_chunks = []

    for document in documents:
        text = document["text"]
        source = document["source"]

        chunks = split_text(
            text,
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

        for chunk_number, chunk in enumerate(chunks, start=1):
            all_chunks.append({
                "text": chunk,
                "source": source,
                "chunk_number": chunk_number
            })

    return all_chunks
