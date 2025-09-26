#!/usr/bin/env python3

def main():
    # Loop over each die value from 1 to 6
    for die1 in range(1, 7):
        for die2 in range(1, 7):
            # Check if the sum of the dice is 5
            if die1 + die2 == 5:
                print(f"({die1}, {die2})")

if __name__ == "__main__":
    main()
