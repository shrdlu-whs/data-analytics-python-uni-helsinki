#!/usr/bin/env python3

import pandas as pd

def snow_depth():
    weather = pd.read_csv("src/kumpula-weather-2017.csv")
    weather_2017 = weather.drop(["Year", "m", "d"], axis=1)
    max_snow = weather_2017["Snow depth (cm)"].max()
    return max_snow

def main():
    max_snow = snow_depth()
    print(f"Max snow depth: {max_snow:.1f}")

if __name__ == "__main__":
    main()
