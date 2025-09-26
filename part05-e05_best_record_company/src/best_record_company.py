#!/usr/bin/env python3

import pandas as pd

def best_record_company():
    charts = pd.read_csv("src/UK-top40-1964-1-2.tsv", delimiter="\t")
    # Calculate the total weeks on chart for each record company
    company_totals = charts.groupby('Publisher')['WoC'].sum()
    # Find the record company with the highest total
    best_company = company_totals.idxmax()
    # Return a DataFrame with only the songs from the best record company
    return charts[charts['Publisher'] == best_company]

def main():
    result = best_record_company()
    print(result.head())
    

if __name__ == "__main__":
    main()
