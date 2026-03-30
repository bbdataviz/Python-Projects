def mergeSort(array):
    if len(array) <= 1:
        return
    
    middle_point = len(array) // 2
    print(middle_point)
    left_part = array[:middle_point]
    print(left_part)
    right_part = array[middle_point:]
    print(right_part)

    mergeSort(left_part)
    mergeSort(right_part)
    print(f'Passes')

    left_array_index = 0
    right_array_index = 0
    sorted_index = 0

    while left_array_index < len(left_part) and right_array_index < len(right_part):
        if left_part[left_array_index] < right_part[right_array_index]:
            array[sorted_index] = left_part[left_array_index]
            left_array_index += 1
        else:
            array[sorted_index] = right_part[right_array_index]
            right_array_index += 1
        sorted_index += 1
        print(f'leftpart: {left_part}')
        print(f'rightpart: {right_part}')
        print(f'sorted array: {array}')
        

    while left_array_index < len(left_part):
        array[sorted_index] = left_part[left_array_index]
        left_array_index += 1
        sorted_index += 1
    
    while right_array_index < len(right_part):
        array[sorted_index] = right_part[right_array_index]
        right_array_index += 1
        sorted_index += 1


#if __name__ == '__main__':
numbers = [4, 2, 1, 3]
#print('Unsorted array: ')
#print(numbers)
print(mergeSort(numbers))
print('Sorted array: ')
print(numbers)