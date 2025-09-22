# import os 
from pathlib import Path

from file_handling.file_class import File

def scan(path: Path) -> list[File] | None:  
    files: list[File] = []
    
    # NOTE: verify if dir exist
    try: 
        for f in path.iterdir():
            if f.is_file():
                files.append(File(f.stem, f.suffix.lstrip("."), str(path.resolve())))

    except Exception as e: 
        print(f"[error] {e}")
        return None

    return files
