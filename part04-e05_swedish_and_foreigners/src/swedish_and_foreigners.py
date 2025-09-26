#!/usr/bin/env python3

import pandas as pd

def municipalities_of_finland():
    df = pd.read_csv("src/municipal.tsv", delimiter="\t", index_col=0)
    municipalities = df.loc['Akaa':'Äänekoski']
    return municipalities

def swedish_and_foreigners():	
    mcp = municipalities_of_finland()
    swedish_and_foreigners = mcp[
    (mcp["Share of Swedish-speakers of the population, %"] > 5) &
    (mcp["Share of foreign citizens of the population, %"] > 5)
    ]
    population_swedish_foreigners = swedish_and_foreigners[[
        "Population","Share of Swedish-speakers of the population, %", "Share of foreign citizens of the population, %"
    ]]
    return population_swedish_foreigners

def main():
    print(swedish_and_foreigners())

if __name__ == "__main__":
    main()
