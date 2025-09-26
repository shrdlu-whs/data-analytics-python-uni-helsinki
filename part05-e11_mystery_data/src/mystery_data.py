#!/usr/bin/env python3

import pandas as pd
from sklearn.linear_model import LinearRegression

def mystery_data():
    data =  pd.read_csv("src/mystery_data.tsv",delimiter="\t")
    # Split features and response data
    x = data.iloc[:,0:5].to_numpy()
    y = data.iloc[:,-1].to_numpy()
    model = LinearRegression(fit_intercept=False)
    model.fit(x, y)
    return model.coef_

def main():
    coefficients = mystery_data()
    print(coefficients)
    for idx, coeff in enumerate(coefficients):
        print(f"Coefficient of X{idx} is {coeff}")
    
if __name__ == "__main__":
    main()
