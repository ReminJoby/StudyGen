
from core.vector_store import get_vector_store
from core.llm import get_llm

from prompts.summary_prompt import (
    SUMMARY_MAP_PROMPT,
    SUMMARY_FINAL_PROMPT
)


def retrieve_all_document_chunks(document_id: str):
    """
    Retrieve every stored chunk belonging to a document.
    """

    if not document_id or not document_id.strip():
        raise ValueError("Document ID is required.")

    vector_store = get_vector_store()

    results = vector_store.get(
        where={"document_id": document_id},
        include=["documents", "metadatas"]
    )

    if not results["ids"]:
        raise ValueError(
            "No processed content was found for this document."
        )

    documents = []

    for content, metadata in zip(
        results["documents"],
        results["metadatas"]
    ):
        documents.append({
            "content": content,
            "metadata": metadata
        })

    # Sort by original PDF page and chunk position.
    documents.sort(
        key=lambda item: (
            item["metadata"].get("page", 0),
            item["metadata"].get("start_index", 0)
        )
    )

    return documents



def group_document_chunks(documents):
    """
    Group document chunks by their original PDF page.

    Every group contains content from only one PDF page.
    """

    if not documents:
        raise ValueError("No document chunks were provided.")

    page_groups = {}

    for document in documents:

        content = document["content"]
        metadata = document["metadata"]

        page = metadata.get("page")

        if not isinstance(page, int):
            raise ValueError(
                "A valid original PDF page number is missing."
            )

        page_number = page + 1

        if page_number not in page_groups:
            page_groups[page_number] = []

        page_groups[page_number].append(content)

    groups = []

    for page_number in sorted(page_groups):

        page_content = "\n\n".join(
            page_groups[page_number]
        )

        groups.append({
            "context": (
                f"[Original PDF Page {page_number}]\n"
                f"{page_content}"
            ),
            "source_pages": [page_number]
        })

    return groups



def generate_summary(document_id: str):
    """
    Generate a one-page study summary from an entire PDF.

    Pipeline:
    Retrieve all chunks
    -> Group chunks
    -> Generate page-aware intermediate summaries
    -> Generate final summary
    """

    if not document_id or not document_id.strip():
        raise ValueError("Document ID is required.")

    # Step 1: Retrieve all document chunks.
    documents = retrieve_all_document_chunks(document_id)

    # Step 2: Group chunks and preserve page information.
    groups = group_document_chunks(documents)

    llm = get_llm()

    intermediate_summaries = []

    # Step 3: Generate intermediate summaries.
    for index, group in enumerate(groups, start=1):

        prompt = SUMMARY_MAP_PROMPT.format(
            context=group["context"]
        )

        response = llm.invoke(prompt)

        intermediate_summaries.append(
            f"""
INTERMEDIATE SUMMARY {index}

ORIGINAL PDF PAGES IN THIS GROUP:
{group["source_pages"]}

EXTRACTED CONTENT:
{response.content}
"""
        )

    # Step 4: Combine intermediate summaries.
    combined_summaries = "\n\n".join(
        intermediate_summaries
    )

    final_prompt = SUMMARY_FINAL_PROMPT.format(
        summaries=combined_summaries
    )

    final_response = llm.invoke(final_prompt)

    # Step 5: Collect original PDF page references.
    source_pages = sorted({
        item["metadata"]["page"] + 1
        for item in documents
        if isinstance(item["metadata"].get("page"), int)
    })

    return {
        "summary": final_response.content,
        "source_pages": source_pages,
        "total_chunks": len(documents),
        "total_groups": len(groups)
    }
