#!/usr/bin/env python3
import re

def file_extensions(filename):
     
     with open(filename, 'r') as f:
        file_names = []
        file_names_dict = {}
        file_names_no_extension = []
        file_extensions =  []
        # Regular expression to capture the necessary fields from each line
        pattern = re.compile(r"([a-zA-Z0-9_]+)((.([a-zA-Z0-9_]+))?(.([a-zA-Z0-9]+))?)")
        for line in f:
            match = pattern.match(line.strip())
            if match:
                file_name = match.group(1)
                file_extension_full = match.group(2)
                file_extension_last = match.group(6)
                file_extension_first = match.group(4)
                # No file extension
                if (file_extension_full) == '':
                    file_names_no_extension.append(file_name)
                # File extension
                else:
                    # No double extension
                    if file_extension_last == None:
                        file_names_dict.setdefault(file_extension_first, []).append(file_name+file_extension_full)
                    else:
                        file_names_dict.setdefault(file_extension_last, []).append(file_name+file_extension_full)
                    file_extensions.append(file_extension_first)
     return (file_names_no_extension, file_names_dict)

def main():
    print(file_extensions("src/filenames.txt"))

if __name__ == "__main__":
    main()
