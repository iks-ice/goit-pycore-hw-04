from pathlib import Path

def get_path(main_file, *path_parts):
    return Path(main_file).resolve().parent.joinpath(*path_parts)
