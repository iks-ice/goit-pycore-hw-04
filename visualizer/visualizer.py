from pathlib import Path
from colorama import Fore, Back, Style


def visualizer (path: Path, offset=""):
    if not path.exists():
        print(Fore.RED + "Directory does not exist")
        print(Style.RESET_ALL)
        return
    
    print(Fore.BLUE + offset + path.name + "/")
    Style.RESET_ALL

    if not offset:
        offset = " " * 3
    else:
        offset *= 2
    
    for el in path.iterdir():
        if el.is_dir():
            visualizer(el, offset)
        else:
            print(Fore.GREEN + offset + el.name[:25])
