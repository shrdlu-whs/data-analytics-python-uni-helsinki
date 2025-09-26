#!/usr/bin/env python3

import pandas as pd

def municipalities_of_finland():
    df = pd.read_csv("src/municipal.tsv", delimiter="\t", index_col=0)
    print(df.head())
    municipalities = df.loc['Akaa':'Äänekoski']
    return municipalities
    
def main():
    print(municipalities_of_finland())
    
if __name__ == "__main__":
    main()
