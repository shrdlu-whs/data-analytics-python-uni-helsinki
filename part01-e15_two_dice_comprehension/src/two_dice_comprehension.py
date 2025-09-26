#!/usr/bin/env python3
import random

def main():
    sum = 5
    dice_pairs =  ((a, b) for a in range(1, 6) 
                  for b in range(1, 6)  if a + b == sum )
    for dp in dice_pairs:
        print(dp)
        
if __name__ == "__main__":
    main()
