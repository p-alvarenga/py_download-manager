class File:
    fname: str = ""
    ftype: str = ""
    fpath: str = ""

    def __init__(self, fname: str = "", ftype: str = "", fpath: str = ""): 
        self.fname = fname 
        self.ftype = ftype
        self.fpath = fpath 

    def __str__(self):
        return f"name: {self.fname}, type: {self.ftype} [path: {self.fpath}]"

    def abs_path(self) -> str: 
        return f"{self.fpath}/{self.fname}.{self.ftype}"
