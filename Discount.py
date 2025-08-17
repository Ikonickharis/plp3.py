def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        final_price = price - price * discount_percent / 100
    else:
        final_price = price
    return final_price
    


price = float(input('enter price of item: '))
discount_percent = float(input('enter discount (in %): '))

final_price= calculate_discount(price, discount_percent)

print(final_price)