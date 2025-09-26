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

def cyclists_per_day():
    df = split_date_continues()
    # Remove 'Hour' and 'Weekday' columns
    df = df.drop(columns=['Hour', 'Weekday'], errors='ignore')
    
    # Group by Year, Month, Day and sum the rest
    daily_counts = df.groupby(['Year', 'Month', 'Day']).sum()
    
    return daily_counts
    
def main():
    daily_counts = cyclists_per_day()
    print(daily_counts.head())

    # Filter for August 2017
    august_2017 = daily_counts.loc[(2017, 8)]
    
    # Reset index to make 'Day' a column (for clearer plotting)
    august_2017 = august_2017.reset_index()

    # Use 'Day' as x-axis
    august_2017.set_index('Day').plot()
    
    plt.title('Cyclists per Day - August 2017')
    plt.xlabel('Day of August')
    plt.ylabel('Cyclist Count')
    plt.xticks(ticks=range(1, 32))
    plt.legend()
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    main()
