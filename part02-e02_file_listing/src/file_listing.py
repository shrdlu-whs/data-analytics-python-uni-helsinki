#!/usr/bin/env python3

import re


def file_listing(filename="src/listing.txt"):
    # Regular expression to capture the necessary fields from each line
    pattern = re.compile(r"([-\w]+)\s+(\d+)\s+([a-zA-Z0-9_]+)\s+([a-zA-Z0-9_-]+)\s+(\d+)\s+([A-Za-z]{3})\s+(\s*\d{1,2})\s+(\d{1,2}):(\d{2})\s+(.*)")

    result = []
    
    with open(filename, 'r') as f:
        for line in f:
            match = pattern.match(line.strip())
            if match:
                # Extracted fields based on the regex groups
                size = int(match.group(5))
                month = match.group(6)
                day = int(match.group(7))
                hour = int(match.group(8))
                minute = int(match.group(9))
                filename = match.group(10).strip()

                result.append((size, month, day, hour, minute, filename))

    return result

def main():
    print(file_listing())

if __name__ == "__main__":
    main()
