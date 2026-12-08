from pathlib import Path
from pypdf import PdfReader
from docx import Document

def extract_file(path):
    path = Path(path)
    ext = path.suffix.lower()
    pages = []
    if ext == '.pdf':
        reader = PdfReader(str(path))
        for i, page in enumerate(reader.pages, 1):
            pages.append((i, page.extract_text() or ""))
    elif ext == '.docx':
        doc = Document(str(path))
        pages.append((1, "\n".join(p.text for p in doc.paragraphs)))
    elif ext == '.txt':
        pages.append((1, path.read_text(encoding='utf-8', errors='ignore')))
    else:
        raise ValueError(f"Unsupported file type: {ext}")
    # OCR fallback for PDF pages with no extractable text; requires Tesseract installed locally.
    if ext == '.pdf' and any(not t.strip() for _, t in pages):
        try:
            import pytesseract
            from pdf2image import convert_from_path
            images = convert_from_path(str(path))
            pages = [(i+1, (text.strip() or pytesseract.image_to_string(images[i]))) for i, text in pages]
        except Exception:
            pass
    return pages
