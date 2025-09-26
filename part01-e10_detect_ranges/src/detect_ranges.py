#!/usr/bin/env python3

def detect_ranges(L):
    nums = L.copy()
     # Sort the input list
    nums.sort()

    # Result list to hold the intervals and single numbers
    result = []
    
    # Temporary variable to track a potential interval
    start = None
    
    for i in range(len(nums)):
        # If start is None, we're at the start of a new interval
        if start is None:
            start = nums[i]
        elif nums[i] != nums[i - 1] + 1:
            # If current number is not consecutive, close the previous interval
            if start == nums[i - 1]:
                result.append(start)  # Single number
            else:
                result.append((start, nums[i - 1] + 1))  # Interval
            start = nums[i]  # Start a new interval
        
    # Handle the last interval or single number
    if start == nums[-1]:
        result.append(start)
    else:
        result.append((start, nums[-1] + 1))
    
    return result

def main():
    L = [2, 5, 4, 8, 12, 6, 7, 10, 13]
    result = detect_ranges(L)
    print(L)
    print(result)

if __name__ == "__main__":
    main()
