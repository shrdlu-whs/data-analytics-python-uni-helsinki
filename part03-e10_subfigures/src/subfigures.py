#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt

def subfigures(a):
    fig, ax = plt.subplots(1, 2)
    ax.shape
    ax[0].plot(a[:, 0],a[:, 1])
    ax[1].scatter(a[:, 0],a[:, 1],c=a[:, 2],s=a[:, 3].astype(float))
    plt.show()

def main():
    x_y_values = [
        [2, 4, 'red', 10],
        [3, 5, 'green', 10],
        [4, 2, 'blue', 10],
        [5, 3, 'purple', 10]
    ]

    x_y_values = np.array(x_y_values)
    subfigures(x_y_values)

if __name__ == "__main__":
    main()
