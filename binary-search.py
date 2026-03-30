import numpy as np

def binarySearch(array, element):
    sort = sorted(array)
    low = 0
    high = len(array) - 1

    while (high - low) >= 0:
        mid = (high + low) // 2

        if sort[mid] == element:
            return mid # return index
        elif element < sort[mid]:
            high = mid - 1
        else:
            low = mid + 1

    return -1

array = [1, 2, 3, 6]
print(binarySearch(array, 66))