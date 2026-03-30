def reverse(string):
    reversed_string = 'x'
    for char in string:
        reversed_string[0] = ' '.join(char)
    return reversed_string


print(reverse('TESLA'))
  
