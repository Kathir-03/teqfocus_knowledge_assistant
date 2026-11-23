from pathlib import Path

def parse_txt(file_path: Path) -> str:
    file_path = Path(file_path)
    
    if not file_path.exists():
        raise FileNotFoundError(f"file not found : {file_path}")
    
    try:
        with open (file_path,"r",encoding="utf-8") as file:
            content = file.read()
            
        return content

    except UnicodeDecodeError as error:
        raise ValueError(
            f"unable to decode document {file_path}"
        ) from error
        
    except OSError as error:
        raise OSError(
            f"Error reading document {file_path}"
        ) from error
        