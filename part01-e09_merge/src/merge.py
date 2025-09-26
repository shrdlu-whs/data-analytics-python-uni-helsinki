#!/usr/bin/env python3

def merge(L1, L2):
    output = []
    i, j = 0, 0
     # Loop until we have traversed one of the lists completely
    while i < len(L1) and j < len(L2):
        if L1[i] < L2[j]:
            output.append(L1[i])
            i += 1
        else:
            output.append(L2[j])
            j += 1
    
    # If there are any remaining elements in L1, append them
    while i < len(L1):
        output.append(L1[i])
        i += 1
    
    # If there are any remaining elements in L2, append them
    while j < len(L2):
        output.append(L2[j])
        j += 1
    
    return output

def main():
    list1 = [1, 5, 9, 12]
    list2 = [2, 6, 10]
    list_merged = merge(list1,list2)
    print(list_merged)

if __name__ == "__main__":
    main()
