#!/usr/bin/env python3

def reverse_dictionary(d):
    ### Reverse dictionary entries ###
    reverse_dict = {}
    for key, values in d.items():
        for value in values:
           reverse_dict.setdefault(value, []).append(key)
    return reverse_dict

def main():
    d={'move': ['liikuttaa'], 'hide': ['piilottaa', 'salata'], 'six': ['kuusi'], 'fir': ['kuusi']}
    print(d)
    print(reverse_dictionary(d))

if __name__ == "__main__":
    main()
