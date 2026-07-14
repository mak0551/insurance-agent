import os
import pdfplumber


def read_document(file_path: str) -> str:
    """
    Reads a PDF or TXT file and returns the extracted text.
    """

    # Check if the file exists
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    # Get file extension (.pdf / .txt)
    extension = os.path.splitext(file_path)[1].lower()

    # Read TXT files
    if extension == ".txt":
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()

    # Read PDF files
    elif extension == ".pdf":
        text = ""

        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

        return text.strip()

    else:
        raise ValueError("Only PDF and TXT files are supported.")