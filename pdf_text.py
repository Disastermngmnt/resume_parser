import pymupdf
from pathlib import Path


def extract_text(file_path):
    """Extracts raw text from a single PDF file."""
    try:
        doc = pymupdf.open(file_path)
        text = ""
        for page in doc:
            text += page.get_text()
        return text
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return ""


def load_resumes(input_path):
    """Returns a dictionary: {filename: text} for all PDFs found."""
    path = Path(input_path)
    resumes = {}

    if path.is_file() and path.suffix.lower() == ".pdf":
        resumes[path.name] = extract_text(path)
    elif path.is_dir():
        pdf_files = list(path.glob("*.pdf"))
        for pdf_file in pdf_files:
            resumes[pdf_file.name] = extract_text(pdf_file)

    return resumes