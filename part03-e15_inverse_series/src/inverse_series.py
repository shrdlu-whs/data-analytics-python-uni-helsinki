#!/usr/bin/env python3

import pandas as pd

def inverse_series(s):
    return pd.Series(s.index, s.values)

def main():
    L1=[2,3,4]
    index = ["a","b","c"]
    series = pd.Series(L1, index=index)
    inv_series = inverse_series(series)
    print(inv_series)

if __name__ == "__main__":
    main()
