import argparse

def get_parser(): 
    parser = argparse.ArgumentParser(description="File Handling Program")

    parser.add_argument(
        "--path",
        type=str, 
        required=True, 
        help="The directory to be automatically managed"
    )
    
    return parser
