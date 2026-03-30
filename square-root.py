def square_root_bisection(number, threshold=0.01, iterations=50):
    if number != abs(number):
        raise ValueError('Square root of negative number is not defined in real numbers')
    elif number == 0 or number == 1:
        print(f'The square root of {number} is {number}')
        return number
    else:
        low = 0
        high = number + 1
        current_iteration = 0
        quadratic = 0
        guess = 0

        while current_iteration < iterations:
            guess = (low + high) / 2
            quadratic = guess ** 2
            if quadratic > number:
                high = guess
            else:
                low = guess
            current_iteration += 1

        if abs(number - quadratic) > threshold:
            print(f'Failed to converge within {iterations} iterations')
            return None
        else:
            print(f'The square root of {number} is approximately {guess}')
            return guess


print(square_root_bisection(0.001, 1e-7, 50))
print(square_root_bisection(0.25, 1e-7, 50))
print(square_root_bisection(81, 1e-3, 50))
print(square_root_bisection(225, 1e-3, 100))
print(square_root_bisection(225, 1e-5, 100))
print(square_root_bisection(225, 1e-7, 100))
print(square_root_bisection(225, 1e-7, 10))