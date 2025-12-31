import pandas as pd
from typing import Optional
from pathlib import Path

#Function column

def transform_type_column(column: str, df: pd.DataFrame, type: str) -> Optional[pd.DataFrame]:
    if column not in df.columns:
        print(f"Column '{column}' not found")
        return None
    if type == "1":
        df[column] = df[column].astype(str)
    elif type == "2":
        df[column] = pd.to_numeric(df[column], errors="coerce").astype("Int64")
    elif type == "3":
        df[column] = pd.to_numeric(df[column], errors="coerce")
    return df

def remove_nulls_column(column: str, df: pd.DataFrame) -> Optional[pd.DataFrame]:
    
    if column not in df.columns:
        print(f"Column '{column}' not fount")
        return None
    
    new_df = df.dropna(subset=[column])
    return new_df

def remove_duplicates_column(column:str, df: pd.DataFrame) -> Optional[pd.DataFrame]:

    if column not in df.columns:
        print(f"Column '{column}' not fount")
        return None
    
    new_df = df.drop_duplicates(subset=[column])
    return new_df

#Functions DataFrames

def remove_duplicates_df(df: pd.DataFrame) -> pd.DataFrame:
    return df.drop_duplicates()

def remove_nulls_df(df: pd.DataFrame) -> pd.DataFrame:
    return df.dropna()

def total_clean_df(df: pd.DataFrame) -> pd.DataFrame:
    df = remove_duplicates_df(df)
    df = remove_nulls_df(df)
    return df

def save_dataframe(df: pd.DataFrame, original_path: Path) -> Path:
    desktop = Path.home() / "Desktop"
    output_dir = desktop / "cleaned_files"
    output_dir.mkdir(exist_ok=True)

    output_name = f"{original_path.stem}_cleaned{original_path.suffix}"
    output_path = output_dir / output_name

    df.to_csv(output_path, index=False)
    print(f"File saved on Desktop: {output_path}")
    return output_path