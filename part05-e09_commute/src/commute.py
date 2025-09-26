#!/usr/bin/env python3

import pandas as pd
import matplotlib.pyplot as plt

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
    bicycle_data = bicycle_data.sort_index()
    print(bicycle_data.head())

    return bicycle_data

def commute():

    bicycle = bicycle_timeseries()
    # Select August 2017
    august_2017 = bicycle.loc["2017-08-01":"2017-08-31"]

    # Group by weekday, sum values
    weekdays = august_2017.groupby("Weekday").sum()

    # Optional: map weekdays to numbers 1–7
    weekday_order = {"Mon": 1, "Tue": 2, "Wed": 3, "Thu": 4, "Fri": 5, "Sat": 6, "Sun": 7}
    weekdays["Weekday"] = weekdays.index.map(weekday_order)

    # Set numeric weekday as index
    weekdays = weekdays.set_index("Weekday").sort_index()
    print(weekdays.head())
    return weekdays

    
def main():
    weekdays = commute()
    weekdays.plot()
    # Set tick labels to actual weekday names (in correct order)
    plt.xticks(ticks=range(1, 8), labels=["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])
    plt.show()


if __name__ == "__main__":
    main()
