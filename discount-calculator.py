def apply_discount(price, discount):
    if type(price) != int and type(price) != float:
        failed_msg = 'The price should be a number'
        return failed_msg
    elif type(discount) != int and type(discount) != float:
        failed_msg = 'The discount should be a number'    
        return failed_msg
    elif price <= 0:
        failed_msg = 'The price should be greater than 0'
        return failed_msg
    elif discount < 0 or discount > 100:
        failed_msg = 'The discount should be between 0 and 100'
        return failed_msg
    else:
        final_price = price
        if discount:
           final_price -= price / (100 / discount)
        return final_price


print(apply_discount(50, 20))
print(apply_discount(100, 20))
print(apply_discount(200, 50))
print(apply_discount(50, 0))
print(apply_discount(50, 100))
print(apply_discount(74.5, 20.0))


