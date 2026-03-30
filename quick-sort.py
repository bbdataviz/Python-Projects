def quick_sort(array):
    if not array:
        return []

    pivot = array[0]
    left = []
    mid = []
    right = []

    for num in array:
        if num < pivot:
            left.append(num)
        elif num == pivot:
            mid.append(num)
        else:
            right.append(num)

    sorted_array = quick_sort(left) + mid + quick_sort(right)

    return sorted_array

print(quick_sort([20, 3, 14, 1, 5]))
print(quick_sort([83, 4, 24, 2]))
print(quick_sort([4, 42, 16, 23, 15, 8]))
print(quick_sort([87, 11, 23, 18, 18, 23, 11, 56, 87, 56]))