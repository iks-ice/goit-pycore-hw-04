from pathlib import Path


def get_cats_info(path: Path):
    if not path.exists():
        return
    
    with open(path, "r") as f:
        list = []
        try:
            for line in f.readlines():
                id, name, age  = line.strip().split(",")
                cat = {
                   "id": id,
                   "name": name,
                   "age": age,
                }
                list.append(cat)
            return list
        except Exception:
            return None
        
