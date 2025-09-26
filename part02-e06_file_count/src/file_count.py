#!/usr/bin/env python3

import sys

def file_count(filename):
    num_lines = num_words = num_chars = 0
    with open(filename, 'r') as f:
        for line in f:
            num_lines = num_lines+1
            num_words = num_words+len(line.split())
            num_chars = num_chars+len(line)
    return (num_lines, num_words, num_chars)

def main():
        for filename in sys.argv[1:]:
            file_counts = file_count(filename)
            print(f"{file_counts[0]}\t{file_counts[1]}\t{file_counts[2]}\t{filename}")

if __name__ == "__main__":
    main()
