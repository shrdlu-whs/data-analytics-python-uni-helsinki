#!/usr/bin/env python3

import matplotlib.pyplot as plt

def main():

    x_values_a = [2,4,6,7]
    y_values_a = [4,3,5,1]
    x_values_b = [1,2,3,4] 
    y_values_b = [4,2,3,1]

    plt.plot(x_values_a, y_values_a)
    plt.plot(x_values_b, y_values_b)
    plt.title("My plot")
    plt.xlabel("xlabel")
    plt.ylabel("ylabel")
    plt.show()

if __name__ == "__main__":
    main()
