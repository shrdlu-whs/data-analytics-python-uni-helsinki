#!/usr/bin/env python3

import numpy as np
import math

def first_half_second_half(a):
    m = math.floor(a.shape[1] / 2)
    print(m)
    first_half = np.sum(a[:, :m], axis=1)
    second_half = np.sum(a[:, m:], axis=1)
    mask = first_half > second_half
    result = a[mask]
    return np.array(result)

def main():
    a = np.array([[1, 3, 4, 2],
    [2, 2, 1, 2]])
    print(first_half_second_half(a))
    

if __name__ == "__main__":
    main()
