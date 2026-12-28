from core.vector_store import search_similar_chunks


def retrieve_documents(
    query: str,
    document_id: str,
    k: int = 4
):
    """
    Retrieve relevant document chunks from ChromaDB.

    Args:
        query: User's question.
        document_id: ID of the uploaded document.
        k: Maximum number of chunks to retrieve.

    Returns:
        List of relevant LangChain Document objects.
    """

    if not query or not query.strip():
        raise ValueError("Search query cannot be empty.")

    if not document_id or not document_id.strip():
        raise ValueError("Document ID is required.")

    return search_similar_chunks(
        query=query,
        k=k,
        document_id=document_id
    )


def format_retrieved_context(documents):
    """
    Convert retrieved document chunks into formatted context.

    Page numbers are included for source attribution.
    """

    if not documents:
        return "No relevant information was found."

    context_parts = []

    for index, document in enumerate(documents, start=1):

        page = document.metadata.get("page")

        # Convert zero-based PDF page index to human page number.
        page_number = page + 1 if isinstance(page, int) else "Unknown"

        context_parts.append(
            f"[Source {index} | Page {page_number}]\n"
            f"{document.page_content}"
        )

    return "\n\n".join(context_parts)