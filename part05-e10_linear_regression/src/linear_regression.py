#!/usr/bin/env python3

import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

def fit_line(x, y):
    model = LinearRegression(fit_intercept=True)
    model.fit(x.reshape(-1, 1), y)
    slope = model.coef_[0]
    intercept = model.intercept_
    return slope, intercept
    
def main():
    x = np.array([5,6,7,8])
    y = np.array([10,12,14,16])
    slope, intercept = fit_line(x,y)
    print(f"Slope: {slope}\nIntercept: {intercept}")

    # Plotting
    plt.scatter(x, y, label="Data Points")
    plt.plot(x, slope * x + intercept, color='red', label="Fitted Line")
    plt.legend()
    plt.show()

    
if __name__ == "__main__":
    main()
