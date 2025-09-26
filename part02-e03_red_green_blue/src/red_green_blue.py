#!/usr/bin/env python3

import re

def red_green_blue(filename="src/rgb.txt"):
        result = []
         # Regular expression to capture the rgb values and colour name from each line
        pattern = re.compile(r"(\s*\d{0,4})\s(\s*\d{0,4})\s(\s*\d{0,4})\s*([a-zA-Z]+(\s*[a-zA-Z])*)")
        with open(filename, 'r') as f:
            for line in f:

                match = re.match(pattern, line.strip())
                if match:
                    r = int(match.group(1))
                    g = int(match.group(2))
                    b = int(match.group(3))
                    colour_name = match.group(4)
                    rgb = f"{r}\t{g}\t{b}\t{colour_name}"
                    result.append(rgb)
        return result


def main():
    print(red_green_blue())

if __name__ == "__main__":
    main()
