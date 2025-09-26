#!/usr/bin/env python3

import pandas as pd

def average_temperature():
    weather = pd.read_csv("src/kumpula-weather-2017.csv")
    weather_2017_july = weather[weather.m == 7].drop(["Year", "m", "d", "Time", "Time zone"], axis=1)
    avg_temperature = weather_2017_july["Air temperature (degC)"].mean()
    return avg_temperature

def main():
    avg_temp = average_temperature()
    print(f"Average temperature in July: {avg_temp:.1f}")

if __name__ == "__main__":
    main()
