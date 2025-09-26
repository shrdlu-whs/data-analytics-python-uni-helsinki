#!/usr/bin/env python3

import pandas as pd

def subsetting_by_positions():
    df = pd.read_csv("src/UK-top40-1964-1-2.tsv", delimiter="\t", index_col=0)
    print(df.head())
    top_10 = df.loc[0:10, [
    "Title",
    "Artist"
    ]]
    return top_10

def main():
    print(subsetting_by_positions())

if __name__ == "__main__":
    main()
