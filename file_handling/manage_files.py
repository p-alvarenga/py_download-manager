import os 
import shutil
from pathlib import Path

from file_handling.file_class import File


def organize_files(files: list[File], path: Path) -> bool: 
    os.chdir(path) 

    for f in files: 
        try:
            os.mkdir(f.ftype)
        except FileExistsError: 
             pass
        
        shutil.move(f.abs_path(), f"{f.fpath}/{f.ftype}/{f.fname}.{f.ftype}") 

        print(f"{f.fpath}/{f.fname}.{f.ftype}")

    return True;
