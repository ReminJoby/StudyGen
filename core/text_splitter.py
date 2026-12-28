from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(
    documents,
    chunk_size: int = 1000,
    chunk_overlap: int = 200
):
    """
    Split PDF documents into smaller text chunks.

    Original page metadata is preserved in every chunk.
    """

    if not documents:
        raise ValueError("No documents were provided for splitting.")

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    if chunk_overlap < 0:
        raise ValueError("Chunk overlap cannot be negative.")

    if chunk_overlap >= chunk_size:
        raise ValueError(
            "Chunk overlap must be smaller than chunk size."
        )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        add_start_index=True
    )

    chunks = splitter.split_documents(documents)

    if not chunks:
        raise ValueError("Text splitting did not produce any chunks.")

    return chunks