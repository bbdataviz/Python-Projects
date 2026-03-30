def verify_card_number(card_number):
    
    for i in card_number:
        if i == '-' or i == ' ':
            card_number = card_number.replace(i, "")

    str_list = reversed(card_number)
    index = 0
    result_str = ''

    for i in str_list:
        if index % 2:
            double = int(i) * 2
            if double > 9:
                double -= 9
            result_str += ' '.join(str(double))
        else:
            result_str += ' '.join(i)
        index += 1 

    check_sum = 0
    for digit in list(result_str):
        check_sum += int(digit)

    if check_sum%10:
        return 'INVALID!'
    else: 
        return 'VALID!'
        

print(f"453914881 is {verify_card_number('453914881')}")
print(f"453914889 is {verify_card_number('453914889')}")
print(f"4111-1111-1111-1111 is {verify_card_number('4111-1111-1111-1111')}")
print(f"1234 5678 9012 3456 is {verify_card_number('1234 5678 9012 3456')}")
print(f"453914881 is {verify_card_number('453914881')}")

