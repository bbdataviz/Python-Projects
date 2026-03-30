def selection_sort(sortlist):
    index = 0

    while index < len(sortlist) - 1:
        minimum = sortlist[index]
        iteration = index
        current = sortlist[index]

        for item in sortlist[index:]:
            if item < minimum:
                minimum = item
                min_index = iteration # store index where min is to swap it with current
            iteration += 1

        if minimum != current: # avoid that an element is stored twice when not swapped
            sortlist[index] = minimum
            sortlist[min_index] = current
        index += 1

    return sortlist

print(selection_sort([33, 89, 2, 67, 1, 245]))
print(selection_sort([5, 16, 99, 12, 567, 23, 15, 72, 3]))
print(selection_sort([1, 4, 2, 8, 345, 123, 43, 32, 5643, 63, 123, 43, 2, 55, 1, 234, 92]))
