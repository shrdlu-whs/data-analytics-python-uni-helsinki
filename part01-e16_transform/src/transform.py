#!/usr/bin/env python3

def transform(s1, s2):
    ### For two strings of integers calculate a list of  multiplication values of each integer pair
    int1, int2 = list(map(int, s1.split())), list(map(int, s2.split()))
    print(int1)
    print(int2)
    multiplied_integers = [int1 * int2 for int1, int2 in zip(int1, int2)]
    
    return multiplied_integers

def main():
    print(transform("1 5 3", "2 6 -1"))

if __name__ == "__main__":
    main()
