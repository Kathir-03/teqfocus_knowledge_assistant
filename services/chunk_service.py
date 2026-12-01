from langchain_text_splitters import CharacterTextSplitter
from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent.parent
UPLOAD_DIR =  BASE_DIR/"storage"/"chunks"

def fixed_size_chunk(file_path: Path,uploaded_file):
    file_path = Path(file_path)
    UPLOAD_DIR.mkdir(parents=True, exist_ok = True)
    
    file_name = Path(uploaded_file.name).stem
    output_path = UPLOAD_DIR/f"{file_name}.json"
    
    text = file_path.read_text(encoding="utf-8")
    splitter = CharacterTextSplitter(separator="",chunk_size = 500 , chunk_overlap = 50)
    chunks = splitter.split_text(text)
    
    data = [
        {"chunk_id":idx , "source":file_path.name , "text":chunk}
        for idx, chunk in enumerate(chunks)
    ]
    
    with output_path.open("w",encoding="utf-8") as f:
        json.dump(data,f,indent=4,ensure_ascii=False)

