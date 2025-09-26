#!/usr/bin/env python3
import pandas as pd

def create_series(L1, L2):
    index = ["a","b","c"]
    series1 = pd.Series(L1, index=index, dtype=object)
    series2 = pd.Series(L2, index=index, dtype=object)
    return (series1, series2)
    
def modify_series(s1, s2):
    value = pd.Series(s2["b"], index = ["d"])
    s1_new = pd.concat([s1, value])
    s2_new = s2.drop("b")
    return (s1_new, s2_new)
    
def main():
    L1=[2,3,4]
    L2=[9,8,7]    

    s1, s2 = create_series(L1, L2)
    print(s1, s2)
    s1, s2 = modify_series(s1, s2)
    print(s1, s2)
    sum = s1 + s2
    print(sum)
    
if __name__ == "__main__":
    main()
