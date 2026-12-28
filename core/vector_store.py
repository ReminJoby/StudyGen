from uuid import uuid4, uuid5, NAMESPACE_URL

from langchain_chroma import Chroma
from langchain_core.documents import Document

from config.settings import (
    CHROMA_DB_DIR,
    CHROMA_COLLECTION_NAME
)

from core.embeddings import get_embedding_model


def get_vector_store():
    """
    Initialize or connect to the persistent ChromaDB collection.
    """

    CHROMA_DB_DIR.mkdir(parents=True, exist_ok=True)

    return Chroma(
        collection_name=CHROMA_COLLECTION_NAME,
        embedding_function=get_embedding_model(),
        persist_directory=str(CHROMA_DB_DIR),
        collection_metadata={"hnsw:space": "cosine"}
    )


def create_document_id():
    """
    Generate a unique ID for an uploaded document.
    """

    return str(uuid4())


def store_document_chunks(chunks, document_id: str):
    """
    Generate embeddings and store document chunks in ChromaDB.

    Each chunk receives:
    - A unique chunk ID
    - Its original page metadata
    - Its parent document ID
    """

    if not document_id or not document_id.strip():
        raise ValueError("A valid document ID is required.")

    if not chunks:
        raise ValueError("No chunks were provided.")

    vector_store = get_vector_store()

    # Prevent processing the same document ID twice.
    existing = vector_store.get(
        where={"document_id": document_id},
        include=["metadatas"]
    )

    if existing["ids"]:
        raise ValueError(
            "This document has already been stored."
        )

    prepared_documents = []
    chunk_ids = []

    for index, chunk in enumerate(chunks):

        # Keep only metadata types supported by ChromaDB.
        metadata = {
            key: value
            for key, value in chunk.metadata.items()
            if isinstance(value, (str, int, float, bool))
        }

        metadata["document_id"] = document_id

        chunk_id = str(
            uuid5(
                NAMESPACE_URL,
                f"{document_id}:{index}"
            )
        )

        metadata["chunk_id"] = chunk_id

        prepared_documents.append(
            Document(
                page_content=chunk.page_content,
                metadata=metadata
            )
        )

        chunk_ids.append(chunk_id)

    vector_store.add_documents(
        documents=prepared_documents,
        ids=chunk_ids
    )

    return len(prepared_documents)


def search_similar_chunks(
    query: str,
    k: int = 4,
    document_id: str = None
):
    """
    Retrieve the most relevant chunks for a query.

    Optionally restrict retrieval to a particular document.
    """

    if not query or not query.strip():
        raise ValueError("Search query cannot be empty.")

    if k <= 0:
        raise ValueError("Number of results must be positive.")

    vector_store = get_vector_store()

    search_filter = None

    if document_id:
        search_filter = {
            "document_id": document_id
        }

    return vector_store.similarity_search(
        query=query,
        k=k,
        filter=search_filter
    )