#!/usr/bin/env python3

import re
def integers_in_brackets(s):
    ### Matches all integers in brackets including thosse with whitespace chars between brackets and integer ###
    matches = re.findall(r'\[\s*([+-]?\d+)\s*\]+', s)
    return list(map(int, matches))

def main():
    print(integers_in_brackets("afd [asd] [12 ] [a34]  [	 -43 ]tt [+12]xxx"))

if __name__ == "__main__":
    main()
