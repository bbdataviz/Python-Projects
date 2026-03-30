def number_pattern(n):
    if not isinstance(n, int):
        return 'Argument must be an integer value.'
    elif n < 1:
        return 'Argument must be an integer greater than 0.'
    else:
        pattern = ' '.join(str(j) for j in range(1, n + 1))
        
    return pattern

print(number_pattern(4))
print(number_pattern(12))
print(number_pattern(-1))
print(number_pattern('n'))

