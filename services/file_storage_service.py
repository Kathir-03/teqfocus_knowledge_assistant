from pathlib import Path
import hashlib

BASE_DIR = Path(__file__).resolve().parent.parent

UPLOAD_DIR = BASE_DIR/"storage"/"uploads"

def save_uploaded_file(uploaded_file):
    UPLOAD_DIR.mkdir(parents=True,exist_ok=True)
    file_content = uploaded_file.getvalue()
    
    #file_hash = hashlib.sha256(file_content).hexdigest()
    
    extension = Path(uploaded_file.name).suffix.lower()
    
    #stored_filename = f"{file_hash}{extension}"
    
    stored_filename = f"{uploaded_file.name}{extension}" 
    
    destination = UPLOAD_DIR / stored_filename
    
    if not destination.exists():
        destination.write_bytes(file_content)
        
    return destination
    
    