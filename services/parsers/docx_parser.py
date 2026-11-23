
from pathlib import Path
from docx import Document
from zipfile import BadZipFile


def parse_docx(file_path: Path) -> str:
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    try:
        document = Document(file_path)

        extracted_content = []

        for paragraph in document.paragraphs:

            if paragraph.text.strip():
                extracted_content.append(paragraph.text)

        for table in document.tables:

            for row in table.rows:

                row_data = [
                    cell.text.strip() for cell in row.cells
                ]

                extracted_content.append(" | ".join(row_data))

        return "\n".join(extracted_content)

    except (BadZipFile, ValueError) as error:
        raise ValueError(
            f"Unable to read DOCX document: {file_path.name}"
        ) from error

    except OSError as error:
        raise OSError(
            f"Error reading DOCX: {error}"
        ) from error
