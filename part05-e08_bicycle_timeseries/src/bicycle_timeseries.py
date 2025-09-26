#!/usr/bin/env python3

import pandas as pd

weekday_map = {
    'ma': 'Mon',
    'ti': 'Tue',
    'ke': 'Wed',
    'to': 'Thu',
    'pe': 'Fri',
    'la': 'Sat',
    'su': 'Sun'
}

month_map = {
    'tammi': 1,
    'helmi': 2,
    'maalis': 3,
    'huhti': 4,
    'touko': 5,
    'kesä': 6,
    'heinä': 7,
    'elo': 8,
    'syys': 9,
    'loka': 10,
    'marras': 11,
    'joulu': 12
}

def cyclists():
    cyclists = pd.read_csv("src/Helsingin_pyorailijamaarat.csv", delimiter=";")
    cyclists = cyclists.dropna(how='all')
    cyclists = cyclists.dropna(how='all', axis=1)
    return cyclists

def split_date():
    cyclists_cleaned = cyclists()
    dates = cyclists_cleaned["Päivämäärä"].str.split(expand=True)
    dates.columns = ["Weekday", "Day", "Month", "Year", "Hour"]
    # Map Finnish to international Weekday and Month format
    dates["Weekday"] = dates["Weekday"].map(weekday_map)
    dates["Month"] = dates["Month"].map(month_map)
    # Map int values
    dates["Day"] = dates["Day"].map(int)
    dates["Month"] = dates["Month"].map(int)
    dates["Year"] = dates["Year"].map(int)
    dates['Hour'] = dates['Hour'].str.slice(1, 2).map(int)
    return dates, cyclists_cleaned

def split_date_continues():
    dates, cyclists_cleaned = split_date()
    cyclists_cleaned.drop(columns=["Päivämäärä"], inplace=True)
    cyclists_new = pd.concat([dates, cyclists_cleaned], axis=1)
    return cyclists_new

def bicycle_timeseries():
    bicycle_data = split_date_continues()
    # Get timestamp
    bicycle_data["Date"] = pd.to_datetime(bicycle_data[["Year", "Month", "Day", "Hour"]])
    bicycle_data = bicycle_data.drop(columns=["Year", "Month", "Day", "Hour"])
    # Set date as index
    bicycle_data = bicycle_data.set_index("Date")
    print(bicycle_data.head())

    return bicycle_data


def main():
    bicycle_timeseries()

if __name__ == "__main__":
    main()
