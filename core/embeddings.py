from functools import lru_cache

from langchain_huggingface import HuggingFaceEmbeddings

from config.settings import (
    EMBEDDING_MODEL,
    EMBEDDING_DEVICE
)


@lru_cache(maxsize=1)
def get_embedding_model():
    """
    Initialize and cache the HuggingFace embedding model.

    The model is loaded only once during the application session.
    """

    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={
            "device": EMBEDDING_DEVICE
        },
        encode_kwargs={
            "normalize_embeddings": True
        }
    )


def generate_embedding(text: str):
    """
    Convert a text string into a numerical vector.
    """

    if not text or not text.strip():
        raise ValueError("Cannot generate an embedding for empty text.")

    model = get_embedding_model()

    return model.embed_query(text)