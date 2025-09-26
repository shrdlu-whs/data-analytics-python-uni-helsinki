#!/usr/bin/env python3

import scipy.stats
import numpy as np

def load():
    import pandas as pd
    iris_data =  pd.read_csv("src/iris.csv").drop('species', axis=1)
    print(iris_data.info())
    return iris_data

def lengths():
    iris_data = load()
    sepal_length = iris_data['sepal_length']
    petal_length = iris_data['petal_length']
    correlation = scipy.stats.pearsonr(sepal_length, petal_length)[0]
    return correlation

def correlations():
    iris_data = load()
    correlations = np.corrcoef(iris_data, rowvar = False)
    return correlations

def main():

    print(lengths())
    print(correlations())

if __name__ == "__main__":
    main()
