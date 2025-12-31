from pathlib import Path
import pandas as pd
from typing import Optional

def load_csv() -> Optional[Path]:
    file_path = input("Enter CSV file path: ").strip()

    path = Path(file_path)

    if not path.exists():
        print("File no found")
        return None
    
    if path.suffix.lower() != ".csv":
        print("Not a CSV file")
        return None
    
    return path