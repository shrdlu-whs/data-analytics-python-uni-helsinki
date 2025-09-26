#!/usr/bin/env python3

import pandas as pd
import numpy as np

def repl(m):
    return m.group(1)
def repl_nan(m):
    return np.nan

def tidy_name(name):
    if pd.isnull(name):
        return name
    parts = name.split(',')
    if len(parts) == 2:
        return f"{parts[1].strip().capitalize()} {parts[0].strip().capitalize()}"
    return name.title()

def cleaning_data():
    data = pd.read_csv("src/presidents.tsv", delimiter="\t")
    # Replace missing data with nan and convert to float
    data["Last"] = data["Last"].str.replace("-",repl_nan, regex=True)
    data["Last"] = data["Last"].map(float)
    # Truncate year and convert to int
    data["Start"] = data["Start"].str.replace(".*(\d{4}).*",repl, regex=True)
    data["Start"] = data["Start"].map(int)
    # Replace seasons and convert to int
    data["Seasons"] = data["Seasons"].str.replace("two","2")
    data["Seasons"] = data["Seasons"].map(int)
    # Clean up names in columnse President and Vice-president
    data['President'] = data['President'].apply(tidy_name)
    data['Vice-president'] = data['Vice-president'].apply(tidy_name)

    print(data)
    return data



def main():
    cleaning_data()

if __name__ == "__main__":
    main()
