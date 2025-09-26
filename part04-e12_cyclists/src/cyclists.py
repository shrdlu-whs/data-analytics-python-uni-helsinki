#!/usr/bin/env python3

import pandas as pd

def cyclists():
    cyclists = pd.read_csv("src/Helsingin_pyorailijamaarat.csv", delimiter=";")
    print(cyclists.head())
    cyclists = cyclists.dropna(how='all')
    cyclists = cyclists.dropna(how='all', axis=1)
    return cyclists


def main():
    cyclists_cleaned = cyclists()
    print(cyclists_cleaned.head())
if __name__ == "__main__":
    main()
