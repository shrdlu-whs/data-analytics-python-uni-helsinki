#!/usr/bin/env python3

def triple(int):
    return int*3

def square(int):
    return int**2

def main():
    for i in range(1,11):
        tripled = triple(i)
        squared = square(i)
        if(squared <= tripled):
            print (f"triple({i})=={tripled} square({i})=={squared}")
        else:
            break
        
if __name__ == "__main__":
    main()
