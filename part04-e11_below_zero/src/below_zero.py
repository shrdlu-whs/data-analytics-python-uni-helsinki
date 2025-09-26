#!/usr/bin/env python3

import pandas as pd

def below_zero():
    weather = pd.read_csv("src/kumpula-weather-2017.csv")
    temp = weather[["Air temperature (degC)"]]
    below_zero_temp = temp[temp["Air temperature (degC)"] < 0]
    num_below_zero = below_zero_temp.shape[0]
    return num_below_zero

def main():
    num_below_zero = below_zero()
    print(f"Number of days below zero: {num_below_zero}")
    
if __name__ == "__main__":
    main()
