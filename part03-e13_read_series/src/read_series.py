#!/usr/bin/env python3
import pandas as pd

class MalformedInputError(Exception):
    pass

def read_series():
    index = []
    values = []
    while True:
        line = input()
        if line == "":
            break
        index_values = line.split()

        if len(index_values) != 2:
            raise MalformedInputError("Line must contain an index followed by a whitespace and the value")
        index.append(index_values[0])
        values.append(index_values[1])
        
    
    series = pd.Series(values, index=index, dtype=object)
    return series

def main():
    print(read_series())

if __name__ == "__main__":
    main()
