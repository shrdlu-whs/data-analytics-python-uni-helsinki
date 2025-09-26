#!/usr/bin/env python3

import pandas as pd
from sklearn.linear_model import LinearRegression


def coefficient_of_determination():
    data =  pd.read_csv("src/mystery_data.tsv",delimiter="\t")
    # Split features and response data
    x = data.iloc[:,0:5].to_numpy()
    y = data.iloc[:,-1].to_numpy()
    model = LinearRegression(fit_intercept=True)
    model.fit(x, y)

    # Calculate R2 scores
    r2_scores = []
    r2_all = model.score(x,y)
    r2_scores.append(r2_all)

    for i in range(5):
        x_feat = x[:, i].reshape(-1, 1)
        model.fit(x_feat, y)
        r2_feat = model.score(x_feat, y)
        r2_scores.append(r2_feat)
    return r2_scores
    
def main():
    r2_scores = coefficient_of_determination()
    for idx, score in enumerate(r2_scores):
        if idx > 0:
            print(f"R2-score with feature(s) X{idx}: {score}")
        else:
            print(f"R2-score with feature(s) X: {score}")
if __name__ == "__main__":
    main()
