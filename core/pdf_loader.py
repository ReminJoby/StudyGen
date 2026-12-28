from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader

from utils.validators import validate_pdf


def load_pdf(file_path: str):
    """
    Load a PDF and extract its text page by page.

    Returns:
        A list of LangChain Document objects.
        Each document contains extracted text and page metadata.
    """

    validate_pdf(file_path)

    try:
        loader = PyPDFLoader(str(Path(file_path)))
        documents = loader.load()

        if not documents:
            raise ValueError("No pages could be extracted from the PDF.")

        has_text = any(
            document.page_content.strip()
            for document in documents
        )

        if not has_text:
            raise ValueError(
                "No readable text was found in the PDF. "
                "It may contain scanned images instead of selectable text."
            )

        return documents

    except ValueError:
        raise

    except Exception as error:
        raise RuntimeError(
            f"Failed to load PDF: {error}"
        ) from error