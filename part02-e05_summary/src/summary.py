#!/usr/bin/env python3

import sys
import numpy as np
def summary(filename):
    ### Calculates corrected standard deviation for numbers given line by line in a file ###
    numbers = []
    with open(filename, 'r') as f:
        for line in f:
                try:
                    numbers.append(float(line))
                except ValueError:
                     continue
        numbers_np = np.array(numbers)
        sum = numbers_np.sum()
        avg = numbers_np.mean()
        # Calculate corrected standard deviation
        std_dev = numbers_np.std(ddof=1)
    return (sum,avg,std_dev)

def main():
    for filename in sys.argv[1:]:
         file_summary = summary(filename)
         print(f"File: {filename} Sum: {file_summary[0]:.6f} Average: {file_summary[1]:.6f} Stddev: {file_summary[2]:.6f} ")



if __name__ == "__main__":
    main()
