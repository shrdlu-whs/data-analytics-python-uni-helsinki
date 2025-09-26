#!/usr/bin/env python3

import numpy as np

def most_frequent_first(a, c):
    col = a[:,c]

    values, counts = np.unique(col, return_counts=True)
    sorted_values = values[np.argsort(-counts)]

    sorted_rows = []

    for val in sorted_values:
        matched_rows = a[col == val]
        sorted_rows.append(matched_rows)
    
    return np.vstack(sorted_rows)


def main():
    arr = np.array([
    [1, 2, 3],
    [4, 2, 6],
    [7, 3, 9],
    [10, 2, 12],
    [13, 3, 15],
    [16, 4, 18]
    ])

    result = most_frequent_first(arr, 1)
    print(result)

if __name__ == "__main__":
    main()
