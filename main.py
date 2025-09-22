from pathlib import Path
from file_handling import cli, manage_files, scan

def main(): 
    args = cli.get_parser().parse_args()
       
    path: Path = Path(args.path) # CHECK PATH

    files = scan.scan(path)

    if files:
        manage_files.organize_files(files, args.path); 

if __name__ == "__main__":
    main()
