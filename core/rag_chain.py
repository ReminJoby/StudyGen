from prompts.rag_prompt import RAG_SYSTEM_PROMPT

from core.retriever import (
    retrieve_documents,
    format_retrieved_context
)

from core.llm import get_llm


def generate_rag_response(
    question: str,
    document_id: str,
    k: int = 4
):
    """
    Generate an answer using retrieved document context.

    Pipeline:
    Question -> Retrieval -> Context formatting
    -> Prompt construction -> Groq -> Answer
    """

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    if not document_id or not document_id.strip():
        raise ValueError("Document ID is required.")

    # Step 1: Retrieve relevant chunks
    documents = retrieve_documents(
        query=question,
        document_id=document_id,
        k=k
    )

    # Step 2: Stop if no relevant information is retrieved
    if not documents:
        return {
            "answer": (
                "I couldn't find relevant information "
                "in the uploaded document to answer this question."
            ),
            "sources": []
        }

    # Step 3: Format retrieved context
    context = format_retrieved_context(documents)

    # Step 4: Construct the prompt
    prompt = RAG_SYSTEM_PROMPT.format(
        context=context,
        question=question
    )

    # Step 5: Generate response using Groq
    llm = get_llm()
    response = llm.invoke(prompt)

    return {
        "answer": response.content,
        "sources": documents
    }