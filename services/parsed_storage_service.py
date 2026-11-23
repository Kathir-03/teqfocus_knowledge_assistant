
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
PARSED_DIR = BASE_DIR / "storage" / "parsed"


def store_parsed_text(source_path: Path, content: str) -> Path:

    source_path = Path(source_path)

    # Create parsed directory if it doesn't exist
    PARSED_DIR.mkdir(parents=True, exist_ok=True)

    # Use the original stored filename's unique stem
    parsed_path = PARSED_DIR / f"{source_path.stem}.txt"

    # Save extracted text
    parsed_path.write_text(content, encoding="utf-8")

    return parsed_path
