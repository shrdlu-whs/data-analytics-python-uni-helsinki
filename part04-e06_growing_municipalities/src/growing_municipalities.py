#!/usr/bin/env python3

import pandas as pd

def municipalities_of_finland():
    df = pd.read_csv("src/municipal.tsv", delimiter="\t", index_col=0)
    municipalities = df.loc['Akaa':'Äänekoski']
    return municipalities

def growing_municipalities(df):
    mcp = df
    growing_mcp = mcp[mcp["Population change from the previous year, %"] > 0]
    num_mcp = mcp.shape[0]
    num_growing_mcp = growing_mcp.shape[0]
    proportion = num_growing_mcp / num_mcp
    return proportion

def main():
    mcp = municipalities_of_finland()
    print(f"Proportion of growing municipalities: {growing_municipalities(mcp):.1f}%")
    return

if __name__ == "__main__":
    main()
