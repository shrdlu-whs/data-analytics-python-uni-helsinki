#!/usr/bin/env python3

import numpy as np

def diamond(n):
      # Calculate the size of the matrix
    size = 2 * n - 1
    
    # Create the initial zero matrix
    arr = np.zeros((size, size), dtype=int)
    
    # Create the main diagonal and anti-diagonal using eye function
    arr += np.eye(size, dtype=int)
    arr += np.fliplr(np.eye(size, dtype=int))
    
    # Fix the center to avoid overlapping values
    arr[n - 1, n - 1] = 1
    
    return arr

def main():
    print(diamond(2))

if __name__ == "__main__":
    main()
