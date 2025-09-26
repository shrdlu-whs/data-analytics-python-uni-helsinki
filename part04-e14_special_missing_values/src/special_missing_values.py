#!/usr/bin/env python3

import pandas as pd
import numpy as np

def special_missing_values():
    data = pd.read_csv("src/UK-top40-1964-1-2.tsv", delimiter="\t")
    # Replace special missing value types
    data["Pos"] = data["Pos"].replace("New", None)
    data["Pos"] = data["Pos"].replace("Re", None)
    data["LW"] = data["LW"].replace("New", None)
    data["LW"] = data["LW"].replace("Re", None)
    # Map current and LW position to int for comparison
    data["Pos"] = pd.to_numeric(data["Pos"], errors="coerce", downcast="integer")
    data["LW"] =  pd.to_numeric(data["LW"], errors="coerce", downcast="integer")
    # Filter for dropping charts position
    data_dropping = data[data["Pos"] > data["LW"]]
    print(data_dropping.head())
    return data_dropping

def main():
    special_missing_values()

if __name__ == "__main__":
    main()
