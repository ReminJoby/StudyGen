from functools import lru_cache

from langchain_groq import ChatGroq

from config.settings import (
    GROQ_API_KEY,
    GROQ_MODEL,
    GROQ_TEMPERATURE,
    GROQ_MAX_RETRIES
)


@lru_cache(maxsize=1)
def get_llm():
    """
    Initialize and cache the Groq language model.

    The model is initialized only once and reused
    throughout the application session.
    """

    if not GROQ_API_KEY:
        raise ValueError(
            "GROQ_API_KEY is missing. "
            "Please add it to your .env file."
        )

    return ChatGroq(
        model=GROQ_MODEL,
        temperature=GROQ_TEMPERATURE,
        max_retries=GROQ_MAX_RETRIES,
        api_key=GROQ_API_KEY
    )


def generate_response(prompt: str):
    """
    Generate a response using the configured Groq model.
    """

    if not prompt or not prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    llm = get_llm()

    response = llm.invoke(prompt)

    return response.content