#!/usr/bin/env python3

import pandas as pd
import numpy as np

def cities():
    index = ["Helsinki", "Espoo", "Tampere", "Vantaa", "Oulu"]
    columns = ["Population", "Total area"]
    population = np.array([643272, 279044, 231853, 223027, 201810])
    total_area = np.array([715.48, 528.03, 689.59, 240.35, 3817.52])
    return pd.DataFrame({columns[0]: population, columns[1]:total_area}, index=index)
    
def main():
    print(cities())
    
if __name__ == "__main__":
    main()
