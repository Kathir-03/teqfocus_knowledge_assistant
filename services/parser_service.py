
from pathlib import Path

from services.parsers.txt_parser import parse_txt
from services.parsers.pdf_parser import parse_pdf
from services.parsers.docx_parser import parse_docx


def parse_document(file_path: Path) -> str:

    file_path = Path(file_path)

    extension = file_path.suffix.lower()

    if extension == ".txt":
        return parse_txt(file_path)

    elif extension == ".pdf":
        return parse_pdf(file_path)

    elif extension == ".docx":
        return parse_docx(file_path)

    else:
        raise ValueError(f"Unsupported file format: {extension}")
