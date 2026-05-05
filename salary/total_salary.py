from pathlib import Path


def total_salary(path: Path):
    print(path)
    if not path.exists():
        return
    
    with open(path, "r") as f:
        total = 0
        average = 0
        count = 0
        try:
            for line in f.readlines():
                _, salary = line.strip().split(",")
                total += float(salary)
                count += 1
                average = total / count
            return (total, average)
        except Exception:
            return None
        
