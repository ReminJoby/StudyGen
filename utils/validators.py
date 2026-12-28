from pathlib import Path


def validate_pdf(file_path: str) -> None:
    """
    Validate a PDF file before processing.

    Checks:
    - File exists
    - File has a PDF extension
    - File is not empty
    - File has a PDF header
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError("The specified PDF file does not exist.")

    if not path.is_file():
        raise ValueError("The specified path is not a file.")

    if path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    if path.stat().st_size == 0:
        raise ValueError("The uploaded PDF is empty.")

    with path.open("rb") as pdf_file:
        header = pdf_file.read(5)

    if header != b"%PDF-":
        raise ValueError("The file does not appear to be a valid PDF.")