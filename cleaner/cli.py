from .read import load_csv
from .cleaning import *
import pandas as pd

def main():
    print("Welcome!")
    print("Select a DataFrame you want to clean: ")
    
    path = load_csv()
    if path is None:
        return

    df = pd.read_csv(path)
    print(df.head())

    print("Clean the entire Dataframe (d) or clean a specific column (c)")
    request = input("> ").lower()

    if request not in ("d", "c"):
        print("Please, select a valid option")
        return
    
    if request == "d":
        while True:
            print("Ehat do you want to do?")
            print("""
            1) Clean total DataFrame
            2) Remove nulls
            3) Remove duplicates
            4) Exit
            """)
            request = input("> ")

            if request == "4":
                break

            if request not in ("1", "2", "3"):
                print("Please, select a valid option")
                continue

            if request == "1":
                df = total_clean_df(df)
            elif request == "2":
                df = remove_nulls_df(df)
            elif request == "3":
                df = remove_duplicates_df(df)
            else:
                print("Invalid option")
                continue
            save_dataframe(df, path)
            print(df.head())
    
    if request == "c":
        while True:

            print("What do you want to do?")

            print("""
            1) Transform the data type of the column
            2) Remove nulls
            3) Remove duplicates
            4) Exit
            """)

            request = input("> ")
            
            if request == "4":
                break

            if request not in ("1", "2", "3"):
                print("Select a valid option\n")
                continue

            column = input("Enter the column name")

            if request == "1":
                print("Select the data type you want to transform into")
                print("""
                1) str
                2) int
                3) float
                """)
                request_type_data = input("> ")
                if request_type_data not in ("1", "2", "3"):
                    print("Please, select a valid option")
                    continue
                df = transform_type_column(column, df, request_type_data)

            elif request == "2":
                df = remove_nulls_column(column, df)

            elif request == "3":
                df = remove_duplicates_column(column, df)
                
            else:
                print("Invalid option")
                continue

            save_dataframe(df, path)
            print(df.head())