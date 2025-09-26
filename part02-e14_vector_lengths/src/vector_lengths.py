#!/usr/bin/env python3

import numpy as np
#import scipy.linalg

def vector_lengths(a):
    vector_lengths = np.sqrt(np.sum(a**2, axis=1))
    return vector_lengths

def main():
    a = np.random.randn(2, 3)
    print(vector_lengths(a))

if __name__ == "__main__":
    main()
