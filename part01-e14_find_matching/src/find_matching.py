#!/usr/bin/env python3

def find_matching(L, pattern):
    match_indices = []
    for idx, value in enumerate(L):
        if (pattern in value):
            match_indices.append(idx)
    return match_indices

def main():
    print(find_matching(["sensitive", "engine", "rubbish", "comment"], "en"))

if __name__ == "__main__":
    main()
