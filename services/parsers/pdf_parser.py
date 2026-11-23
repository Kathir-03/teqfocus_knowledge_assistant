from pathlib import Path
import fitz

def parse_pdf(filepath: Path) -> str:
    file_path = Path(filepath)
        
    if not file_path.exists():
        raise FileNotFoundError(f"file not found : {file_path}")
    
    try:
        extracted_pages = []
        
        with fitz.open(file_path) as document:
            for page_number , page in enumerate(document,start=1):
                page_content = page.get_text("text")
                
                extracted_pages.append(
                    f"page number : {page_number}\n{page_content }"
                )
                
        return "\n".join(extracted_pages)
    
    except (fitz.FileDataError, RuntimeError) as error:
        raise ValueError(
            f"Unable to extract text from PDF: {file_path.name}"
        ) from error

    except OSError as error:
        raise OSError(
            f"Error reading PDF: {error}"
        ) from error