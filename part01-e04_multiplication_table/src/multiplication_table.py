#!/usr/bin/env python3
def main():
        for x in range(1,11):
            for y in range(1,11):
                result = x*y
                print('{:4d}'.format(result), end=" ")
            print("")

if __name__ == "__main__":
    main()
