import sys
from colorama import Style, Fore, Back
from visualizer import visualizer
from pathlib import Path


def main():
    args = sys.argv

    if len(args) < 2:
        print(Fore.RED + "Path to directory is required")
        print(Style.RESET_ALL)
        return
   
    path = Path(args[1])
    visualizer(path)

if __name__ == "__main__":
    main()