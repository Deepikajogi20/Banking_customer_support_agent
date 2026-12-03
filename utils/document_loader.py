
from pathlib import Path
from pypdf import PdfReader


def load_txt_file(file_path):
    """Read text from a TXT file."""
    try:
        return Path(file_path).read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return Path(file_path).read_text(encoding="latin-1")


def load_pdf_file(file_path):
    """Extract text from every page of a PDF file."""
    reader = PdfReader(str(file_path))
    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        if text.strip():
            pages.append(f"Page {page_number}\n{text}")

    return "\n\n".join(pages)


def load_documents(folder_path):
    """
    Load all TXT and PDF files from a folder.
    Return a list containing text and source filename.
    """
    folder = Path(folder_path)

    if not folder.exists():
        raise FileNotFoundError(
            f"Document folder not found: {folder}"
        )

    documents = []

    for file_path in folder.iterdir():
        if not file_path.is_file():
            continue

        suffix = file_path.suffix.lower()

        if suffix == ".txt":
            content = load_txt_file(file_path)
        elif suffix == ".pdf":
            content = load_pdf_file(file_path)
        else:
            continue

        if content.strip():
            documents.append({
                "text": content,
                "source": file_path.name
            })

    if not documents:
        raise ValueError(
            "No readable TXT or PDF documents were found."
        )

    return documents
