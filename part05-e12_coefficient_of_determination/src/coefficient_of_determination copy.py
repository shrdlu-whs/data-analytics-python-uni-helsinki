#!/usr/bin/env python3

import pandas as pd
from sklearn.linear_model import LinearRegression


def coefficient_of_determination():
    df = pd.read_csv("src/mystery_data.tsv", sep="\t")

    x = df.iloc[:, :-1]
    y = df.iloc[:,  -1]
    model = LinearRegression(fit_intercept=True)
    model.fit(x, y)
    return [model.score(x, y)]

def mystery_data():
    df = pd.read_csv("src/mystery_data.tsv", sep="\t")

    x = df.iloc[:, :-1]
    y = df.iloc[:,  -1] 

    model = LinearRegression(fit_intercept=False)
    r2 = []
    
    for i in range(x.shape[1]):
        xi = x.iloc[:, i].values.reshape(-1, 1)
        model.fit(xi, y)
        r2.append(model.score(xi, y))

    return r2       

def main():
    print("R2-score with feature(s) X:", coefficient_of_determination())

    r2 = mystery_data()
    print(r2)

    for i in range(1, 6):
        print(f"R2-score with feature(s) X{i}: {r2[i - 1]}")
    
if __name__ == "__main__":
    main()