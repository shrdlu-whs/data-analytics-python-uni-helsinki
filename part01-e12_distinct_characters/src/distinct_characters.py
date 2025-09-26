#!/usr/bin/env python3

def distinct_characters(L):
    ### Creates a dict with unique character counts for a list of strings ###
    num_chars_dict = {}
    for string in L:
        num_chars = len(set(string))
        num_chars_dict[string] = num_chars
    return num_chars_dict

def main():
    print(distinct_characters(["check", "look", "try", "pop"]))

if __name__ == "__main__":
    main()
