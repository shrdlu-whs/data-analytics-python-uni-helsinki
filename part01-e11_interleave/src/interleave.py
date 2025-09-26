#!/usr/bin/env python3

def interleave(*lists):
    ### Interleave list elements ###
    combined_list = []
    lists_zipped = list(zip(*lists))
    for tuple in lists_zipped:
        combined_list.extend(tuple)
    return combined_list

def main():
    print(interleave([1, 2, 3], [20, 30, 40], ['a', 'b', 'c']))

if __name__ == "__main__":
    main()
